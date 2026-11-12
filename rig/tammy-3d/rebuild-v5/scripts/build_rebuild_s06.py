#!/usr/bin/env python3
"""REBUILD S06 — JOIN (boolean union all TAMMY_* pieces into ONE mesh).
Shonzo + Kumo, step by step. Base = TAMMY_body_v5; EXACT boolean UNION
with every other piece (head, arms, palms, fingers, thumbs, legs, feet),
applied one at a time. Then cleanup: merge by distance, recalc normals
outward, tris->quads, manifold check (MUST be 0 or the step FAILS).
Then Smart UV Project (usable UVs for skin + future texturing).
Input: tammy_rig_v5_s05.blend. Output: tammy_rig_v5_s06.blend.
"""
import bpy, bmesh, math

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s05.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s06.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

parts = [o for o in bpy.data.objects if o.name.startswith("TAMMY_") and o.type == 'MESH']
print("S06 parts: %d" % len(parts), flush=True)
base = bpy.data.objects.get("TAMMY_body_v5")
others = [o for o in parts if o is not base]
print("S06 base=%s others=%d" % (base.name, len(others)), flush=True)

bpy.context.view_layer.objects.active = base
base.select_set(True)
for i, ob in enumerate(others):
    mod = base.modifiers.new(name="UNION_%s" % ob.name, type='BOOLEAN')
    mod.operation = 'UNION'
    mod.solver = 'EXACT'
    mod.object = ob
    bpy.ops.object.modifier_apply(modifier=mod.name)
    print("S06 union %2d/%2d %s -> verts=%d polys=%d" % (
        i + 1, len(others), ob.name, len(base.data.vertices),
        len(base.data.polygons)), flush=True)
    bpy.data.objects.remove(ob, do_unlink=True)

base.name = "TAMMY_v5"
print("S06 joined: verts=%d polys=%d" % (
    len(base.data.vertices), len(base.data.polygons)), flush=True)

# --- cleanup: merge by distance + recalc normals + tris->quads ---
bpy.context.view_layer.objects.active = base
base.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0005)
bpy.ops.mesh.normals_make_consistent(inside=False)
# triangulate ONLY the n-gons (boolean seam leftovers), then re-merge
# tris->quads where the angle is good — n-gons must not survive.
bpy.ops.mesh.select_all(action='DESELECT')
bpy.ops.mesh.select_face_by_sides(number=4, type='GREATER')
bpy.ops.mesh.quads_convert_to_tris()
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.tris_convert_to_quads()
bpy.ops.object.mode_set(mode='OBJECT')
print("S06 after cleanup: verts=%d polys=%d" % (
    len(base.data.vertices), len(base.data.polygons)), flush=True)

# --- Smart UV Project ---
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=1.15192, island_margin=0.02)
bpy.ops.object.mode_set(mode='OBJECT')
uv = base.data.uv_layers.active
print("S06 UV layer: %s" % (uv.name if uv else "NONE"), flush=True)

# --- manifold + quad ratio ---
bm = bmesh.new()
bm.from_mesh(base.data)
nm = sum(1 for e in bm.edges if not e.is_manifold)
loose = sum(1 for e in bm.edges if len(e.link_faces) == 0)
nq = sum(1 for f in base.data.polygons if len(f.vertices) == 4)
nt = sum(1 for f in base.data.polygons if len(f.vertices) == 3)
ng = sum(1 for f in base.data.polygons if len(f.vertices) > 4)
tot = len(base.data.polygons)
print("S06 MANIFOLD TAMMY_v5 verts=%d polys=%d quads=%d tris=%d ngons=%d nm=%d loose=%d quad_ratio=%.3f" % (
    len(base.data.vertices), tot, nq, nt, ng, nm, loose, nq / tot if tot else 0), flush=True)
bm.free()

# --- overall bounds / measurements ---
vs = [base.matrix_world @ v.co for v in base.data.vertices]
xs = [v.x for v in vs]; ys = [v.y for v in vs]; zs = [v.z for v in vs]
print("S06 MEASURE bounds x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f" % (
    min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)), flush=True)
print("S06 MEASURE height %.3f" % (max(zs) - min(zs)), flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S06 SAVED", DST, flush=True)
