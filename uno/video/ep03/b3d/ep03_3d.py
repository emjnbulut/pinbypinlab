"""Arduino Made Simple #3 (automatic barrier) - Blender shots, timed to the narration (draft v1, 8 Dec 2026).

    blender -b -P uno/video/ep03/b3d/ep03_3d.py -- [--shots cold_car,test_open] [--frames 1,40] [--stills]

Timing: uno/video/ep03/build/schedule.json when narrated, else an estimate from script.json (as ep02_3d.py).
Circuit = Ep2 set (UNO behind the half breadboard, HC-SR04 rows 45-48), no buzzer, red D2 row 14, green D4 row 30,
SG90 on a small cabinet beside the lane (signal D6, power to the right rails). Behaviour = Barrier.ino simulated
(sim_barrier): measure every 65 ms, open when d < 15 cm, stay open while d <= 20, close 2 s after d > 20, the arm
ramps 1 degree per 10 ms; LEDs green = open, red = closed. Camera moves = video/b3d/camgrammar.py.
Geometry check (arm vs car vs cabinet) is printed at start-up ("CHECK ...").
Use --probe for scene coordinates without rendering. EP3_V2=1 selects the December re-edit.
"""
import json
import math
import os
import re
import sys

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
EP = os.path.dirname(HERE)
UNO = os.path.dirname(os.path.dirname(EP))
sys.path.insert(0, os.path.join(UNO, "b3d"))
sys.path.insert(0, os.path.join(os.path.dirname(UNO), "video", "b3d"))
V2 = os.environ.get("EP3_V2") == "1"
if V2:
    os.environ.setdefault("UNO_LED_GLOW", "bright")  # uk reads this at import
import uk  # noqa: E402
import pbl  # noqa: E402
from pbl import MM, smooth  # noqa: E402
from camgrammar import restyle  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


ONLY = opt("--shots", "").split(",") if opt("--shots") else None
FRAMES = [int(x) for x in opt("--frames").split(",")] if opt("--frames") else None
STILLS = "--stills" in argv
FPS = 30
OUT = os.path.join(HERE, "build")
V = Vector
rad = math.radians


# ======================================================================= timing (same rule as ep02_3d.py)
def load_timing():
    script = json.load(open(os.path.join(EP, "script.json"), encoding="utf-8"))
    sched_p = os.path.join(EP, "build", "schedule.json")
    segs = {}
    if os.path.exists(sched_p):
        sch = json.load(open(sched_p, encoding="utf-8"))["segments"]
        for d in script["segments"]:
            x = sch[d["id"]]
            segs[d["id"]] = {"start": x["start"], "end": x["end"], "words": x["words"], "vis": d["vis"]}
    else:
        t = script.get("lead_in", 0.4)
        for d in script["segments"]:
            ws = d["text"].split()
            dur = len(ws) / 2.45 + 0.25 * d["text"].count(",") + 0.35 * len(re.findall(r"[.!?]", d["text"]))
            segs[d["id"]] = {"start": t, "end": t + dur, "words": [{"w": w, "t": dur * i / len(ws)} for i, w in enumerate(ws)],
                             "vis": d["vis"]}
            t += dur + d.get("pad", 0.35)
    order = [d["id"] for d in script["segments"]]
    shots = []
    for i, sid in enumerate(order):
        v = segs[sid]["vis"]
        if not v.startswith("b3d:"):
            continue
        name = v[4:]
        nxt = segs[order[i + 1]]["start"] if i + 1 < len(order) else segs[sid]["end"] + 20.0
        if shots and shots[-1]["id"] == name and shots[-1]["segs"][-1] == order[i - 1]:
            shots[-1]["segs"].append(sid)
            shots[-1]["end"] = nxt
        else:
            shots.append({"id": name, "segs": [sid], "start": segs[sid]["start"], "end": nxt})
    return segs, shots


SEGS, SHOTS = load_timing()
SHOT = {s["id"]: s for s in SHOTS}


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def abs_word(sid, word, nth=0, default=None):
    """absolute time (s) of a word in segment `sid`"""
    want, k_ = _norm(word), 0
    for w in SEGS[sid]["words"]:
        if _norm(w["w"]).startswith(want):
            if k_ == nth:
                return SEGS[sid]["start"] + w["t"]
            k_ += 1
    if default is not None:
        return default
    raise KeyError(f"{sid}: word {word!r} not found")


def word_t(shot, word, nth=0, default=None):
    """time of a word relative to the shot start (searches the shot's segments)"""
    want, k_ = _norm(word), 0
    for sid in shot["segs"]:
        for w in SEGS[sid]["words"]:
            if _norm(w["w"]).startswith(want):
                if k_ == nth:
                    return SEGS[sid]["start"] + w["t"] - shot["start"]
                k_ += 1
    if default is not None:
        return default
    raise KeyError(f"{shot['id']}: word {word!r} not found")


# ======================================================================= the sketch, simulated (Barrier.ino)
OPEN_BELOW, CLOSE_ABOVE, OUT_RANGE = 15, 20, 999


def sim_barrier(dist, t0, t1, open0=False):
    """Barrier.ino on a distance function dist(t) [cm]. 5 ms ticks: measure every 65 ms (integer cm like duration/58),
    hysteresis + 2 s close delay, arm 1 degree per 10 ms. Returns state(t) -> (angle_deg, open)."""
    ang = 90 if open0 else 0
    is_open = open0
    last_meas, last_step, last_obj = -1.0, -1.0, t0 if open0 else -99.0
    d_meas = OUT_RANGE
    rec_a, rec_o = [], []
    t = t0
    while t <= t1:
        if t - last_meas >= 0.065 - 1e-9:
            last_meas = t
            d_meas = int(dist(t)) if dist(t) < 400 else OUT_RANGE
        if d_meas < OPEN_BELOW:
            is_open, last_obj = True, t
        elif is_open:
            if d_meas <= CLOSE_ABOVE:
                last_obj = t
            elif t - last_obj >= 2.0 - 1e-9:
                is_open = False
        if t - last_step >= 0.010 - 1e-9:
            last_step = t
            tgt = 90 if is_open else 0
            ang += (ang < tgt) - (ang > tgt)
        rec_a.append(ang)
        rec_o.append(is_open)
        t += 0.005

    def state(tt):
        j = min(len(rec_a) - 1, max(0, int((tt - t0) / 0.005)))
        return rec_a[j], rec_o[j]
    return state


# ======================================================================= scene (Ep2 set, minus buzzer + yellow LED)
k = uk.UnoKit(tone=os.environ.get("UNO_MAT", "green") if V2 else "navy")
k.mat_desk(size=(9000.0, 9000.0), center=(40.0, -520.0))   # big enough that low cameras never see past the mat
F = k.breadboard("F", 20.0)
uno = k.uno_r3(loc=(110, 105, 0), name="orig")
uno.rotation_euler = (0, 0, rad(180))
k.led("ON", True, 9.0, board="orig")
HC0 = 45
hcg = k.hcsr04(loc=(F.hole(HC0 + 1, "a").x + 1.27, F.hole(HC0, "a").y, pbl.TOP + 6.4), name="hc")
LEDS = {"red": (14, "D2", "#e5484d"), "green": (30, "D4", "#2fbf71")}
LEDO = {}
for nm, (r, pin, col) in LEDS.items():
    k.resistor(F.hole(r, "i"), F.hole(r + 4, "i"), name="res_" + nm)
    LEDO[nm] = k.led5mm(F.hole(r + 4, "g"), F.hole(r + 5, "g"), col, name="led_" + nm)
