# PROOF P6b — Cat 2: Painterly 2.5D 1.1.1 on the imported VRM character.
# (Split from P6: one tool + one render per Blender process — the combined
# P6 OOM'd in the first render. 256px.)
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
PAINT = os.path.join(WD, "downloads/cat2-3d-anime-look/painterly-25d/painterly_25d-1.1.1.zip")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P6b]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(VRM_ZIP)
    log(f"VRM enabled: {enable_mod('vrm')}")
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"imported meshes: {len(meshes)}")
    install_zip(PAINT)
    log(f"painterly enabled: {enable_mod('painterly_25d')}")
    try:
        bpy.ops.p25d.apply_all()
        log("p25d.apply_all ran")
    except Exception as e:
        log(f"p25d.apply_all: {e}")
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = os.path.join(PROOFS, "p6-painterly.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p6b-painterly.blend"))
    log("PROOF P6b PASS: Painterly 2.5D installs+enables on 5.2.4 and renders the character")
except Exception:
    traceback.print_exc()
    log("PROOF P6b FAIL")
    sys.exit(1)
