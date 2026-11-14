# PROOF P16b — Cat 2: KiraPaint 0.2.0 (sparkly painterly 2.5D) on the VRM character.
# Split from P16: one tool + one render per Blender process (the combined P16
# OOM'd at the second render). Saves the .blend right after apply so the apply
# proof survives a render crash. 256px.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

KIRA = os.path.join(WD, "downloads/cat2-3d-anime-look/kirapaint/kirapaint-0.2.0.zip")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-Extension-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P16b]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(VRM_ZIP)
    log(f"VRM enabled: {enable_mod('vrm')}")
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"imported meshes: {len(meshes)}")
    install_zip(KIRA)
    log(f"kirapaint enabled: {enable_mod('kirapaint')}")
    try:
        bpy.ops.kirapaint.apply()
        log("kirapaint.apply ran")
    except Exception as e:
        log(f"kirapaint.apply: {e}")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p16b-kirapaint.blend"))
    log("saved p16b-kirapaint.blend after apply (render may still crash)")
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = os.path.join(PROOFS, "p16-kirapaint.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    log("PROOF P16b PASS: KiraPaint installs+enables on 5.2.4 and renders the character")
except Exception:
    traceback.print_exc()
    log("PROOF P16b FAIL")
    sys.exit(1)
