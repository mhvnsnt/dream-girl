#!/usr/bin/env python3
"""REBUILD S07c — fix the four S07b gate fails.
Input: tammy_rig_v5_s07b.blend. Output: tammy_rig_v5_s07c.blend.
1. sRGB->LINEAR colours on the skin + all face materials (S07b set sRGB
   numbers as linear values, so everything rendered pale).
2. Rebuild face features ON the measured local surface (proud ~0.005):
   bigger eyes (0.080x0.030) + iris dia 0.024 centred, thinner brows,
   smaller mouth, nostril dots, smaller tucked septum ring.
3. Hair crown taper: x *= 1.0 -> 0.85 for z 1.55 -> 1.623.
4. Dress shrinkwrap DG_fit_outside_body retargeted to TAMMY_v5 (the v4
   sleeve is a narrow stored tube; the shrinkwrap is what wraps it onto
   the arm — its target was missing in s07).
"""
import bpy, math
from mathutils import Vector, Matrix

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07b.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07c.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

def srgb2lin(s):
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

def lin(rgb):
    return tuple(srgb2lin(c) for c in rgb)

def emission_mat(name, srgb):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    lc = lin(srgb)
    em.inputs["Color"].default_value = (lc[0], lc[1], lc[2], 1.0)
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    print("MAT %-18s sRGB %s -> linear (%.3f, %.3f, %.3f)" % (
        name, srgb, lc[0], lc[1], lc[2]), flush=True)
    return m

# ---------------------------------------------------------------- 1. SKIN
skin = bpy.data.materials.get("TAMMY_skin_v5")
if skin and skin.use_nodes:
    em = next((n for n in skin.node_tree.nodes if n.type == 'EMISSION'), None)
    if em:
        lc = lin((213 / 255, 165 / 255, 155 / 255))
        em.inputs["Color"].default_value = (lc[0], lc[1], lc[2], 1.0)
        print("SKIN TAMMY_skin_v5 -> linear (%.3f, %.3f, %.3f)" % lc, flush=True)

# ---------------------------------------------------------------- 2. FACE FEATURES (rebuild)
# delete the old S07b face objects + their materials
old_names = [o.name for o in bpy.data.objects
             if o.name.startswith(("TAMMY_eye_", "TAMMY_iris_", "TAMMY_lash_",
                                   "TAMMY_brow_", "TAMMY_blush_", "TAMMY_mouth",
                                   "TAMMY_septum", "TAMMY_nose_stud_", "TAMMY_nostril_"))]
print("DELETE face objects: %s" % old_names, flush=True)
for name in old_names:
    ob = bpy.data.objects.get(name)
    if ob:
        bpy.data.objects.remove(ob, do_unlink=True)
for mname in ["TAMMY_eye_white", "TAMMY_iris_brown", "TAMMY_lash_brow",
              "TAMMY_lips", "TAMMY_blush", "TAMMY_metal"]:
    m = bpy.data.materials.get(mname)
    if m and m.users == 0:
        bpy.data.materials.remove(m)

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

import bmesh
new_obs = []
# measured surfaces: eye centre (x +-0.070, z 1.509) y -0.151; brow (z 1.556) y -0.145;
# mouth centre (z 1.386) y -0.148; blush (x +-0.105, z 1.462) y -0.142.
for side, sx in (("L", 1.0), ("R", -1.0)):
    cx = sx * 0.070
    new_obs.append(ellipsoid("TAMMY_eye_white_%s" % side, (cx, -0.148, 1.509),
                             (0.040, 0.010, 0.015), MAT["white"]))
    new_obs.append(ellipsoid("TAMMY_iris_%s" % side, (cx, -0.156, 1.510),
                             (0.012, 0.006, 0.012), MAT["iris"]))
    new_obs.append(box("TAMMY_lash_%s" % side, (cx, -0.150, 1.524),
                       (0.040, 0.003, 0.003), MAT["dark"], rot_y_deg=-sx * 8.0))
    new_obs.append(box("TAMMY_brow_%s" % side, (cx, -0.145, 1.556),
                       (0.038, 0.003, 0.0025), MAT["dark"], rot_y_deg=-sx * 6.0))
    new_obs.append(ellipsoid("TAMMY_blush_%s" % side, (sx * 0.105, -0.140, 1.462),
                             (0.022, 0.004, 0.012), MAT["blush"]))
    new_obs.append(ellipsoid("TAMMY_nostril_%s" % side, (sx * 0.018, -0.180, 1.433),
                             (0.004, 0.003, 0.003), MAT["dark"]))
    new_obs.append(ellipsoid("TAMMY_nose_stud_%s" % side, (sx * 0.022, -0.183, 1.444),
                             (0.0025, 0.0025, 0.0025), MAT["metal"]))
new_obs.append(ellipsoid("TAMMY_mouth", (0.0, -0.146, 1.386),
                         (0.050, 0.006, 0.008), MAT["lips"]))
new_obs.append(torus("TAMMY_septum_ring", (0.0, -0.174, 1.436), 0.006, 0.0015, MAT["metal"]))

for ob in new_obs:
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    print("FACE %-22s verts=%4d nonmanifold=%d" % (ob.name, len(ob.data.vertices), nm), flush=True)
    bm.free()

# ---------------------------------------------------------------- 3. HAIR CROWN TAPER
hair = bpy.data.objects["TAMMY_hair"]
n_taper = 0
for v in hair.data.vertices:
    w = hair.matrix_world @ v.co
    if w.z > 1.55:
        f = 1.0 - 0.15 * (w.z - 1.55) / 0.073
        v.co = hair.matrix_world.inverted() @ Vector((w.x * f, w.y, w.z))
        n_taper += 1
bb = [hair.matrix_world @ v.co for v in hair.data.vertices]
print("HAIR TAPER verts=%d bbox x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f]" % (
    n_taper, min(p.x for p in bb), max(p.x for p in bb),
    min(p.y for p in bb), max(p.y for p in bb),
    min(p.z for p in bb), max(p.z for p in bb)), flush=True)

# ---------------------------------------------------------------- 4. DRESS SHRINKWRAP RETARGET
dress = bpy.data.objects["TAMMY_dress"]
body = bpy.data.objects["TAMMY_v5"]
for m in dress.modifiers:
    if m.type == 'SHRINKWRAP':
        print("SHRINKWRAP %s mode=%s target=%s offset=%.4f" % (
            m.name, m.wrap_method,
            m.target.name if m.target else None, m.offset), flush=True)
        m.target = body
        print("SHRINKWRAP %s -> target TAMMY_v5" % m.name, flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S07c SAVED", DST, flush=True)