C = pbl.COL


def R(n, side, sign):
    return F.rail(n + 1 if n % 6 == 0 else n, side, sign)


W = {}


def wire(a, b, col, name, h=None):
    W[name] = k.wire(a, b, col, name=name, h=h)


wire(k.uno_pin(uno, "5V"), R(57, "r", "+"), C["red"], "w_5v", h=16)
wire(k.uno_pin(uno, "GND_D"), R(51, "r", "-"), C["black"], "w_gnd")
wire(F.hole(HC0, "e"), R(HC0, "r", "+"), C["red"], "w_hc_vcc")
wire(F.hole(HC0 + 1, "e"), k.uno_pin(uno, "D9"), C["blue"], "w_trig")
wire(F.hole(HC0 + 2, "e"), k.uno_pin(uno, "D10"), C["purple"], "w_echo")
wire(F.hole(HC0 + 3, "e"), R(HC0 + 3, "r", "-"), C["black"], "w_hc_gnd")
for nm, (r, pin, col) in LEDS.items():
    wire(k.uno_pin(uno, pin), F.hole(r, "j"), {"red": C["white"], "green": C["green"]}[nm], "w_" + nm)
    wire(F.hole(r + 5, "j"), R(r + 5, "r", "-"), C["black"], "w_k_" + nm)

# sensor face (front of the cans) and the lane the car drives in
HCX = F.hole(HC0 + 1, "a").x + 1.27
FACE_Y = F.hole(HC0, "a").y - 12.3
CAN_Z = pbl.TOP + 6.4 + 13.0


def y_at(cm):
    return FACE_Y - cm * 10.0


# ======================================================================= SG90 (detailed) + barrier arm
def build_servo(name):
    """SG90 in its own frame: x along the 22.5 mm body, y = 11.8 mm width, z = shaft axis (case bottom z=0). Shaft at
    x=-5.4, cable leaves the +x end. Returns {g, horn (empty at the shaft top, turns about z)}."""
    g = k.empty(name)
    blue = k.mat("sg_blue", "#1f5fc4", 0.16, coat=0.7, spec=0.7)
    nt = blue.node_tree.nodes["Principled BSDF"]
    for key_, val in (("Transmission Weight", 0.22), ("IOR", 1.46)):
        if key_ in nt.inputs:
            nt.inputs[key_].default_value = val
    dark = k.mat("sg_dark", "#0f1115", 0.5)
    white = k.mat("sg_white", "#f1f1ec", 0.4, coat=0.2)
    lab = k.mat("sg_label", "#aab6c6", 0.95, spec=0.1)
    grey = k.mat("sg_grey", "#59606b", 0.6)
    metal = k.mat("sg_metal", "#c8ced6", 0.25, metal=1.0)
    X0 = -5.4
    k.box(name + "_low", (22.5, 11.8, 15.0), (0, 0, 7.5), blue, g, bevel=0.7)
    k.box(name + "_tab", (32.5, 11.8, 2.5), (0, 0, 16.25), blue, g, bevel=0.6)
    k.box(name + "_up", (22.5, 11.8, 5.0), (0, 0, 20.0), blue, g, bevel=0.7)
    k.box(name + "_lid", (22.5, 11.8, 0.6), (0, 0, 22.8), blue, g, bevel=0.2)
    # screw holes in the tabs (+ a slot toward the tab end) and tiny rims
    for sx in (-1, 1):
        k.cyl(name + f"_hole{sx}", 1.25, 2.7, (sx * 14.0, 0, 16.25), dark, g, segs=24).rotation_euler = (0, 0, 0)
        k.cyl(name + f"_rim{sx}", 1.9, 2.52, (sx * 14.0, 0, 16.25), blue, g, segs=24)
        k.box(name + f"_slot{sx}", (3.2, 1.6, 2.7), (sx * 15.2, 0, 16.25), dark, g)
    # blank label (no brand): pale sticker with grey text-like bars
    k.box(name + "_label", (15.0, 0.25, 9.0), (0.5, 5.9, 8.0), lab, g)
    for i, (w_, yy) in enumerate([(11.0, 10.5), (8.0, 8.2), (9.5, 5.9)]):
        k.box(name + f"_lb{i}", (w_, 0.3, 0.8), (0.5 - (11.0 - w_) / 2 + 0.0, 5.92, yy), grey, g)
    # gear housing: big boss over the shaft, small boss beside it, spline shaft
    k.cyl(name + "_boss1", 5.4, 4.0, (X0, 0, 24.8), blue, g, segs=48, bevel=0.3)
    k.cyl(name + "_boss2", 2.7, 3.0, (X0 + 5.6, 0, 24.3), blue, g, segs=32, bevel=0.2)
    k.cyl(name + "_shaft", 2.4, 3.2, (X0, 0, 28.3), white, g, segs=24)
    # cable exit: rubber grommet at the +x end
    k.box(name + "_grom", (3.2, 5.6, 4.2), (11.25 + 1.6, 0, 5.0), dark, g, bevel=0.8)
    # horn: hub + cross arms (white), 0.4 mm above the shaft top
    horn = k.empty(name + "_horn", (X0, 0, 29.9), g)
    k.cyl(name + "_hub", 3.7, 2.0, (0, 0, 1.0), white, horn, segs=40)
    for i, (sx, sy) in enumerate([(34.0, 3.8), (3.8, 34.0)]):
        k.box(name + f"_harm{i}", (sx, sy, 1.5), (0, 0, 0.75), white, horn, bevel=0.5)
    for i, p in enumerate([(-14, 0), (14, 0), (0, -14), (0, 14), (-9, 0), (9, 0), (0, -9), (0, 9)]):
        k.cyl(name + f"_hh{i}", 0.55, 1.7, (p[0], p[1], 0.75), dark, horn, segs=12)
    k.cyl(name + "_mark", 1.1, 0.35, (-15.0, 0, 1.6), k.mat("sg_mark", "#e5484d", 0.5), horn, segs=16)   # pointer dot
    return {"g": g, "horn": horn, "mats": {"white": white, "dark": dark, "metal": metal}}


def put_arm(horn, white_m):
    """barrier arm: ~112 mm white bar lying along -x of the horn frame (0 deg), red stripes, screw, short tail"""
    bar_m = k.mat("barrier", "#f4f4f0", 0.38, coat=0.3)
    red_m = k.mat("stripe", "#e5484d", 0.4, coat=0.2)
    metal = k.mat("sg_metal", "#c8ced6", 0.25, metal=1.0)
    arm = k.empty("arm", (0, 0, 0), horn)
    k.box("arm_bar", (112.0, 8.0, 3.0), (-48.0, 0, 3.2), bar_m, arm, bevel=0.8)
    for i in range(5):
        k.box(f"arm_stripe{i}", (11.0, 8.2, 3.2), (-98.0 + i * 22.0, 0, 3.2), red_m, arm, bevel=0.2)
    k.cyl("arm_screw", 1.7, 1.0, (0, 0, 5.2), metal, arm, segs=20)
    return arm


