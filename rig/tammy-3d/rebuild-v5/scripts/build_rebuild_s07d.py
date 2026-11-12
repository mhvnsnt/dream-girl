#!/usr/bin/env python3
"""REBUILD S07d — face refinements on the S07c base.
Input: tammy_rig_v5_s07c.blend. Output: tammy_rig_v5_s07d.blend.
1. LASHES: base strip + 3 spikes per eye (outer half) — the heavy spiky
   upper lashes of every portrait.
2. MOUTH: two-piece — darker upper lip + fuller lower lip, mouth line between.
3. BROWS: arched, 2 segments per brow (inner rises to the arch, outer falls
   to the tail), thinner than S07c.
No head-mesh changes. All placements on the measured face surface.
"""
import bpy, math
from mathutils import Vector

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07c.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07d.blend"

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
    return m

# delete the S07c lash / brow / mouth pieces (rebuilt below)
old_names = [o.name for o in bpy.data.objects
             if o.name.startswith(("TAMMY_lash_", "TAMMY_brow_", "TAMMY_mouth"))]
print("DELETE: %s" % old_names, flush=True)
for name in old_names:
    ob = bpy.data.objects.get(name)
    if ob:
        bpy.data.objects.remove(ob, do_unlink=True)

dark = bpy.data.materials["TAMMY_lash_brow"]
lips = bpy.data.materials["TAMMY_lips"]
lips_dark = emission_mat("TAMMY_lips_dark", (0.38, 0.15, 0.12))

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

import bmesh
new_obs = []
for side, sx in (("L", 1.0), ("R", -1.0)):
    cx = sx * 0.070
    # --- lash: base strip along the eye top + 3 spikes on the outer half ---
    new_obs.append(box("TAMMY_lash_%s" % side, (cx, -0.150, 1.524),
                       (0.042, 0.003, 0.003), dark, rot_y_deg=-sx * 8.0))
    for i, (dx, dz, tilt) in enumerate(((0.012, 1.528, 6.0),
                                        (0.022, 1.530, 12.0),
                                        (0.032, 1.529, 18.0))):
        new_obs.append(box("TAMMY_lash_spike_%s%d" % (side, i + 1),
                           (cx + sx * dx, -0.150, dz),
                           (0.0025, 0.0025, 0.007), dark,
                           rot_y_deg=-sx * tilt))
    # --- brow: 2 segments, arch peak above the eye centre ---
    new_obs.append(box("TAMMY_brow_in_%s" % side, (cx - sx * 0.019, -0.145, 1.5555),
                       (0.020, 0.003, 0.0025), dark, rot_y_deg=-sx * 8.0))
    new_obs.append(box("TAMMY_brow_out_%s" % side, (cx + sx * 0.019, -0.145, 1.556),
                       (0.020, 0.003, 0.0025), dark, rot_y_deg=sx * 8.0))
# --- mouth: darker upper lip + fuller lower lip ---
new_obs.append(ellipsoid("TAMMY_lip_upper", (0.0, -0.146, 1.390),
                         (0.048, 0.005, 0.005), lips_dark))
new_obs.append(ellipsoid("TAMMY_lip_lower", (0.0, -0.147, 1.380),
                         (0.042, 0.006, 0.007), lips))

for ob in new_obs:
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    print("FACE %-22s verts=%4d nonmanifold=%d" % (ob.name, len(ob.data.vertices), nm), flush=True)
    bm.free()

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S07d SAVED", DST, flush=True)
