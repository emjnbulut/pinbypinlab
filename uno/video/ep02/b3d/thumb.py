"""Thumbnail hero frames for Arduino Made Simple #2 (same set as ep02_3d.py, nothing rendered from its shot list).

    blender -b -P uno/video/ep02/b3d/thumb.py -- [<outdir>] [--try]
Writes hero_a.png (car right in front of the sensor, red LED on, sound waves; text space on the left) and
hero_b.png (wide 3/4 of the whole build, car close, red LED). --try renders small, fast previews try_*.png.
Text is added by uno/video/ep02/make_thumbs.mjs.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
SRC = os.path.join(HERE, "ep02_3d.py")
code = open(SRC, encoding="utf-8").read()
code = code[:code.index("# ======================================================================= render")]
user = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
TRY = "--try" in user
user = [a for a in user if a != "--try"]
sys.argv = [sys.argv[0], "-b", "-P", SRC, "--"]          # the scene script reads its own options from argv
g = {"__name__": "ep02_scene", "__file__": SRC}
exec(compile(code, SRC, "exec"), g)

import bpy  # noqa: E402
V, MM = g["V"], g["MM"]
out = os.path.abspath(user[0]) if user else os.path.join(HERE, "build", "thumbs")
os.makedirs(out, exist_ok=True)
sc, cam, tgt = g["sc"], g["cam"], g["tgt"]
if TRY:
    sc.render.resolution_percentage = 40
if hasattr(sc.eevee, "taa_render_samples"):
    sc.eevee.taa_render_samples = 16 if TRY else int(os.environ.get("UK_SAMPLES", "128"))

CAR_CM = 15
g["base"](0.0, car_cm=CAR_CM, wall_on=False, pulses=True, zone="red")
g["LEDO"]["red"]["set"](2.2)                               # a thumbnail can glow harder than the video
# a frozen wave train between the sensor and the car's nose: outgoing arcs + one echo coming back
FACE_Y, y_at, CAN_T, CAN_R = g["FACE_Y"], g["y_at"], g["CAN_T"], g["CAN_R"]
travel = FACE_Y - y_at(CAR_CM)
for i, p in enumerate(g["PULSE"]):
    if i < 6:
        d_ = travel * (0.08 + 0.085 * i)
        g["place_pulse"](p, CAN_T + V((0, -d_, 0)), 5 + 0.10 * d_, True)
    elif i == 6:
        d_ = travel * 0.36
        g["place_pulse"](p, CAN_R + V((0, -d_, 0)), 5 + 0.10 * d_, False)
    else:
        p.hide_render = True
bpy.context.view_layer.update()

HCX = g["HCX"]
MID = (FACE_Y + y_at(CAR_CM) - 45) / 2
VIEWS = {
    # A: side view like the echo shot - sensor left, waves, car right; the dark horizon on top holds the text
    "hero_a": (V((HCX - 470, MID + 32, 105)), V((HCX, MID + 32, 34)), 66, 8.0),
    # B: 3/4 of the whole build, car close, red LED glowing; build kept in the right two thirds
    "hero_b": (g["WIDE"] + V((-170, -330, 210)), g["WIDE"] + V((10, -95, 0)), 42, 9.0),
}
if os.environ.get("EP2_V2") == "1":   # 16 Dec re-edit look: green mat; ONE focus = the glowing red LED, car looming
    RED = g["LEDO"]["red"]["top"]
    VIEWS = {"hero_c": VIEWS["hero_a"]}   # same side view as A (car nose in the waves), green mat + bright red LED
for name, (p, q, lens, fstop) in VIEWS.items():

    cam.location = p * MM
    tgt.location = q * MM
    cam.data.lens = lens
    cam.data.dof.aperture_fstop = fstop
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(out, ("try_" if TRY else "") + name + ".png")
    bpy.ops.render.render(write_still=True)
print("THUMB_HERO_DONE", out)