# barrier: servo on a small cabinet beside the lane, shaft pointing -y (toward the car); 0 deg = arm across the lane
D_ARM = 13.0                       # arm plane 13 cm in front of the sensor face
Y_ARM = y_at(D_ARM)
X_P = HCX + 55.0                   # shaft x
Z_P = 20.0                         # shaft height
Y_S = Y_ARM + 29.9 + 3.2           # servo case bottom plane (horn base + arm bar centre in front of it)
X_S = X_P + 5.4
sv = build_servo("sg")
sv["g"].location = (X_S, Y_S, Z_P)
sv["g"].rotation_euler = (rad(90), 0, 0)
arm = put_arm(sv["horn"], None)
plinth_m = k.mat("plinth", "#8b94a1", 0.55, coat=0.1)
PL = (X_S - 23.0, X_S + 23.0, Y_S - 25.0, Y_S + 2.0)       # x0 x1 y0 y1
k.box("plinth", (PL[1] - PL[0], PL[3] - PL[2], Z_P - 5.9), ((PL[0] + PL[1]) / 2, (PL[2] + PL[3]) / 2, (Z_P - 5.9) / 2),
      plinth_m, None, bevel=1.5)
k.box("plinth_top", (PL[1] - PL[0] - 3, PL[3] - PL[2] - 3, 0.4), ((PL[0] + PL[1]) / 2, (PL[2] + PL[3]) / 2, Z_P - 5.9 - 0.18),
      k.mat("plinth_top", "#5a626e", 0.6), None)


def set_arm(deg):
    sv["horn"].rotation_euler = (0, 0, -rad(deg))


set_arm(0)


def sv_world(lx, ly, lz):
    return V((X_S + lx, Y_S - lz, Z_P + ly))


# ---- servo cable: brown / red / orange, bevelled poly curves sampled from a Catmull-Rom path
UD6 = k.uno_pin(uno, "D6")


def catmull(pts, n=14):
    pts = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for j in range(n):
            u = j / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(pts[-2])
    return out


def servo_wire(name, color, pts, end_tip):
    """thin flexible lead along `pts` (world mm). draw(k) grows it from the servo end."""
    smp = catmull([V(p) for p in pts])
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 0.6
    cu.bevel_resolution = 3
    cu.use_fill_caps = True
    try:
        cu.bevel_factor_mapping_end = "SPLINE"
    except (TypeError, AttributeError):
        pass
    sp = cu.splines.new("POLY")
    sp.points.add(len(smp) - 1)
    for p, s in zip(sp.points, smp):
        p.co = (s.x, s.y, s.z, 1.0)
    ob = bpy.data.objects.new(name, cu)
    cu.materials.append(k.mat("wire_" + color, C.get(color, color), 0.38, coat=0.35))
    g = k.empty("wg_" + name)
    k._link(ob, g)
    tip = k.mat("tip", "#c8ced6", 0.25, metal=1.0)
    tb = k.cyl(name + "_tipB", 0.33, 3.6, (end_tip.x, end_tip.y, end_tip.z - 1.8 + 1.2), tip, g, segs=12)
    L = [0.0]
    for a_, b_ in zip(smp, smp[1:]):
        L.append(L[-1] + (b_ - a_).length)

    def draw(kk):
        kk = max(0.0, min(1.0, kk))
        cu.bevel_factor_end = max(0.001, kk)
        ob.hide_render = kk <= 0.0
        tb.hide_render = kk < 0.98

    return {"group": g, "draw": draw, "pts": smp, "len": L, "color": color}


EX = sv_world(11.25, 0, 5.0).x
SW = {}
RB, RR = R(63, "r", "-"), R(62, "r", "+")
for i, (nm, col, target) in enumerate([("w_sv_gnd", "#6b3f22", RB), ("w_sv_5v", "#d6322d", RR), ("w_sv_sig", "#ff8a2a", UD6)]):
    dz = (i - 1) * 2.0
    xe = 126.0 + 3.2 * i
    e0 = sv_world(11.25, dz, 5.0)
    pts = [e0 + V((1.0, 0, 0)), e0 + V((7.0, 0, -1.0)), V((EX + 8 + 1.5 * i, Y_S + 6, Z_P + dz - 8)),
           V((EX - 2 + 1.5 * i, Y_S + 24, 3.0)), V((xe + 4, -75.0, 2.0)), V((xe, -25.0, 2.0)), V((xe, 18.0, 2.0))]
    if i < 2:
        pts += [V((target.x + 7 + i * 1.0, target.y - 6, 12.0)), V((target.x + 2, target.y, target.z + 4.6))]
    else:
        pts += [V((xe - 1, 52.0, 6.0)), V((100.0, 60.0, 17.0)), V((target.x + 18, target.y + 6, 18.0)),
                V((target.x + 4, target.y + 2, target.z + 8.0)), V((target.x, target.y, target.z + 3.0))]
    SW[nm] = servo_wire(nm, col, pts, target)
GROUP_SV = ["w_sv_gnd", "w_sv_5v", "w_sv_sig"]
GROUPS = {"hc": ["w_hc_vcc", "w_trig", "w_echo", "w_hc_gnd"], "leds": ["w_red", "w_k_red", "w_green", "w_k_green"],
          "base": ["w_5v", "w_gnd"]}

# ---- toy car (Ep2 car, now facing the sensor: local y=0 is the nose, origin = front centre)
car = k.empty("car", (HCX, y_at(80), 0))
body = k.mat("car_body", "#c8432e", 0.5, coat=0.15, spec=0.35)
glass = k.mat("car_glass", "#1a2433", 0.15, coat=0.8)
tyre = k.mat("car_tyre", "#15171b", 0.8)
hub = k.mat("car_hub", "#c9cfd6", 0.3, metal=1.0)
k.box("car_lower", (46, 80, 16), (0, -40, 13), body, car, bevel=6)
k.box("car_cabin", (38, 40, 15), (0, -46, 27), body, car, bevel=6)
k.box("car_win", (38.6, 30, 10), (0, -46, 28), glass, car, bevel=4)
for sx in (-23.5, 23.5):
    for sy in (-16, -64):
        w = k.cyl(f"car_w{sx}{sy}", 9.0, 7.0, (sx, sy, 9), tyre, car, segs=48, bevel=1.2)
        w.rotation_euler = (0, rad(90), 0)
        hb = k.cyl(f"car_h{sx}{sy}", 4.5, 7.4, (sx, sy, 9), hub, car, segs=32)
        hb.rotation_euler = (0, rad(90), 0)
# headlights / tail lights so the nose reads
lamp = k._emit_mat("car_lamp", "#fff0c8", 2.0)
for sx in (-14, 14):
    k.box(f"car_hl{sx}", (7, 1.2, 4), (sx, -0.2, 14), lamp, car, bevel=0.5)

