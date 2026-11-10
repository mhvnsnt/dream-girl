#!/usr/bin/env python3
"""
Dream Girl puppet — proof render set (18 frames).

Run against a built test puppet:
  blender -b rig/DG_TEST_PUPPET.blend --factory-startup \
      --python rig/render_proof.py -- /path/to/rig-proof

Sets proved, each by changing ONLY its own control:
  * turntable — front/back are VIEW-set cuts (CTRL_VIEW); the 40-degree
    and 90-degree frames are true 3D spins of the master TQ set via the
    PUPPET root empty (rotating the armature alone is a no-op for
    GP-bound art — see docs/RIG-SYSTEM.md §6.5).
  * mouth strip — 6 mouths, only CTRL_MOUTH.MOUTH changes.
  * eye set — OPEN/HALF/BLINK/HAPPY + gaze, only CTRL_EYES.EYES /
    CTRL_GAZE change.
  * poses — POSES_LIBRARY action frames 10 (WAVE) and 20 (AKIMBO).
"""
import bpy, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/rig-proof"
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
rig = bpy.data.objects["RIG"]
root = bpy.data.objects["PUPPET"]

def prop(bone, name, val):
    rig.pose.bones[bone][name] = val

def render(name):
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

def reset():
    root.rotation_euler = (0, 0, 0)
    prop("CTRL_VIEW", "VIEW", 1)
    prop("CTRL_MOUTH", "MOUTH", 1)
    prop("CTRL_EYES", "EYES", 0)
    rig.pose.bones["CTRL_GAZE"].location = (0, 0, 0)
    sc.frame_set(1)

# --- turntable ---
reset(); render("turntable_0_base_TQ")
reset(); prop("CTRL_VIEW", "VIEW", 0); render("turntable_1_front")
reset(); root.rotation_euler = (0, math.radians(40), 0); render("turntable_2_threequarter")
reset(); root.rotation_euler = (0, math.radians(90), 0); render("turntable_3_side")
reset(); prop("CTRL_VIEW", "VIEW", 2); render("turntable_4_back")

# --- mouth-swap strip: ONLY the CTRL_MOUTH property changes ---
for m, label in [(1, "REST"), (2, "BMP"), (4, "NSTD"), (6, "O1"), (7, "O2"), (10, "SMILE")]:
    reset(); prop("CTRL_MOUTH", "MOUTH", m)
    render(f"mouth_{m:02d}_{label}")

# --- eye-swap set: ONLY the CTRL_EYES property changes ---
for e, label in [(0, "OPEN"), (1, "HALF"), (2, "BLINK"), (3, "HAPPY")]:
    reset(); prop("CTRL_EYES", "EYES", e)
    render(f"eyes_{e}_{label}")

# --- gaze: pupils follow CTRL_GAZE ---
reset(); rig.pose.bones["CTRL_GAZE"].location = (0.025, 0.006, 0)
render("eyes_gaze_right")

# --- pose library proof: bones deform the art ---
reset(); sc.frame_set(10); render("pose_wave_f10")
reset(); sc.frame_set(20); render("pose_akimbo_f20")
print("PROOF DONE ->", OUT)
