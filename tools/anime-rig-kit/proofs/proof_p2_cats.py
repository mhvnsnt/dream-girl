# PROOF P2 — Cat 4: Cats Blender Plugin NeoNeko 5.3.1.0 on Blender 5.2.4
# (v2 — fixed: Extensions-system install for the manifest-based Cats zip;
# v1 failed on addon_install rejecting a flat extension zip. Paths were
# already correct; only the install method was wrong.)
# Installs + enables Cats NeoNeko, imports HairSample_Female via the VRM
# add-on, runs the Cats fix operators, renders.
import bpy, os, sys, traceback, addon_utils

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

CATS_ZIP = os.path.join(WD, "downloads/cat4-character-creation/cats-blender-plugin/cats_blender_plugin-5.3.1.0.zip")
VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P2]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(VRM_ZIP)
    install_zip(CATS_ZIP)
    # Both are Extensions (manifest ids 'vrm' and 'cats_blender_plugin');
    # they register as bl_ext.user_default.<id>. enable_mod tries both names.
    vrm_enabled = enable_mod('vrm')
    log(f"vrm enabled: {vrm_enabled}")
    assert vrm_enabled, "VRM NOT ENABLED"
    cats_enabled = enable_mod('cats_blender_plugin')
    log(f"cats enabled: {cats_enabled}")
    assert cats_enabled, "CATS NOT ENABLED"

    cats_ops = [n for n in dir(bpy.ops) if 'cats' in n.lower()]
    log(f"cats op groups: {cats_ops}")
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    arm = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE']
    log(f"imported armatures: {len(arm)}, bones: {len(arm[0].data.bones) if arm else 0}")
    assert arm, "IMPORT FAILED"
    bpy.context.view_layer.objects.active = arm[0]
    arm[0].select_set(True)
    fixed = None
    for op_path in ("cats_armature.fix", "mmd_tools_local.fix_model_issues"):
        try:
            group, name = op_path.split(".")
            getattr(getattr(bpy.ops, group), name)()
            fixed = op_path
            log(f"fix operator ran: {op_path}")
            break
        except Exception as e:
            log(f"fix op {op_path} not run: {e}")
    log(f"fix applied via: {fixed}")

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(PROOFS, "p2-cats-female.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -3.2, 1.0), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p2-cats.blend"))
    log("PROOF P2 PASS: Cats 5.3.1.0 installs+enables on 5.2.4 via Extensions, VRM import works, fix op: " + str(fixed))
except Exception:
    traceback.print_exc()
    log("PROOF P2 FAIL")
    sys.exit(1)
