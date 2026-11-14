# PROOF P1 — Cat 4: VRM Add-on for Blender 4.10.5 (legacy zip) on Blender 5.2.4
# Installs the add-on, enables it, imports HairSample_Female (VRM 0.x) and
# Seed-san (VRM 1.0), counts bones/meshes, renders one small frame each.
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_p1_vrm.py
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")
SEEDSAN = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/Seed-san.vrm")

def log(msg):
    print("[P1]", msg, flush=True)

try:
    # clean scene
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

    # install + enable VRM add-on (find module name after install)
    bpy.ops.preferences.addon_install(filepath=VRM_ZIP)
    import addon_utils
    mods = [m.__name__ for m in addon_utils.modules() if 'vrm' in m.__name__.lower()]
    log(f"vrm modules found: {mods}")
    enabled = []
    for mod in mods:
        try:
            bpy.ops.preferences.addon_enable(module=mod)
            enabled.append(mod)
        except Exception as e:
            log(f"enable {mod} failed: {e}")
    log(f"enabled: {enabled}")
    assert enabled, "NO VRM MODULE ENABLED"

    # import female (VRM 0.x)
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    female_objs = list(bpy.context.scene.objects)
    arm = [o for o in female_objs if o.type == 'ARMATURE']
    meshes = [o for o in female_objs if o.type == 'MESH']
    log(f"Female import: {len(female_objs)} objects, armatures={len(arm)}, meshes={len(meshes)}")
    if arm:
        log(f"Female bones: {len(arm[0].data.bones)}")
    assert arm and meshes, "FEMALE IMPORT INCOMPLETE"

    # render female small
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    try:
        scene.eevee.taa_render_samples = 16
    except Exception:
        pass  # EEVEE sample property differs across versions; defaults are fine at 320px
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(PROOFS, "p1-vrm-female.png")
    # light + camera aimed at the character (VRM chars are ~1.5 units tall at origin)
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -3.2, 1.0), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    log("Female render written")

    # import Seed-san (VRM 1.0) into same scene, offset aside
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.vrm(filepath=SEEDSAN)
    new_objs = [o for o in bpy.context.scene.objects if o not in before]
    arm2 = [o for o in new_objs if o.type == 'ARMATURE']
    log(f"Seed-san import: {len(new_objs)} new objects, armatures={len(arm2)}")
    if arm2:
        log(f"Seed-san bones: {len(arm2[0].data.bones)}")
        arm2[0].location.x = 2.5
    assert arm2, "SEED-SAN IMPORT INCOMPLETE"

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p1-vrm.blend"))
    log("PROOF P1 PASS: VRM add-on installs+enables on 5.2.4; both VRM 0.x and 1.0 import with armatures")
except Exception:
    traceback.print_exc()
    log("PROOF P1 FAIL")
    sys.exit(1)
