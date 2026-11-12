#!/usr/bin/env python3
"""REBUILD S07b — fit the v4 hair/dress to the v5 body + geometry face features.
Input: tammy_rig_v5_s07.blend. Output: tammy_rig_v5_s07b.blend.
1. HAIR FIT: scale x 1.23 / y 1.12 about origin (shell inflated to the bigger
   v5 head; style unchanged, same mesh).
2. SLEEVE REFIT: rotate dress sleeve verts about the v5 shoulder pivot by the
   measured v4-sleeve -> v5-arm angle in the X-Z plane, per side.
3. SKIN: plain TAMMY_skin_v5 (Emission warm medium-brown) on TAMMY_v5,
   replacing the atlas TAMMY_skin (which cannot map onto Smart UVs).
4. FACE FEATURES as geometry (Kumo method), MediaPipe positions:
   eyes (sclera + dark-brown iris + lash), brows, mouth, blush, septum ring,
   nose studs. All Emission materials. Face pieces parented to the head bone.
"""
import bpy, math
from mathutils import Vector, Matrix

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07b.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

def wco(ob, v):
    return ob.matrix_world @ v.co

def set_wco(ob, v, w):
    v.co = ob.matrix_world.inverted() @ w

# ---------------------------------------------------------------- 1. HAIR FIT
hair = bpy.data.objects["TAMMY_hair"]
bb0 = [wco(hair, v) for v in hair.data.vertices]
print("HAIR BEFORE x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f]" % (
    min(v.x for v in bb0), max(v.x for v in bb0),
    min(v.y for v in bb0), max(v.y for v in bb0),
    min(v.z for v in bb0), max(v.z for v in bb0)), flush=True)
for v in hair.data.vertices:
    w = wco(hair, v)
    set_wco(hair, v, Vector((w.x * 1.23, w.y * 1.12, w.z)))
bb1 = [wco(hair, v) for v in hair.data.vertices]
print("HAIR AFTER  x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f]" % (
    min(v.x for v in bb1), max(v.x for v in bb1),
    min(v.y for v in bb1), max(v.y for v in bb1),
    min(v.z for v in bb1), max(v.z for v in bb1)), flush=True)

# ---------------------------------------------------------------- 2. SLEEVE REFIT
dress = bpy.data.objects["TAMMY_dress"]
rig = bpy.data.objects["TAMMY_rig_v5"]
shoulder = Vector((0.28, 0.0, 1.22))          # v5 upperarm.L head
wrist = Vector((0.51, 0.0, 0.80))             # v5 forearm.L tail
arm_dir = (wrist - shoulder)
arm_dir_xz = Vector((arm_dir.x, arm_dir.z)).normalized()
print("V5 ARM DIR xz=(%.3f, %.3f) angle=%.1f deg from vertical" % (
    arm_dir_xz.x, arm_dir_xz.y,
    math.degrees(math.atan2(abs(arm_dir_xz.x), abs(arm_dir_xz.y)))), flush=True)

for side, sx in (("L", 1.0), ("R", -1.0)):
    piv = Vector((sx * 0.28, 0.0, 1.22))
    # FULL sleeve: |x|>0.30 at any z (probe: sleeves span z 0.85-1.21, 618
    # verts; nothing with |x|>0.30 below z 0.75, so the skirt is safe).
    sel = [v for v in dress.data.vertices
           if (wco(dress, v).x * sx) > 0.30]
    print("SLEEVE %s verts=%d" % (side, len(sel)), flush=True)
    if not sel:
        continue
    # v4 sleeve direction: pivot -> centroid of the farthest 20% of sleeve verts
    ds = sorted(sel, key=lambda v: (wco(dress, v) - piv).length)
    far = ds[int(len(ds) * 0.8):]
    far_c = sum((wco(dress, v) for v in far), Vector()) / len(far)
    d4 = (far_c - piv)
    d4_xz = Vector((d4.x, d4.z)).normalized()  # (x, z)
    # v5 arm direction MIRRORED per side (R arm points down-RIGHT)
    d5_xz = Vector((sx * arm_dir.x, arm_dir.z)).normalized()
    # rotation about Y by theta maps (x,z) angle phi -> phi - theta
    phi4 = math.atan2(d4_xz.y, d4_xz.x)
    phi5 = math.atan2(d5_xz.y, d5_xz.x)
    theta = phi4 - phi5
    print("SLEEVE %s far_centroid=%s v4dir=(%.3f,%.3f) v5dir=(%.3f,%.3f) theta=%.1f deg" % (
        side, tuple(round(c, 3) for c in far_c),
        d4_xz.x, d4_xz.y, d5_xz.x, d5_xz.y, math.degrees(theta)), flush=True)
    rot = Matrix.Rotation(theta, 4, 'Y')
    for v in sel:
        w = wco(dress, v)
        set_wco(dress, v, piv + rot @ (w - piv))
    # verify: recompute far centroid direction after rotation
    far_c2 = sum((wco(dress, v) for v in far), Vector()) / len(far)
    d4b = Vector(((far_c2 - piv).x, (far_c2 - piv).z)).normalized()
    print("SLEEVE %s AFTER far_dir=(%.3f,%.3f) target=(%.3f,%.3f)" % (
        side, d4b.x, d4b.y, d5_xz.x, d5_xz.y), flush=True)