# ---- teaser rig: a second SG90 standing upright (shaft up) with the HC-SR04 on its horn + radar sweep lines
TX, TY = HCX - 120.0, FACE_Y - 170.0
rig = build_servo("sg2")
rig["g"].location = (TX, TY, 0)
k.box("rig_base", (50, 36, 8), (TX - 5.4 + 5.4, TY, 4.0), plinth_m, None, bevel=1.5)
rig["g"].location = (TX, TY, 8.0)
rig_arm_mount = k.empty("rig_mount", (0, 0, 0), rig["horn"])
k.box("rig_plate", (34, 22, 2.0), (0, 0, 3.0), k.mat("sg_white", "#f1f1ec", 0.4), rig_arm_mount, bevel=0.6)
hc2 = k.hcsr04(loc=(0, 6, 4.0 + 6.4), name="hc2")
hc2.parent = rig_arm_mount
hc2.scale = (1, 1, 1)
RIG_TOP = V((TX - 5.4, TY, 8.0 + 29.9 + 4.0 + 13.0))
SWEEP = []
for i in range(7):
    m_ = k._emit_mat(f"sweep{i}", "#47e08a", [7.0, 3.6, 2.0, 1.1, 0.6, 0.35, 0.2][i])
    ln = k.box(f"sweep_ln{i}", (260.0, 1.2, 0.5), (130.0, 0, 0.35), m_, None)
    pv = k.empty(f"sweep_pv{i}", (TX - 5.4, TY, RIG_TOP.z + 2.0))  # beams leave the sensor, not the floor
    ln.parent = pv
    SWEEP.append(pv)

BEAD_M = k._emit_mat("bead", "#ffe08a", 12.0)
BEADS = [k.box(f"bead{i}", (6, 2.4, 2.4), (0, 0, 0), BEAD_M, None) for i in range(4)]
for _b in BEADS:
    _b.rotation_mode = "QUATERNION"
    _b.hide_render = True

# ---- lights, camera
k.studio_lights(target=(0.080, -0.050, 0.006), key=3.0)
_ld = bpy.data.lights.new("lane", "AREA")
_ld.energy, _ld.shape, _ld.size, _ld.size_y = 9.0, "RECTANGLE", 0.5, 1.0
_ld.color = pbl.lin("#fff3e6")
_lo = bpy.data.objects.new("lane", _ld)
bpy.context.scene.collection.objects.link(_lo)
_lo.location = ((HCX + 20) * MM - 0.05, -0.40, 0.44)
_lo.rotation_euler = (0.25, -0.12, 0)
k.glare(threshold=2.0)
# Match the horizon to the mat on camera rays only, leaving the lighting of the parts unchanged.
_sd = bpy.data.lights.new("far_fill", "SUN")
_sd.energy, _sd.angle, _sd.color = 0.35, math.radians(40), pbl.lin("#cfdcff")
_so = bpy.data.objects.new("far_fill", _sd)
bpy.context.scene.collection.objects.link(_so)
_so.rotation_euler = (math.radians(20), 0, math.radians(30))
_wn = k.scene.world.node_tree
_bg = _wn.nodes["Background"]
_sky = _wn.nodes.new("ShaderNodeBackground")
_sky.inputs["Color"].default_value = (*pbl.lin({"green": "#142a22"}.get(k.tone, "#1b2740")), 1)
_sky.inputs["Strength"].default_value = 1.0
_lp = _wn.nodes.new("ShaderNodeLightPath")
_mix = _wn.nodes.new("ShaderNodeMixShader")
_out = _wn.nodes["World Output"]
_wn.links.new(_lp.outputs["Is Camera Ray"], _mix.inputs[0])
_wn.links.new(_bg.outputs[0], _mix.inputs[1])
_wn.links.new(_sky.outputs[0], _mix.inputs[2])
_wn.links.new(_mix.outputs[0], _out.inputs["Surface"])
sc = k.scene
cam, tgt = pbl.Kit.camera(k, lens=50, fstop=14.0)

TAGS = {}


def tag(name, text, at, color="#ffb547", lift=12.0):
    TAGS[name] = k.tag(text, at, color, lift)


tag("t_sv_gnd", "GND", RB, "#e9edf2", 12)
tag("t_sv_5v", "5V", RR, "#ff6b6b", 46)
tag("t_sv_sig", "PIN 6", UD6, "#ff8a2a", 22)
tag("t_trig", "TRIG → 9", F.hole(HC0 + 1, "e"), "#7fa8ff", 32)
tag("t_echo", "ECHO → 10", F.hole(HC0 + 2, "e"), "#c4a5ff", 46)
tag("t_vcc", "5V", F.hole(HC0, "e"), "#ff6b6b", 16)
tag("t_gnd", "GND", F.hole(HC0 + 3, "e"), "#e9edf2", 16)
tag("t_red", "2", F.hole(14, "j"), "#ff6b6b", 46)
tag("t_grn", "4", F.hole(30, "j"), "#2fbf71", 46)
tag("t_res1", "220 Ω", F.hole(16, "i"), "#ffb547", 12)
tag("t_res2", "220 Ω", F.hole(32, "i"), "#ffb547", 12)


def vis(group, on):
    for o in [group] + list(group.children_recursive):
        o.hide_render = not on


def fade(t, t0, t1, ramp=0.25):
    return smooth((t - t0) / ramp) * (1 - smooth((t - t1) / ramp))


def pop(t, t0):
    return 1.0 + 0.3 * max(0.0, 1 - (t - t0) / 0.3) * (t >= t0)


def cam_path(keys):
    def f(t):
        if t <= keys[0][0]:
            return keys[0][1], keys[0][2]
        for (t0, p0, q0), (t1, p1, q1) in zip(keys, keys[1:]):
            if t <= t1:
                u = (t - t0) / max(1e-6, t1 - t0)
                u = u * u * u * (u * (u * 6 - 15) + 10)
                return p0.lerp(p1, u), q0.lerp(q1, u)
        return keys[-1][1], keys[-1][2]
    return f


def orbit(center, radius, height, a0, a1, dur):
    def f(t):
        u = smooth(t / dur) * 0.6 + 0.4 * (t / dur)
        a = math.radians(a0 + (a1 - a0) * u)
        return center + V((radius * math.cos(a), radius * math.sin(a), height)), center
    return f


def set_zone(zone):
    for nm, o in LEDO.items():
        o["set"](1.0 if nm == zone else 0.0)


def draw_wires(groups_t):
    for nm, w in list(W.items()) + list(SW.items()):
        w["draw"](groups_t.get(nm, 1.0))


# car pose + reading (distance from the nose to the sensor face; out of range once it turns away)
def set_car(x, y, yaw):
    car.location = (x, y, 0)
    car.rotation_euler = (0, 0, yaw)


