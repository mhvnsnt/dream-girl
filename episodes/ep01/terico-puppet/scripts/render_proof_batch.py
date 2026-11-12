#!/usr/bin/env python3
"""Dream Girl puppet — proof render set, BATCHED (OOM mitigation).

Same 18 frames as render_proof.py, but renders only the frames named in
argv[1] (comma-separated) so one Blender process never holds the whole
set while sibling lanes are also rendering on this 8GB box.

  blender -b DG_TERICO_PUPPET.blend --factory-startup \
      --python scripts/render_proof_batch.py -- proofs/renders turntable_1_front,turntable_4_back
"""
import bpy, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/rig-proof"
ONLY = set(argv[1].split(",")) if len(argv) > 1 and argv[1] else None
# argv[2] = resolution percentage (default 100). 50% halves the EEVEE
# framebuffer — the OOM mitigation for a crowded 8GB box: the .blend's
# 34 image planes are small, the render buffers are what spikes.
RES = int(argv[2]) if len(argv) > 2 and argv[2].isdigit() else 100
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
sc.render.resolution_percentage = RES
print("BATCH resolution", RES, "%", flush=True)
rig = bpy.data.objects["RIG"]
root = bpy.data.objects["PUPPET"]

def prop(bone, name, val):
    rig.pose.bones[bone][name] = val

def render(name):
    if ONLY is not None and name not in ONLY:
        return
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

def reset():
    # Default view is FRONT (0). (Bug fixed 2026-11-11 ~23:05 UTC by the
    # continuation lane: reset() used to set VIEW=1 (TQ), so every mouth /
    # eye / gaze / pose frame rendered as the small TQ head only — the
    # loop's mouth_01/02/04/06/07/10 frames are pixel-identical TQ heads.
    # turntable_0 sets VIEW=1 explicitly below.)
    root.rotation_euler = (0, 0, 0)
    prop("CTRL_VIEW", "VIEW", 0)
    prop("CTRL_MOUTH", "MOUTH", 1)
    prop("CTRL_EYES", "EYES", 0)
    rig.pose.bones["CTRL_GAZE"].location = (0, 0, 0)
    sc.frame_set(1)

# --- turntable ---
reset(); prop("CTRL_VIEW", "VIEW", 1); render("turntable_0_base_TQ")
reset(); prop("CTRL_VIEW", "VIEW", 0); render("turntable_1_front")
reset(); root.rotation_euler = (0, math.radians(40), 0); render("turntable_2_threequarter")
reset(); root.rotation_euler = (0, math.radians(90), 0); render("turntable_3_side")
reset(); prop("CTRL_VIEW", "VIEW", 2); render("turntable_4_back")

# --- mouth-swap strip: ONLY the CTRL_MOUTH property changes ---
# FRONT view (VIEW=0): the mouth/eye strips are front-view pieces, so the
# swap frames must render in FRONT. reset() defaults to TQ (VIEW=1) —
# rendering the swaps in TQ showed only the TQ head and proved nothing
# (all pre-fix mouth/eye frames were pixel-identical to the base frames).
for m, label in [(1, "REST"), (2, "BMP"), (4, "NSTD"), (6, "O1"), (7, "O2"), (10, "SMILE")]:
    reset(); prop("CTRL_VIEW", "VIEW", 0); prop("CTRL_MOUTH", "MOUTH", m)
    render(f"mouth_{m:02d}_{label}")

# --- eye-swap set: ONLY the CTRL_EYES property changes ---
for e, label in [(0, "OPEN"), (1, "HALF"), (2, "BLINK"), (3, "HAPPY")]:
    reset(); prop("CTRL_VIEW", "VIEW", 0); prop("CTRL_EYES", "EYES", e)
    render(f"eyes_{e}_{label}")

# --- gaze: pupils follow CTRL_GAZE ---
reset(); prop("CTRL_VIEW", "VIEW", 0); rig.pose.bones["CTRL_GAZE"].location = (0.025, 0.006, 0)
render("eyes_gaze_right")

# --- pose library proof: bones deform the art ---
reset(); sc.frame_set(10); render("pose_wave_f10")
reset(); sc.frame_set(20); render("pose_akimbo_f20")
print("PROOF BATCH DONE ->", OUT)
