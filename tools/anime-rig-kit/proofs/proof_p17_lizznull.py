# PROOF P17 — Spine sub-task: lizznull mesh-deform workflow on OUR material
# Character split into mesh parts; mesh vertices/triangles added per part;
# bone posing deforms the mesh. Here: Quezada's Hair_front piece imported as
# a plane, subdivided into a mesh, bound to a 2-bone armature, posed — the
# hair mesh must BEND (smooth falloff), not swing rigid. Render rest vs posed.
# Own-eyes gate: renders p17-lizznull-rest.png / p17-lizznull-posed.png.
import bpy, os, sys, traceback
from mathutils import Vector

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
HAIR = "/home/hatch/workspace/_guys-rigs-recut-20261111/audit/quezada/DG_QUEZADA_FRONT_HAIR_FRONT.png"
HEAD = "/home/hatch/workspace/_guys-rigs-recut-20261111/audit/quezada/DG_QUEZADA_FRONT_HEAD_BASE.png"

def log(m):
    print("[P17]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    # 5.2: Import Images as Planes is the BUILT-IN image.import_as_mesh_planes
    # (the old io_import_images_as_planes add-on module does not exist in 5.2)
    # head part as a static reference plane
    bpy.ops.image.import_as_mesh_planes(files=[{"name": os.path.basename(HEAD)}],
                                        directory=os.path.dirname(HEAD) + "/")
    head = bpy.context.active_object
    head.location = (0, 0, 0)
    # built-in import makes the plane in the XY plane (facing +Z) — edge-on to
    # a camera on -Y. Rotate 90 deg about X so it lies in the XZ plane facing
    # +Y (the camera), same orientation as COA's import_sprite.
    head.rotation_euler[0] = 1.5708
    log(f"head plane: {head.name} {head.dimensions.x:.2f}x{head.dimensions.y:.2f}")
    # hair part: the mesh-deform part
    bpy.ops.image.import_as_mesh_planes(files=[{"name": os.path.basename(HAIR)}],
                                        directory=os.path.dirname(HAIR) + "/")
    hair = bpy.context.active_object
    hair.location = (0.35, 0, 0)
    hair.rotation_euler[0] = 1.5708
    log(f"hair plane: {hair.name} verts={len(hair.data.vertices)}")

    # subdivide the hair plane into a real mesh (vertices/triangles per part)
    bpy.context.view_layer.objects.active = hair
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    for _ in range(3):
        bpy.ops.mesh.subdivide(number_cuts=2)
    bpy.ops.object.mode_set(mode='OBJECT')
    nverts = len(hair.data.vertices)
    log(f"hair mesh subdivided: {nverts} verts, {len(hair.data.polygons)} faces")

    # 2-bone armature through the hair (root top, tip bottom)
    bpy.ops.object.armature_add(location=(0.35, 0, 0.45))
    arm = bpy.context.active_object
    arm.name = "HairRig"
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    b0 = eb[0]
    b0.head, b0.tail = (0.35, 0, 0.45), (0.35, 0, 0.0)
    b1 = eb.new("HairTip"); b1.head, b1.tail = (0.35, 0, 0.0), (0.35, 0, -0.45)
    b1.parent = b0; b1.use_connect = True
    bpy.ops.object.mode_set(mode='OBJECT')
    # bind hair mesh to armature with automatic weights (smooth falloff)
    bpy.ops.object.select_all(action='DESELECT')
    hair.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    log("hair mesh bound with auto weights")

    # measure a mid-hair vertex before posing (world space, evaluated mesh)
    def eval_vert(obj, idx=0):
        dg = bpy.context.evaluated_depsgraph_get()
        ev = obj.evaluated_get(dg)
        v = ev.data.vertices[idx].co
        return obj.matrix_world @ v
    mid_idx = nverts // 2
    scene = bpy.context.scene
    scene.frame_set(1)
    rest_pos = eval_vert(hair, mid_idx)
    log(f"mid vertex at rest: {tuple(round(c, 3) for c in rest_pos)}")

    # pose: tip bone rotates 25 deg -> hair must BEND, not swing rigid.
    # Bone-local Y is the length axis, so rotation_euler[1] would only ROLL
    # the hair in place; the bend is local Z (swings the tip sideways in the
    # camera's view).
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    tip = arm.pose.bones["HairTip"]
    tip.rotation_mode = 'XYZ'
    tip.rotation_euler[2] = 0.44
    bpy.context.view_layer.objects.active = hair
    bpy.ops.object.mode_set(mode='OBJECT')
    posed_pos = eval_vert(hair, mid_idx)
    moved = (posed_pos - rest_pos).length
    log(f"mid vertex posed: {tuple(round(c, 3) for c in posed_pos)} moved={moved:.3f}")
    assert moved > 0.02, "HAIR MESH DID NOT DEFORM"

    # renders: rest vs posed (toggle pose by keyframing the tip bone)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    tip.rotation_euler[2] = 0.0
    tip.keyframe_insert(data_path="rotation_euler", frame=1)
    tip.rotation_euler[2] = 0.44
    tip.keyframe_insert(data_path="rotation_euler", frame=12)
    bpy.ops.object.mode_set(mode='OBJECT')
    scene.frame_start, scene.frame_end = 1, 12
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -3.0, 0.0), rotation=(1.5708, 0, 0))
    scene.camera = bpy.context.active_object
    scene.frame_set(1)
    scene.render.filepath = os.path.join(PROOFS, "p17-lizznull-rest.png")
    bpy.ops.render.render(write_still=True)
    scene.frame_set(12)
    scene.render.filepath = os.path.join(PROOFS, "p17-lizznull-posed.png")
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p17-lizznull.blend"))
    log("PROOF P17 PASS: lizznull mesh-deform on our material — Hair_front subdivided into a mesh, bone-posed, bends with falloff, rest+posed rendered")
except Exception:
    traceback.print_exc()
    log("PROOF P17 FAIL")
    sys.exit(1)