def base(t, car_pose=None, zone=None, angle=0.0, wires=None, teaser=False, arm_on=True):
    for tg in TAGS.values():
        tg["set"](0.0)
    for w in W.values():
        w["draw"](1.0)
    for w in SW.values():
        w["draw"](1.0)
    vis(car, car_pose is not None)
    if car_pose is not None:
        set_car(*car_pose)
    vis(rig["g"], teaser)
    for o in [rig_arm_mount, hc2] + list(hc2.children_recursive):
        o.hide_render = not teaser
    for pv in SWEEP:
        for o in [pv] + list(pv.children):
            o.hide_render = not teaser
    for o in [x for x in bpy.data.objects if x.name.startswith("rig_base")]:
        o.hide_render = not teaser
    for bd in BEADS:
        bd.hide_render = True
    for o in [arm] + list(arm.children_recursive):
        o.hide_render = not arm_on
    set_zone(zone)
    set_arm(angle)


# ======================================================================= scenario: a car driving at the barrier
def ease_pts(pts):
    """pts [(t, v)] piecewise: smooth between knots"""
    def f(t):
        if t <= pts[0][0]:
            return pts[0][1]
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t <= t1:
                return v0 + (v1 - v0) * smooth((t - t0) / max(1e-6, t1 - t0))
        return pts[-1][1]
    return f


def lin_pts(pts):
    def f(t):
        if t <= pts[0][0]:
            return pts[0][1]
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t <= t1:
                return v0 + (v1 - v0) * (t - t0) / max(1e-6, t1 - t0)
        return pts[-1][1]
    return f


class Scn:
    """car(t) -> (x, y, yaw) (nose position), dist(t) -> reading [cm], state(t) -> (angle, open)"""
    def __init__(self, car, dist, t0, t1, open0=False):
        self.car, self.dist, self.t0, self.t1 = car, dist, t0, t1
        self.state = sim_barrier(dist, t0, t1, open0)


def straight_car(dfn):
    return lambda t: (HCX, y_at(dfn(t)), 0.0)


# ---- scenario COLD: s01 car rolls up (closed, red), s02 it creeps to 14.7 and the arm lifts
def make_cold():
    t0 = SEGS["s01"]["start"] - 0.5
    t_lift = abs_word("s02", "lifts", default=SEGS["s02"]["start"] + 1.0)
    t_a = SEGS["s02"]["start"]
    dfn = ease_pts([(t0, 46.0), (SEGS["s01"]["end"] - 0.2, 18.0)])
    d2 = lin_pts([(SEGS["s01"]["end"] - 0.2, 18.0), (t_lift - 0.55, 17.9), (t_lift - 0.03, 14.6), (t_lift + 5.0, 14.6)])
    dist = lambda t: dfn(t) if t < SEGS["s01"]["end"] - 0.2 else d2(t)  # noqa: E731
    t1 = SEGS["s02"]["end"] + 2.0
    return Scn(straight_car(dist), dist, t0, t1)


# ---- scenario TEST: s21 approach, s22 open, s23 drive through, close 2 s later
FRONT_TURN = 9.0       # cm: the nose starts turning away once it is this close to the sensor


def make_test(t_go_override=None):
    t0 = SEGS["s21"]["start"] - 0.3
    t_cross = abs_word("s22", "rises", default=SEGS["s22"]["start"] + 1.2) - 0.20
    appr = lin_pts([(t0, 34.0), (t_cross - 1.5, 19.0), (t_cross, 15.0), (t_cross + 0.12, 14.6)])
    ease_a = ease_pts([(t0, 34.0), (t_cross - 1.5, 19.0)])
    d_hold = lambda t: ease_a(t) if t < t_cross - 1.5 else appr(t)  # noqa: E731
    t_end = SEGS["s23"]["end"] + 1.5
    # pre-run: when is the arm fully up?
    pre = sim_barrier(lambda t: d_hold(t), t0, t_cross + 3.0)
    t_od = next(t_cross + i * 0.005 for i in range(600) if pre(t_cross + i * 0.005)[0] >= 90)
    t_close_target = abs_word("s23", "arm", default=SEGS["s23"]["start"] + 3.0)
    t_go = t_go_override if t_go_override else max(t_od + 0.25, t_close_target - 2.05 - 1.45)
    # car integration (kinematic bicycle on the rear axle, 1/120 s)
    dt = 1.0 / 120
    n = int((t_end - t0) / dt) + 2
    xs, ys, yaws = [], [], []
    L_AX, REAR = 48.0, 64.0
    yaw = 0.0
    y0 = y_at(14.6)
    rx, ry = HCX, y0 - REAR
    turning, turn_t = False, 0.0
    for i in range(n):
        t = t0 + i * dt
        if t < t_go:
            fy = y_at(d_hold(t))
            xs.append(HCX), ys.append(fy), yaws.append(0.0)
            rx, ry, yaw = HCX, fy - REAR, 0.0
            continue
        v = 80.0 * smooth((t - t_go) / 0.55)
        fy_now = ry + REAR * math.cos(yaw)
        if not turning and fy_now >= y_at(FRONT_TURN):
            turning = True
        delta = 0.0
        if turning:
            turn_t += dt
            delta = rad(33) * smooth(turn_t / 0.35) * min(1.0, max(0.0, (rad(90) - yaw) / rad(22)))
        yaw += v * math.tan(delta) / L_AX * dt
        rx += -v * math.sin(yaw) * dt
        ry += v * math.cos(yaw) * dt
        xs.append(rx - REAR * math.sin(yaw)), ys.append(ry + REAR * math.cos(yaw)), yaws.append(yaw)

    def car_f(t):
        j = min(len(xs) - 1, max(0, int((t - t0) / dt)))
        return xs[j], ys[j], yaws[j]

    def dist(t):
        x, y, yw = car_f(t)
        if abs(yw) > rad(18) or y > FACE_Y - 5:
            return OUT_RANGE
        return (FACE_Y - y) / 10.0

    s = Scn(car_f, dist, t0, t_end)
    s.t_go, s.t_od, s.t_cross = t_go, t_od, t_cross
    return s


COLD, TEST = make_cold(), make_test()


# ---- geometry check: the arm must never touch the car; the car never touches the cabinet / breadboard
def check(scn, label):
    bad = []
    t = scn.t0
    while t < scn.t1:
        x, y, yaw = scn.car(t)
        ang = scn.state(t)[0]
        c, s_ = math.cos(yaw), math.sin(yaw)

        def to_local(p):
            dx, dy = p[0] - x, p[1] - y
            return (dx * c + dy * s_, -dx * s_ + dy * c, p[2])

        def hits(p, m=1.5):
            lx, ly, lz = to_local(p)
            if -80 - m < ly < m and abs(lx) < 27 + m and 0 < lz < 21 + m:
                return True
            return -66 - m < ly < -26 + m and abs(lx) < 19 + m and 19 < lz < 35 + m
        th = rad(ang)
        for s0 in range(-8, 105, 3):
            for off in (-4.0, 0.0, 4.0):
                for yo in (-1.5, 1.5):
                    px = X_P - s0 * math.cos(th) - off * math.sin(th)
                    pz = Z_P + s0 * math.sin(th) + off * math.cos(th)
                    if hits((px, Y_ARM + yo, pz)):
                        bad.append(("arm", round(t, 2), ang))
        for lx_ in (-27, 0, 27):
            for ly_ in (-80, -40, 0):
                wx, wy = x + lx_ * c - ly_ * s_, y + lx_ * s_ + ly_ * c
                if PL[0] - 3 < wx < PL[1] + 3 and PL[2] - 3 < wy < PL[3] + 3:
                    bad.append(("plinth", round(t, 2)))
                if wy > FACE_Y - 3 and wx > -50 and wx < 120:
                    bad.append(("board", round(t, 2)))
        t += 1 / 60
    print(f"CHECK {label}: {'clean' if not bad else 'HITS ' + str(sorted(set(bad))[:8])}", flush=True)


