#!/usr/bin/env python3
"""QuadriFlow retopo TEST on a COPY of TAMMY_body (scratch only — NOT the staged blend).
Target: 25,000 quads, symmetry on. Audits the result and saves
tammy_retopo_test.blend. The retopo'd mesh has no UVs/weights/materials —
it is a CLAY cage for judging topology/smoothness, not a finished rig mesh.
Run: blender -b --factory-startup --python scripts/retopo_test.py
"""
import bpy, bmesh
from collections import Counter

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend"
OUT = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_retopo_test.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
body = bpy.data.objects.get("TAMMY_body")
print("SOURCE verts=%d polys=%d" % (len(body.data.vertices), len(body.data.polygons)), flush=True)

# Work on a duplicate so the source mesh stays intact in this file.
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.duplicate()
retopo = bpy.context.view_layer.objects.active
retopo.name = "TAMMY_body_retopo"
print("DUPLICATE:", retopo.name, flush=True)

# Strip modifiers that would fight the remesh (armature/subsurf/DT/solidify).
for m in list(retopo.modifiers):
    retopo.modifiers.remove(m)
print("MODIFIERS STRIPPED", flush=True)

# QuadriFlow remesh.
print("QUADRIFLOW START target=25000 symmetry=True", flush=True)
try:
    bpy.ops.object.quadriflow_remesh(
        target_faces=25000, use_mesh_symmetry=True,
        use_preserve_sharp=False, use_preserve_boundary=True,
        smooth_normals=True, mode='FACES')
    print("QUADRIFLOW DONE", flush=True)
except Exception as e:
    print("QUADRIFLOW FAILED:", e, flush=True)
    raise

me = retopo.data
bm = bmesh.new()
bm.from_mesh(me)
kinds = Counter(len(p.vertices) for p in me.polygons)
print("RETOPO verts=%d polys=%d sides=%s" % (len(me.vertices), len(me.polygons), dict(sorted(kinds.items()))))
nm = sum(1 for e in bm.edges if not e.is_manifold)
print("RETOPO NON-MANIFOLD EDGES:", nm)
val = Counter(len(v.link_edges) for v in bm.verts)
print("RETOPO VALENCE:", dict(sorted(val.items())))
bm.free()

# Clay material (default grey) — remove any transferred material slots.
retopo.data.materials.clear()
print("MATERIALS CLEARED (clay)", flush=True)

# Keep only the retopo object + lights for the clay render; delete the rest.
for o in list(bpy.data.objects):
    if o is not retopo and o.name not in ("v4_key", "v4_fill", "v4_rim"):
        bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SAVED", OUT, flush=True)
print("RETOPO TEST DONE", flush=True)
