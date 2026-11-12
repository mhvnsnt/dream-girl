#!/usr/bin/env python3
"""Clean the TAMMY_body cage on a COPY: merge-by-distance + recalc normals,
then re-audit non-manifold edges and map the remaining boundary loops.
Data-only. Saves tammy_clean_test.blend (scratch, NOT the staged blend).
Run: blender -b --factory-startup --python scripts/clean_test.py
"""
import bpy, bmesh
from collections import Counter

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend"
OUT = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_clean_test.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
body = bpy.data.objects.get("TAMMY_body")
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.duplicate()
clean = bpy.context.view_layer.objects.active
clean.name = "TAMMY_body_clean"
print("DUP:", clean.name, "verts:", len(clean.data.vertices), flush=True)

bpy.ops.object.mode_set(mode='EDIT')
# Merge by distance, 1mm threshold (model is ~1.61 units tall; 0.001 = ~1.6mm)
before = len(clean.data.vertices)
bpy.ops.mesh.select_all(action='SELECT')
res = bpy.ops.mesh.remove_doubles(threshold=0.001)
after = len(clean.data.vertices)
print("MERGE 0.001: verts %d -> %d (removed %d)" % (before, after, before - after), flush=True)
# Recalculate normals outside
bpy.ops.mesh.normals_make_consistent(inside=False)
print("NORMALS RECALC OUTSIDE", flush=True)
bpy.ops.object.mode_set(mode='OBJECT')

# Re-audit
me = clean.data
bm = bmesh.new()
bm.from_mesh(me)
nm = [e for e in bm.edges if not e.is_manifold]
print("NON-MANIFOLD AFTER CLEAN:", len(nm))
# Boundary loops: group boundary edges (1 face) into loops by connectivity
bnd = [e for e in nm if len(e.link_faces) == 1]
print("BOUNDARY (1-face) EDGES:", len(bnd))
deg = [e for e in nm if len(e.link_faces) == 0]
print("DEGENERATE (0-face) EDGES:", len(deg))
# Map boundary edges by z-band and side
zs = Counter()
for e in bnd:
    z = round((e.verts[0].co.z + e.verts[1].co.z) / 2, 2)
    zs[z] += 1
print("BOUNDARY BY Z:", dict(sorted(zs.items())))
# Sample boundary edge centers to identify the loops
for e in bnd[:6]:
    c = (e.verts[0].co + e.verts[1].co) / 2
    print("BND at (%.3f, %.3f, %.3f)" % (c.x, c.y, c.z))
bm.free()

# Keep only the clean object + lights; save scratch.
for o in list(bpy.data.objects):
    if o is not clean and o.name not in ("v4_key", "v4_fill", "v4_rim"):
        bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SAVED", OUT, flush=True)
print("CLEAN TEST DONE", flush=True)