check(COLD, "cold")
check(TEST, "test")
print(f"CHECK test timing: cross {TEST.t_cross:.2f}  arm up {TEST.t_od:.2f}  car go {TEST.t_go:.2f}  "
      f"s23 {SEGS['s23']['start']:.2f}-{SEGS['s23']['end']:.2f}  arm-word {abs_word('s23', 'arm', default=-1):.2f}", flush=True)

_t = TEST.t_od
while _t < TEST.t1 and TEST.state(_t)[0] > 0 and not (TEST.state(_t)[0] == 90 and TEST.state(_t + 0.01)[0] < 90 and _t > TEST.t_od + 0.2):
    _t += 0.005
print(f"CHECK close starts at {_t:.2f}", flush=True)
if "--selftest" in argv:
    _bad = Scn(TEST.car, TEST.dist, TEST.t0, TEST.t1)
    _bad.state = lambda t: (0.0, False)
    check(_bad, "SELFTEST (must show hits)")

HCV = V((HCX, F.hole(HC0, "a").y, CAN_Z))
LEDC = (LEDO["red"]["top"] + LEDO["green"]["top"]) / 2
WIDE = V((60, -60, 10))
ARM_C = V((X_P - 45, Y_ARM, Z_P))
SV_C = V((X_S - 2, Y_S - 14, Z_P))

if "--probe" in argv:
    print("PROBE mm", {"sensor": tuple(HCV), "face_y": FACE_Y, "servo": tuple(SV_C),
                       "pivot": (X_P, Y_ARM, Z_P), "uno": tuple(uno.location),
                       **{nm: tuple(o["top"]) for nm, o in LEDO.items()}})
    print("PROBE pins", {nm: tuple(tg["at"]) for nm, tg in TAGS.items()})
    for sh in SHOTS:
        sid, start, end = sh["id"], sh["start"], sh["end"]
        if sid in ("cold_car", "cold_open", "test_approach", "test_open", "test_close"):
            scn = COLD if sid.startswith("cold") else TEST
            print("PROBE", sid, round((end - start) * FPS), "frames, nose (x, y, yaw)", scn.car(start), scn.car(end))
    sys.exit(0)


LENS, FOCUSF = {}, {}


def overhead(x, y, width):
    # 50 mm lens, 36 mm sensor. Keep a tiny Y offset so TRACK_TO has an unambiguous up axis.
    q = V((x, y, 12))
    return q + V((0, -0.01, width * 50 / 36)), q


def label_positions(positions):
    # A vertical lift projects onto the pin from above. Fan the leaders out in the board plane.
    for name, (x, y) in positions.items():
        tg = TAGS[name]
        tg["top"] = V((x, y, tg["at"].z))


# Look down from the Uno side so the long cable runs across the widescreen frame.
OVERVIEW = V((350, 112, 354)), V((73, -23, 12))
SERVO_LABELS = {"t_sv_sig": (9, 96), "t_sv_gnd": (157, 15), "t_sv_5v": (169, -20)}
SUMMARY = {**SERVO_LABELS, "t_red": (-70, 79), "t_grn": (-33, 89),
           "t_trig": (45, -60), "t_echo": (92, -42)}


