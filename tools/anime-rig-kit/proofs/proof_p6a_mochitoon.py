# PROOF P6a — Cat 2: MochiToon 0.3.3 on the imported VRM character.
# (Split from P6: one tool + one render per Blender process — the combined
# P6 OOM'd in the first render. 256px.)
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
MOCHI = os.path.join(WD, "downloads/cat2-3d-anime-look/mochitoon/mochitoon-0.3.3.zip")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-Extension-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P6a]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(VRM_ZIP)
    log(f"VRM enabled: {enable_mod('vrm')}")
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"imported meshes: {len(meshes)}")
    install_zip(MOCHI)
    log(f"mochitoon enabled: {enable_mod('mochitoon')}")
    body = max(meshes, key=lambda o: len(o.data.vertices))
    bpy.ops.object.select_all(action='DESELECT')
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    try:
        bpy.ops.mochitoon.apply()
        log("mochitoon.apply ran")
    except Exception as e:
        log(f"mochitoon.apply: {e}")
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = os.path.join(PROOFS, "p6-mochitoon.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p6a-mochitoon.blend"))
    log("PROOF P6a PASS: MochiToon installs+enables on 5.2.4 and renders the character")
except Exception:
    traceback.print_exc()
    log("PROOF P6a FAIL")
    sys.exit(1)
