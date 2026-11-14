# P7 INPUT BUILDER — fresh single Female VRM import for the EL4CTEO toon test.
# Prints mesh names (needed for toon_setup.py --objects) and saves p7-input.blend.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

VRM = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P7IN]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-Extension-4_10_5.zip"))
    enable_mod("vrm")
    bpy.ops.import_scene.vrm(filepath=VRM)
    meshes = [o.name for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"meshes: {meshes}")
    assert meshes, "VRM IMPORT PRODUCED NO MESHES — check the VRM path"
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p7-input.blend"))
    log("PROOF P7IN DONE")
except Exception:
    traceback.print_exc()
    log("PROOF P7IN FAIL")