# ======================================================================= shots
def shot_spec(sh):
    sid, dur = sh["id"], sh["end"] - sh["start"]
    wt = lambda w, n=0, default=None: word_t(sh, w, n, default)  # noqa: E731
    T0 = sh["start"]
    sfx = []

    def scn_state(scn):
        def st(t):
            ta = T0 + t
            ang, op = scn.state(ta)
            base(t, car_pose=scn.car(ta), zone="green" if op else "red", angle=ang)
        return st

    if V2 and sid in ("cold_car", "test_approach"):
        # Look past the lamps down the lane. Slide parallel to the frame as the car approaches.
        cold = sid == "cold_car"
        p, q = ((V((-236, 312, 155)), V((48, -142, 15))) if cold else
                (V((-209, 135, 120)), V((62, -115, 14))))
        camf = cam_path([(0, p, q), (dur, p + V((20, 16, 0)), q)])
        LENS[sid] = 65 if cold else 39
        red = wt("red", default=dur * 0.6)
        FOCUSF[sid] = lambda t: ARM_C.lerp(LEDC, 0.45 * smooth((t - red + 1.1) / 1.1))
        return camf, scn_state(COLD if cold else TEST), sfx

    if V2 and sid in ("cold_open", "test_open", "test_close"):
        # Leave room for the entire 90-degree lift and keep the same axis through the drive-through.
        LENS[sid] = 40
        # Cut closer on "the light is red again", after the car and arm have cleared.
        cut = wt("light", default=dur * 0.75) if sid == "test_close" else dur
        FOCUSF[sid] = lambda t: ARM_C.lerp(LEDC, 0.5) if t < cut else LEDO["red"]["top"]

        def camf(t):
            if t < cut:
                return V((-260, 112, 126)), V((65, -90, 46))
            return V((-100, 120, 66)), V((65, -76, 18))
        return camf, scn_state(COLD if sid == "cold_open" else TEST), sfx

    if sid == "cold_car":
        camf = cam_path([(0, V((HCX - 90, -820, 50)), V((HCX + 5, -170, 22))), (dur, V((HCX - 20, -820, 50)), V((HCX + 25, -170, 22)))])
        return camf, scn_state(COLD), sfx

    if sid == "cold_open":
        camf = cam_path([(0, V((HCX - 150, Y_ARM - 300, 80)), V((X_P - 30, Y_ARM + 5, 28))),
                         (dur, V((HCX - 130, Y_ARM - 290, 78)), V((X_P - 30, Y_ARM + 5, 30)))])
        return camf, scn_state(COLD), sfx

    if sid == "cold_title":
        camf = cam_path([(0, V((-330, -620, 280)), V((70, -60, 10))), (dur, V((260, -600, 500)), V((70, -140, 10)))])

        def st(t):
            if V2:   # continuity with cold_open (arm just opened, green): 17.5 cm is inside the 15-20 band -> stays open
                base(t, car_pose=(HCX, y_at(17.5), 0.0), zone="green", angle=90)
            else:
                base(t, car_pose=(HCX, y_at(17.5), 0.0), zone="red", angle=0)
        return camf, st, sfx

    if sid == "servo_intro":
        t90 = wt("there", default=dur - 2.0)
        camf = cam_path([(0, V((X_S + 70, Y_S - 135, 92)), SV_C), (dur, V((X_S + 70, Y_S - 135, 92)), SV_C)])

        def st(t):
            base(t, zone=None, angle=90 * smooth((t - t90) / 0.45), arm_on=False)
            draw_wires({})
        return camf, st, sfx

    if sid == "servo_door":
        t90 = wt("ninety", default=1.2)
        t_push = wt("push", default=dur - 2.0)

        def ang(t):
            a = 90 * smooth((t - t90) / 0.8)
            if t > t_push:
                u = t - t_push
                a -= 16 * math.exp(-5.0 * u) * math.sin(2 * math.pi * 2.2 * u) * smooth(u / 0.05)
            return a
        camf = cam_path([(0, V((X_P - 25, Y_ARM - 340, 52)), V((X_P - 38, Y_ARM, 50))), (dur, V((X_P - 25, Y_ARM - 340, 52)), V((X_P - 38, Y_ARM, 50)))])

        def st(t):
            base(t, zone=None, angle=ang(t))
        return camf, st, sfx

    if sid == "servo_pulse":
        t1_, t15, t2 = wt("one", default=3.0), wt("half", default=6.0), wt("two", default=9.0)
        sig = SW["w_sv_sig"]
        pts, L = sig["pts"], sig["len"]
        total = L[-1]
        beads = BEADS
        SPAC, SPEED = 90.0, 150.0

        def at_len(s):
            s = max(0.0, min(total, s))
            lo, hi = 0, len(L) - 1
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if L[mid] <= s:
                    lo = mid
                else:
                    hi = mid
            u = (s - L[lo]) / max(1e-6, L[hi] - L[lo])
            p = pts[lo].lerp(pts[hi], u)
            return p, (pts[hi] - pts[lo]).normalized()

        stops = [(0.0, 0.0), (t15 - 0.1, 0.0), (t15 + 0.3, 90.0), (t2 - 0.1, 90.0), (t2 + 0.4, 180.0)]
        a_f = ease_pts(stops)
        cen = V((X_S + 10, Y_S - 10, 26))
        camf = cam_path([(0, cen + V((55, -190, 120)), cen + V((0, 40, -8))), (dur, cen + V((55, -190, 120)), cen + V((0, 40, -8)))])

        def st(t):
            base(t, zone=None, angle=a_f(t))
            pw = 6.0 if t < t15 else (9.0 if t < t2 else 12.0)          # slowed-down pulse length (1 / 1.5 / 2 ms)
            for i, bd in enumerate(beads):
                s = (SPEED * t + i * SPAC) % (SPAC * len(beads))
                p, d = at_len(total - s)
                d = -d
                bd.location = p
                bd.rotation_quaternion = d.to_track_quat("X", "Z")
                bd.scale = (pw, 1.0, 1.0)
                bd.hide_render = s > total
        return camf, st, sfx

    if sid == "wire_servo":
        names = GROUP_SV
        tcut = dur * 0.58
        pa = (V((X_S + 200, Y_S - 330, 430)), V((X_S - 25, Y_S + 55, 5)))
        pb = (V((185, -70, 190)), V((95, 46, 12)))
        if V2:
            # Cut to a steeper view along the leads, keeping the servo and all three ends together.
            pa, pb = OVERVIEW, (V((205, -27, 383)), V((92, -27, 12)))

        def camf(t):
            return pa if t < tcut else pb

        def st(t):
            base(t, zone=None)
            gt = {nm: 0.0 for nm in names}
            for i, nm in enumerate(names):
                gt[nm] = smooth((t - 0.5 - i * 1.5) / 1.3)
            draw_wires(gt)
            if V2:
                label_positions(SERVO_LABELS if t < tcut else
                                {"t_sv_sig": (43, -30), "t_sv_gnd": (147, 77), "t_sv_5v": (150, -4)})
            for i, (tn, nm) in enumerate(zip(["t_sv_gnd", "t_sv_5v", "t_sv_sig"], names)):
                t_on = 0.5 + i * 1.5 + 1.2
                TAGS[tn]["set"](fade(t, t_on, dur + 1), pop(t, t_on))
        return camf, st, sfx

    if sid in ("wire_hc", "wire_leds"):
        grp = "hc" if sid == "wire_hc" else "leds"
        names = GROUPS[grp]
        if V2:
            # All four wires have landed before the cut on "trig" / "green".
            if grp == "hc":
                tcut = wt("trig", default=dur * 0.5)
                pa, pb = overhead(72, 23, 146), overhead(72, 32, 180)
                labels = {"t_vcc": (23, 17), "t_trig": (48, 39), "t_echo": (96, 39), "t_gnd": (118, 17)}
                after = {"t_vcc": (10, 22), "t_trig": (14, 59), "t_echo": (134, 59), "t_gnd": (135, 22)}
            else:
                tcut = wt("green", default=dur * 0.6)
                pa, pb = overhead(17, 36, 135), OVERVIEW
                labels = {"t_red": (-21, 54), "t_grn": (20, 54), "t_res1": (-4, 10), "t_res2": (35, 10)}
                after = SUMMARY

            def camf(t):
                return pa if t < tcut else pb
        elif grp == "hc":
            camf = cam_path([(0, V((HCX - 50, -200, 140)), V((HCX - 5, 18, 12))), (dur, V((HCX + 0, -200, 140)), V((HCX + 45, 18, 12)))])
        else:
            camf = cam_path([(0, V((10, -170, 170)), V((22, 24, 10))), (dur, V((22, -170, 170)), V((22, 24, 10)))])

        def st(t):
            base(t, zone=None)
            gt = {nm: 0.0 for nm in names}
            for i, nm in enumerate(names):
                gt[nm] = smooth((t - 0.4 - i * 0.7) / 0.6)
            draw_wires(gt)
            if V2:
                label_positions(labels if t < tcut else after)
                if grp == "leds" and t >= tcut:
                    for tn in SUMMARY:
                        TAGS[tn]["set"](1.0, 1.15)
                    return
            if grp == "hc":
                for i, tn in enumerate(["t_vcc", "t_trig", "t_echo", "t_gnd"]):
                    TAGS[tn]["set"](fade(t, 0.4 + i * 0.7, dur + 1), pop(t, 0.4 + i * 0.7))
            else:
                TAGS["t_res1"]["set"](fade(t, 0.3, dur + 1), 1.0)
                TAGS["t_res2"]["set"](fade(t, 0.3, dur + 1), 1.0)
                TAGS["t_grn"]["set"](fade(t, 0.6, dur + 1), pop(t, 0.6))
                TAGS["t_red"]["set"](fade(t, 1.8, dur + 1), pop(t, 1.8))
        return camf, st, sfx

    if sid == "step1_sweep":
        t_sw = wt("sweeps", default=dur * 0.45)
        seq = [0, 90, 180, 90, 0]
        stops = [(0.0, 45.0)]
        for i, a in enumerate(seq):
            tt_ = t_sw + i * 0.6
            stops += [(tt_, stops[-1][1]), (tt_ + 0.18 if abs(a - stops[-1][1]) < 100 else tt_ + 0.3, float(a))]
        a_f = lin_pts(stops)
        camf = cam_path([(0, V((X_P - 5, Y_ARM - 420, 58)), V((X_P, Y_ARM, 52))), (dur, V((X_P - 5, Y_ARM - 420, 58)), V((X_P, Y_ARM, 52)))])

        def st(t):
            base(t, zone=None, angle=a_f(t))
        return camf, st, sfx

    if sid in ("test_approach", "test_open", "test_close"):
        cx = HCX
        if sid == "test_approach":
            camf = cam_path([(0, V((cx - 300, Y_ARM - 540, 150)), V((cx + 20, Y_ARM - 90, 20))),
                             (dur, V((cx - 220, Y_ARM - 530, 140)), V((cx + 40, Y_ARM - 80, 20)))])
        elif sid == "test_open":
            camf = cam_path([(0, V((cx - 215, Y_ARM - 330, 120)), V((cx + 30, Y_ARM - 25, 24))),
                             (dur, V((cx - 215, Y_ARM - 330, 120)), V((cx + 30, Y_ARM - 25, 24)))])
        else:
            t_led = wt("red", 0, default=dur * 0.7)
            pa = (V((cx - 215, Y_ARM - 330, 120)), V((cx + 5, Y_ARM + 10, 24)))
            pb = (V((LEDC.x - 40, LEDC.y - 150, 95)), V((LEDC.x, LEDC.y, 14)))

            def camf(t):
                if t < t_led - 0.25:
                    return pa
                u = min(1.0, max(0.0, (t - (t_led - 0.25)) / (dur - t_led + 0.25)))
                p, q = pb
                return p + (q - p).normalized() * (u * u * (3 - 2 * u)) * 18.0, q
        return camf, scn_state(TEST), sfx

    if sid == "next_teaser":
        t_arm = 0.6
        c = V((TX - 5.4, TY - 10, 30))
        camf = orbit(c, 230, 120, -125, -62, dur)

        def st(t):
            base(t, zone="green", angle=0, teaser=True)
            yaw = rad(58) * math.sin(2 * math.pi * max(0.0, t - 0.3) / 3.2)
            rig["horn"].rotation_euler = (0, 0, yaw)
            for i, pv in enumerate(SWEEP):
                yy = rad(58) * math.sin(2 * math.pi * max(0.0, t - 0.3 - i * 0.05) / 3.2)
                pv.rotation_euler = (0, 0, yy - rad(90))
        return camf, st, sfx

    if sid == "outro":
        camf = cam_path([(0, V((75, -500, 300)), V((75, -55, 6))), (dur, V((75, -500, 300)), V((75, -55, 6)))])

        def st(t):
            ph = t % 8.0
            ang = 90 * smooth((ph - 2.0) / 0.9) * (1 - smooth((ph - 5.0) / 0.9))
            base(t, zone="green" if 2.0 <= ph < 5.9 else "red", angle=ang)
        return camf, st, sfx

    raise KeyError("no spec for shot " + sid)


