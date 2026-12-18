"""Thumbnail hero frames for Arduino Made Simple #3 (same set as ep03_3d.py, nothing rendered from its shot list).

    blender -b -P uno/video/ep03/b3d/thumb.py -- [<outdir>] [--try]
Writes hero_a.png (car at the raised barrier arm, green LED on; text on the dark horizon) and
hero_b.png (wide 3/4 of the whole build, car under the open barrier). --try renders small, fast previews try_*.png.
Text is added by uno/video/ep03/make_thumbs.mjs.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
SRC = os.path.join(HERE, "ep03_3d.py")
code = open(SRC, encoding="utf-8").read()
code = code[:code.index("# ======================================================================= render")]
user = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
TRY = "--try" in user
user = [a for a in user if a != "--try"]
sys.argv = [sys.argv[0], "-b", "-P", SRC, "--"]          # the scene script reads its own options from argv
g = {"__name__": "ep03_scene", "__file__": SRC}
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

# the barrier has just opened for the car: arm up, green LED glowing harder than in the video
HCX, y_at, X_P, Y_ARM = g["HCX"], g["y_at"], g["X_P"], g["Y_ARM"]
g["base"](0.0, car_pose=(HCX, y_at(11), 0.0), zone="green", angle=62)   # mid-swing reads as "opening"
g["LEDO"]["green"]["set"](2.2)
bpy.context.view_layer.update()

VIEWS = {
    # A: low side-front view of car + raised arm (like cold_open), dark horizon on top holds the text
    "hero_a": (V((HCX - 200, Y_ARM - 330, 92)), V((X_P - 55, Y_ARM + 5, 52)), 60, 8.0),
    # B: 3/4 of the whole build, car under the open barrier, build in the right two thirds
    "hero_b": (g["WIDE"] + V((-300, -430, 300)), g["WIDE"] + V((-60, -60, 30)), 52, 9.0),
}
if os.environ.get("EP3_V2") == "1":   # 18 Dec re-edit look: green mat, bright LEDs; same low view as A
    VIEWS = {"hero_c": VIEWS["hero_a"]}
for name, (p, q, lens, fstop) in VIEWS.items():
    cam.location = p * MM
    tgt.location = q * MM
    cam.data.lens = lens
    cam.data.dof.aperture_fstop = fstop
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(out, ("try_" if TRY else "") + name + ".png")
    bpy.ops.render.render(write_still=True)
print("THUMB_HERO_DONE", out)