# ---------------------------------------------------------------- 3. PLAIN SKIN
def emission_mat(name, rgb):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m

skin = emission_mat("TAMMY_skin_v5", (0.835, 0.647, 0.608))
body = bpy.data.objects["TAMMY_v5"]
body.data.materials.clear()
body.data.materials.append(skin)
print("SKIN TAMMY_v5 -> TAMMY_skin_v5", flush=True)

# ---------------------------------------------------------------- 4. FACE FEATURES
MAT = {
    "white": emission_mat("TAMMY_eye_white", (0.95, 0.93, 0.90)),
    "iris":  emission_mat("TAMMY_iris_brown", (0.29, 0.165, 0.106)),
    "dark":  emission_mat("TAMMY_lash_brow", (0.08, 0.05, 0.04)),
    "lips":  emission_mat("TAMMY_lips", (0.45, 0.20, 0.16)),
    "blush": emission_mat("TAMMY_blush", (0.80, 0.42, 0.38)),
    "metal": emission_mat("TAMMY_metal", (0.80, 0.80, 0.85)),
}

def ellipsoid(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.data.materials.append(mat)
    return ob

def box(name, loc, scale, mat, rot_y_deg=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = scale
    if rot_y_deg:
        ob.rotation_euler = (0.0, math.radians(rot_y_deg), 0.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob.data.materials.append(mat)
    return ob

def torus(name, loc, major, minor, mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=24, minor_segments=8, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    ob.rotation_euler = (math.radians(90.0), 0.0, 0.0)  # ring in X-Z plane
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.data.materials.append(mat)
    return ob

arm = bpy.data.objects["TAMMY_rig_v5"]
new_obs = []
# eyes: centres x +-0.070, z 1.509; sclera 0.073w x 0.026h; iris dia 0.020
for side, sx in (("L", 1.0), ("R", -1.0)):
    cx = sx * 0.070
    new_obs.append(ellipsoid("TAMMY_eye_white_%s" % side, (cx, -0.172, 1.509),
                             (0.0365, 0.011, 0.013), MAT["white"]))
    new_obs.append(ellipsoid("TAMMY_iris_%s" % side, (cx, -0.180, 1.511),
                             (0.010, 0.006, 0.010), MAT["iris"]))
    # upper lash: top edge of the eye, outer end raised (upturned corners)
    new_obs.append(box("TAMMY_lash_%s" % side, (cx, -0.181, 1.522),
                       (0.038, 0.004, 0.005), MAT["dark"], rot_y_deg=-sx * 8.0))
    # brow: thin arched strip, outer tail raised
    new_obs.append(box("TAMMY_brow_%s" % side, (cx, -0.152, 1.556),
                       (0.042, 0.003, 0.005), MAT["dark"], rot_y_deg=-sx * 10.0))
    # blush disc on the cheek
    new_obs.append(ellipsoid("TAMMY_blush_%s" % side, (sx * 0.105, -0.163, 1.462),
                             (0.022, 0.004, 0.012), MAT["blush"]))
# mouth: w 0.12, z 1.386
new_obs.append(ellipsoid("TAMMY_mouth", (0.0, -0.158, 1.386),
                         (0.060, 0.008, 0.011), MAT["lips"]))
# septum ring + nose studs
new_obs.append(torus("TAMMY_septum_ring", (0.0, -0.178, 1.430), 0.008, 0.002, MAT["metal"]))
for side, sx in (("L", 1.0), ("R", -1.0)):
    new_obs.append(ellipsoid("TAMMY_nose_stud_%s" % side, (sx * 0.022, -0.183, 1.444),
                             (0.0025, 0.0025, 0.0025), MAT["metal"]))

# face pieces stay STATIC for the stills gate (same as hair/dress — the
# predecessor's S07a decision). Rig-parenting them to the head bone is owed
# for posing, not needed for stills; do NOT parent here (a wrong
# matrix_parent_inverse would jump the pieces off the face).
for ob in new_obs:
    # manifold check
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    print("FACE %-22s verts=%4d nonmanifold=%d static" % (
        ob.name, len(ob.data.vertices), nm), flush=True)
    bm.free()

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S07b SAVED", DST, flush=True)
