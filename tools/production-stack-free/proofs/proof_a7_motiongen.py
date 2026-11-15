# PROOF A7 — Motion Gen v1.2.0 install+enable on Blender 5.2.4
# Installable built from source (docs-site zip is a dead 404). Install + enable
# only. Do NOT download the models (latest.ckpt 1.8 GB + Qwen GGUF 5.8 GB) and
# do NOT run generation — that needs a GPU machine (8 GB VRAM min; CPU-only
# needs 32 GB RAM, this VM has 8 GB). Record the GPU-machine requirement.
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a7_motiongen.py
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W
from install_helper import install_zip, enable_mod

TAG = "A7"
MG_ZIP = os.path.join(PULLIN, "downloads/cat6-andy-stack/motion-gen/motion_gen-v1.2.0.zip")

try:
    W.clean_scene()
    W.log(TAG, f"zip size: {os.path.getsize(MG_ZIP)} bytes")
    kind = install_zip(MG_ZIP)
    W.log(TAG, f"install kind: {kind}")
    ok = enable_mod('motion_gen')
    W.log(TAG, f"motion_gen enabled: {ok}")
    prefs = bpy.context.preferences.addons.get('motion_gen') or bpy.context.preferences.addons.get('bl_ext.user_default.motion_gen')
    W.log(TAG, f"preferences record present: {prefs is not None}")
    mg_ops = [n for n in dir(bpy.ops) if 'motion' in n.lower()]
    W.log(TAG, f"motion-related op groups: {mg_ops}")
    # list the add-on's own operators without invoking anything heavy
    try:
        import bl_ext.user_default.motion_gen as mg
        W.log(TAG, f"motion_gen module imported: {mg.__file__}")
    except Exception as e:
        W.log(TAG, f"direct module import note: {e}")
    assert ok, "MOTION GEN ENABLE FAILED"
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a7-motiongen.blend"))
    W.log(TAG, "PROOF A7 PASS (install+enable only): Motion Gen v1.2.0 installs+enables on 5.2.4.")
    W.log(TAG, "GPU-MACHINE REQUIREMENT (recorded, not run): model download (latest.ckpt 1.8 GB + Qwen GGUF 5.8 GB) + generation need 8 GB VRAM min (24 GB+ recommended) or CPU-only with 32 GB RAM min (40-60x slower) + 15-20 GB free disk. This VM has 8 GB RAM and software GL only — generation is BLOCKED here and owed on a GPU machine.")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A7 FAIL")
    sys.exit(1)