# ======================================================================= render
os.makedirs(OUT, exist_ok=True)
sc.render.image_settings.file_format = "PNG"
FSTOP = {"servo_intro": 8.0, "servo_door": 11.0, "servo_pulse": 9.0, "step1_sweep": 12.0, "wire_servo": 18.0, "outro": 22.0,
         "cold_title": 18.0}
STYLE = {"cold_car": "truck", "cold_open": "lock", "cold_title": "orbit", "servo_intro": "push", "servo_door": "lock",
         "servo_pulse": "lock", "wire_servo": "keep", "wire_hc": "truck", "wire_leds": "push", "step1_sweep": "lock",
         "test_approach": "truck", "test_open": "lock", "test_close": "keep", "next_teaser": "orbit", "outro": "lock"}
if V2:
    FSTOP.update(cold_car=40, test_approach=24, cold_open=28, test_open=28, test_close=28)
    # Explicit locks and hard cuts. camgrammar's "lock" adds a 3% creep during connections.
    STYLE.update(cold_open="keep", test_open="keep", wire_hc="keep", wire_leds="keep")
    FSTOP.update(wire_servo=24, wire_hc=24, wire_leds=24)
index, OVL, ANCH = [], {}, {}
for sh in SHOTS:
    if ONLY and sh["id"] not in ONLY:
        continue
    camf, st, sfx = shot_spec(sh)
    camf = restyle(STYLE.get(sh["id"], "push"), camf, sh["end"] - sh["start"])
    cam.data.dof.aperture_fstop = FSTOP.get(sh["id"], 14.0)
    cam.data.lens = LENS.get(sh["id"], 50)
    fof = FOCUSF.get(sh["id"])
    cam.data.dof.focus_object = None if fof else tgt
    n = max(1, round((sh["end"] - sh["start"]) * FPS))
    index.append({"id": sh["id"], "segs": sh["segs"], "start": sh["start"], "frames": n,
                  "sfx": [{"t": round(sh["start"] + t, 3), "kind": kd} for t, kd in sorted(sfx)], "beeps": []})
    if STILLS:
        frames = [f for f in FRAMES if f <= n] if FRAMES else sorted({1, n // 2 + 1, n})
        outdir = os.path.join(OUT, "stills")
    else:
        frames = FRAMES or list(range(1, n + 1))
        outdir = os.path.join(OUT, "shots", sh["id"])
    os.makedirs(outdir, exist_ok=True)
    for f in frames:
        path = os.path.join(outdir, (sh["id"] + "_" if STILLS else "") + f"f_{f:04d}.png")
        skip = os.path.exists(path) and not (STILLS or FRAMES)
        t = (f - 1) / FPS
        p, q = camf(t)
        cam.location = p * MM
        tgt.location = q * MM
        if fof:
            cam.data.dof.focus_distance = (fof(t) - p).length * MM
        st(t)
        bpy.context.view_layer.update()
        ov = []
        for tg in TAGS.values():
            if tg["on"] > 0.02:
                a2 = world_to_camera_view(sc, cam, tg["at"] * MM)
                b2 = world_to_camera_view(sc, cam, tg["top"] * MM)
                if a2.z > 0:
                    ov.append({"text": tg["text"], "color": tg["color"], "on": round(tg["on"], 3), "scale": tg["scale"],
                               "a": [round(a2.x, 4), round(1 - a2.y, 4)], "b": [round(b2.x, 4), round(1 - b2.y, 4)]})
        OVL.setdefault(sh["id"], {})[str(f)] = ov
        ANCH.setdefault(sh["id"], {})[str(f)] = None
        if skip:
            continue
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print("frame", sh["id"], f, "/", n, flush=True)
if STILLS:
    for sid, fo in OVL.items():
        json.dump(fo, open(os.path.join(OUT, "stills", sid + "_overlay.json"), "w"))
elif not FRAMES:
    for sid, fo in OVL.items():
        json.dump(fo, open(os.path.join(OUT, "shots", sid, "overlay.json"), "w"))
        json.dump(ANCH.get(sid, {}), open(os.path.join(OUT, "shots", sid, "anchors.json"), "w"))
ip = os.path.join(OUT, "shots.json")
prev = []
if os.path.exists(ip) and (ONLY or STILLS or FRAMES):
    prev = [x for x in json.load(open(ip)) if x["id"] not in {i["id"] for i in index}]
json.dump(sorted(prev + index, key=lambda x: x["start"]), open(ip, "w"), indent=1)
print("SHOTS_DONE", len(index))
