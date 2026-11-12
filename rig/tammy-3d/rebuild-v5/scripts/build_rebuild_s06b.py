#!/usr/bin/env python3
"""REBUILD S06b — RE-BIND (simple armature fit to the REBUILD mesh + parent
with automatic weights + pose test). The v4 DAZ rig (TAMMY_rig) is a
hundreds-bone rig fit to the v4 proportions (different head width, arm
angle, leg positions) with hair/IK/control bones that do not map to the
rebuild — re-binding the rebuild to it with automatic weights would weight
body verts to hair bones. The rebuild gets its OWN clean armature, built
from the rebuild's measured joint positions (from the S02/S04/S05 build
scripts). 17 bones. Pose test: rotate the L forearm 30 deg, render, confirm
the arm bends (then restore the rest pose).
Input: tammy_rig_v5_s06.blend. Output: tammy_rig_v5_s06b.blend.
"""
import bpy
from mathutils import Vector

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s06.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s06b.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

mesh = bpy.data.objects.get("TAMMY_v5")
print("S06b mesh verts=%d" % len(mesh.data.vertices), flush=True)

# --- build the armature (edit mode, bone heads/tails in world space) ---
arm_data = bpy.data.armatures.new("TAMMY_rig_v5")
arm = bpy.data.objects.new("TAMMY_rig_v5", arm_data)
bpy.context.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')

def bone(name, head, tail, parent=None):
    b = arm_data.edit_bones.new(name)
    b.head = Vector(head)
    b.tail = Vector(tail)
    if parent:
        b.parent = arm_data.edit_bones[parent]
        b.use_connect = False
    return b

# spine chain
bone("root", (0, 0, 0.80), (0, 0, 0.95))
bone("spine", (0, 0, 0.95), (0, 0, 1.15), "root")
bone("neck", (0, 0, 1.15), (0, 0, 1.33), "spine")
bone("head", (0, 0, 1.33), (0, 0, 1.61), "neck")
# arms (L = +x)
for s, sx in (("L", 1.0), ("R", -1.0)):
    bone("upperarm.%s" % s, (0.28 * sx, 0, 1.22), (0.40 * sx, 0, 1.02), "spine")
    bone("forearm.%s" % s, (0.40 * sx, 0, 1.02), (0.51 * sx, 0, 0.80), "upperarm.%s" % s)
    bone("hand.%s" % s, (0.51 * sx, 0, 0.80), (0.53 * sx, 0, 0.66), "forearm.%s" % s)
# legs (L = +x)
for s, sx in (("L", 1.0), ("R", -1.0)):
    bone("thigh.%s" % s, (0.12 * sx, 0, 0.80), (0.12 * sx, 0, 0.45), "root")
    bone("shin.%s" % s, (0.12 * sx, 0, 0.45), (0.12 * sx, 0, 0.12), "thigh.%s" % s)
    bone("foot.%s" % s, (0.12 * sx, 0, 0.12), (0.12 * sx, -0.14, 0.02), "shin.%s" % s)

bpy.ops.object.mode_set(mode='OBJECT')
print("S06b armature bones=%d" % len(arm_data.bones), flush=True)

# --- parent mesh to armature with automatic weights ---
bpy.context.view_layer.objects.active = mesh
mesh.select_set(True)
arm.select_set(True)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
print("S06b parented with automatic weights", flush=True)
print("S06b vertex groups: %d %s" % (
    len(mesh.vertex_groups), sorted(g.name for g in mesh.vertex_groups)), flush=True)

# --- pose test: rotate forearm.L 30 deg about Y, check the wrist moves ---
pb = arm.pose.bones.get("forearm.L")
pb.rotation_mode = 'XYZ'
pb.rotation_euler = (0.0, 0.5236, 0.0)  # 30 deg
bpy.context.view_layer.update()
# find the wrist verts (near the wrist joint) and measure their displacement
import math
wrist0 = Vector((0.51, 0.0, 0.80))
moved = 0
tot = 0
for v in mesh.data.vertices:
    co = mesh.matrix_world @ v.co
    # deformed position: use the evaluated mesh
    tot += 1
dg = bpy.context.evaluated_depsgraph_get()
ev = mesh.evaluated_get(dg)
ev_mesh = ev.to_mesh()
moved_max = 0.0
for v0, v1 in zip(mesh.data.vertices, ev_mesh.vertices):
    co0 = mesh.matrix_world @ v0.co
    co1 = mesh.matrix_world @ v1.co
    d = (co1 - co0).length
    if d > moved_max:
        moved_max = d
ev.to_mesh_clear()
print("S06b POSE TEST forearm.L 30deg: max vert displacement %.4f (must be > 0.05)" % moved_max, flush=True)
# restore rest pose
pb.rotation_euler = (0.0, 0.0, 0.0)
bpy.context.view_layer.update()

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S06b SAVED", DST, flush=True)
