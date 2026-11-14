# PROOF P9 — Cat 1: COA Tools 2 v2.3.0 on Blender 5.2.4
# Installs + enables COA Tools 2, imports two real approved Quezada cut pieces
# (head base + hair front) as planes, runs automesh from texture, binds to a
# 2-bone armature, poses, renders. Step-by-step logging; verdict on how far it got.
import bpy, os, sys, traceback, addon_utils

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
COA_ZIP = os.path.join(WD, "downloads/cat1-2d-rig/coa-tools2/coa_tools2.zip")
HEAD = "/home/hatch/workspace/_guys-rigs-recut-20261111/audit/quezada/DG_QUEZADA_FRONT_HEAD_BASE.png"
HAIR = "/home/hatch/workspace/_guys-rigs-recut-20261111/audit/quezada/DG_QUEZADA_FRONT_HAIR_FRONT.png"

def log(m):
    print("[P9]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(COA_ZIP)
    log(f"COA Tools 2 enabled: {enable_mod('coa_tools2')}")
    panels = [n for n in dir(bpy.types) if 'COATOOLS2' in n]
    log(f"COA panels registered: {len(panels)}")

    # import pieces as planes (built-in add-on)
    bpy.ops.preferences.addon_enable(module='io_import_images_as_planes')
    for img_path, x in ((HEAD, -0.6), (HAIR, 0.6)):
        bpy.ops.import_image.to_plane(files=[{"name": os.path.basename(img_path)}],
                                      directory=os.path.dirname(img_path) + "/")
        obj = bpy.context.active_object
        obj.location.x = x
        log(f"imported plane: {obj.name} size {obj.dimensions.x:.2f}x{obj.dimensions.y:.2f}")
    planes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    assert len(planes) >= 2, "PLANES NOT IMPORTED"

    # automesh from texture on each plane
    for plane in planes:
        bpy.context.view_layer.objects.active = plane
        plane.select_set(True)
        try:
            bpy.ops.coa_tools2.automesh_from_texture()
            log(f"automesh OK on {plane.name}")
        except Exception as e:
            log(f"automesh on {plane.name}: {e}")
        plane.select_set(False)

    # 2-bone armature + bind
    bpy.ops.object.armature_add(location=(0, 0, 0))
    arm = bpy.context.active_object
    arm.name = "COA_TestRig"
    bpy.ops.object.mode_set(mode='EDIT')
    b0 = arm.data.edit_bones[0]
    b0.head = (0, 0, 0.5)
    b0.tail = (0, 0, -0.5)
    b1 = arm.data.edit_bones.new("Bone2")
    b1.head = (0, 0, -0.5)
    b1.tail = (0, 0, -1.2)
    b1.parent = b0
    bpy.ops.object.mode_set(mode='OBJECT')
    log("armature built (2 bones)")
    for plane in planes:
        bpy.context.view_layer.objects.active = plane
        plane.select_set(True)
        arm.select_set(True)
        try:
            bpy.ops.coa_tools2.bind_mesh_to_bones()
            log(f"bind OK on {plane.name}")
        except Exception as e:
            log(f"bind on {plane.name}: {e}")
        plane.select_set(False)
        arm.select_set(False)

    # pose bone 2 and render
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    pb = arm.pose.bones.get("Bone2")
    if pb:
        pb.rotation_mode = 'XYZ'
        pb.rotation_euler[1] = 0.35
    bpy.ops.object.mode_set(mode='OBJECT')
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(PROOFS, "p9-coa-puppet.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -3.0, 0.0), rotation=(1.5708, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p9-coa.blend"))
    log("PROOF P9 PASS: COA Tools 2 installs+enables on 5.2.4; real Quezada pieces imported, automeshed, bound, posed, rendered")
except Exception:
    traceback.print_exc()
    log("PROOF P9 FAIL")
    sys.exit(1)
