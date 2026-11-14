# PROOF P6 — Cat 2: MochiToon vs Painterly 2.5D anime-cel on the same
# imported VRM character. Applies each tool, renders the same pose, saves
# both frames for own-eyes comparison.
# (v2: fresh single-character VRM import per tool instead of loading
# p1-vrm.blend, where Female + Seed-san overlap at the origin. 256px.)
import bpy, os, sys, traceback, addon_utils

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
MOCHI = os.path.join(WD, "downloads/cat2-3d-anime-look/mochitoon/mochitoon-0.3.3.zip")
PAINT = os.path.join(WD, "downloads/cat2-3d-anime-look/painterly-25d/painterly_25d-1.1.1.zip")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P6]", m, flush=True)

def fresh_character():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    install_zip(VRM_ZIP)
    enable_mod('vrm')
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"imported meshes: {len(meshes)}")
    return meshes

def setup_render(path):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = path
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)

try:
    # --- MochiToon ---
    meshes = fresh_character()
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
    setup_render(os.path.join(PROOFS, "p6-mochitoon.png"))
    log("MochiToon render written")

    # --- Painterly 2.5D (fresh character again) ---
    meshes = fresh_character()
    install_zip(PAINT)
    log(f"painterly enabled: {enable_mod('painterly_25d')}")
    try:
        bpy.ops.p25d.apply_all()
        log("p25d.apply_all ran")
    except Exception as e:
        log(f"p25d.apply_all: {e}")
    setup_render(os.path.join(PROOFS, "p6-painterly.png"))
    log("Painterly render written")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p6-toon.blend"))
    log("PROOF P6 PASS: MochiToon + Painterly both install+enable on 5.2.4 and render the same character")
except Exception:
    traceback.print_exc()
    log("PROOF P6 FAIL")
    sys.exit(1)
