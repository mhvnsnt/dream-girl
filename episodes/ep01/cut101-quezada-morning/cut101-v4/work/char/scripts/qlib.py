# shared helpers for CUT101 v4 build
import bpy, math
from mathutils import Vector, Quaternion, Matrix

def upd():
    bpy.context.view_layer.update()

def arm_dir(rig, v):
    """world dir -> armature space dir"""
    return (rig.matrix_world.to_3x3().inverted() @ Vector(v)).normalized()

def aim(rig, name, dir_world, twist=0.0):
    pb = rig.pose.bones[name]
    pb.rotation_mode = 'QUATERNION'
    pb.rotation_quaternion = Quaternion()
    upd()
    cur = pb.matrix.copy()
    cy = (cur.to_3x3() @ Vector((0, 1, 0))).normalized()
    d = arm_dir(rig, dir_world)
    q = cy.rotation_difference(d)
    rot = q.to_matrix() @ cur.to_3x3()
    if twist:
        rot = Quaternion(d, twist).to_matrix() @ rot
    m = rot.to_4x4()
    m.translation = cur.translation
    pb.matrix = m
    upd()

def curl(rig, name, ang, axis='X'):
    pb = rig.pose.bones[name]
    pb.rotation_mode = 'QUATERNION'
    ax = {'X': (1, 0, 0), 'Y': (0, 1, 0), 'Z': (0, 0, 1)}[axis]
    pb.rotation_quaternion = Quaternion(ax, ang)

def key_all(rig, frame, names=None):
    for pb in rig.pose.bones:
        if names and pb.name not in names:
            continue
        pb.rotation_mode = 'QUATERNION'
        pb.keyframe_insert('rotation_quaternion', frame=frame)
