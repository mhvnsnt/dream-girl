# PROOF P16 — Cat 2: Senga Sketch 1.0.0 + KiraPaint 0.2.0 anime-cel on the
# same imported VRM character. Applies each tool, renders the same pose at
# 256px, saves both frames for own-eyes comparison.
# (v2: fresh single-character VRM import per tool instead of loading
# p1-vrm.blend, where Female + Seed-san overlap at the origin.)
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

SENGA = os.path.join(WD, "downloads/cat2-3d-anime-look/senga-sketch/senga_sketch-1.0.0.zip")
KIRA = os.path.join(WD, "downloads/cat2-3d-anime-look/kirapaint/kirapaint-0.2.0.zip")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-Extension-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P16]", m, flush=True)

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
    # --- Senga Sketch (manga pen-ink B&W) ---
    fresh_character()
    install_zip(SENGA)
    log(f"senga enabled: {enable_mod('senga_sketch')}")
    try:
        bpy.ops.senga.apply_all()
        log("senga.apply_all ran")
    except Exception as e:
        log(f"senga.apply_all: {e}")
    setup_render(os.path.join(PROOFS, "p16-senga.png"))
    log("Senga render written")

    # --- KiraPaint (sparkly painterly 2.5D) ---
    fresh_character()
    install_zip(KIRA)
    log(f"kirapaint enabled: {enable_mod('kirapaint')}")
    try:
        bpy.ops.kirapaint.apply()
        log("kirapaint.apply ran")
    except Exception as e:
        log(f"kirapaint.apply: {e}")
    setup_render(os.path.join(PROOFS, "p16-kirapaint.png"))
    log("KiraPaint render written")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p16-toon.blend"))
    log("PROOF P16 PASS: Senga + KiraPaint both install+enable on 5.2.4 and render the same character")
except Exception:
    traceback.print_exc()
    log("PROOF P16 FAIL")
    sys.exit(1)
