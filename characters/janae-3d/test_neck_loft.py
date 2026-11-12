"""Isolated test for neck_loft.bridge_1to1: two open cylinders (124-vert
ellipse ring + 74-vert ellipse ring, different radii/heights, like the real
GNM head neck vs MPFB body neck) joined into one mesh, then lofted.
Verifies: 124 faces created, no boundary edges remain, single component.
Run: blender -b --python test_neck_loft.py
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neck_loft import bridge_zipper


def make_ring(bm, cx, cy, z, rx, ry, n, rot=0.0):
    """Create an open ring of n verts (an ellipse) at height z, plus a fan
    of faces below it so the ring is a boundary loop of a real mesh."""
    verts = []
    for k in range(n):
        a = 2 * math.pi * k / n + rot
        verts.append(bm.verts.new(Vector((cx + rx * math.cos(a), cy + ry * math.sin(a), z))))
    # a skirt of quads going down 0.1 so the ring is a boundary loop
    skirt = []
    for k in range(n):
        a = 2 * math.pi * k / n + rot
        skirt.append(bm.verts.new(Vector((cx + rx * math.cos(a), cy + ry * math.sin(a), z - 0.1))))
    for k in range(n):
        k2 = (k + 1) % n
        bm.faces.new((verts[k], verts[k2], skirt[k2], skirt[k]))
    return verts


bm = bmesh.new()
# head ring: 124 verts, r ~0.079, at z=1.584, centre (0, -0.134)
head = make_ring(bm, 0.0, -0.134, 1.584, 0.079, 0.072, 124, rot=0.3)
# body ring: 74 verts, r ~0.056, at z=1.576, centre (0, -0.134)
body = make_ring(bm, 0.0, -0.134, 1.576, 0.056, 0.050, 74, rot=1.1)
# write to a real Mesh and re-read: a standalone bmesh leaves vert.index
# at -1, but a mesh-backed bmesh (like the real build's from_edit_mesh)
# has valid indices, which bridge_1to1 relies on.
me = bpy.data.meshes.new("loft_test")
bm.to_mesh(me)
bm.free()
bm = bmesh.new()
bm.from_mesh(me)
bm.verts.ensure_lookup_table()
bm.edges.ensure_lookup_table()
head_idx = {v.index for v in bm.verts if abs(v.co.z - 1.584) < 1e-6}
body_idx = {v.index for v in bm.verts if abs(v.co.z - 1.576) < 1e-6}
head_edges = [e for e in bm.edges if len(e.link_faces) == 1 and e.verts[0].index in head_idx]
body_edges = [e for e in bm.edges if len(e.link_faces) == 1 and e.verts[0].index in body_idx]
print(f"TEST: head ring edges {len(head_edges)}, body ring edges {len(body_edges)}")
n_faces = bridge_zipper(bm, head_edges, body_edges, Vector((0.0, -0.134, 1.580)))
print(f"TEST: loft faces created: {n_faces} (expect {124 + 74} = head+body verts, zipper triangles)")
# the loft faces must all point outward (radial dot > 0) -- a sheared or
# inverted loft is the v1.2/v1.3 black-band failure
import numpy as np
_cx, _cy = 0.0, -0.134
_inward = 0
_loft_n = 0
for f in bm.faces:
    c = f.calc_center_median()
    if abs(c.z - 1.580) > 0.006:
        continue
    _loft_n += 1
    rx, ry = c.x - _cx, c.y - _cy
    rl = (rx*rx + ry*ry) ** 0.5
    if rl < 1e-6:
        continue
    n = f.normal
    if (n.x*rx + n.y*ry) / rl < 0:
        _inward += 1
print(f"TEST: loft-band faces {_loft_n}, inward-normal {_inward} (expect 0)")
bnd_after = [e for e in bm.edges if len(e.link_faces) == 1]
print(f"TEST: boundary edges remaining: {len(bnd_after)} (expect 198 = the two skirt bottoms)")
# the rings themselves must be closed: no boundary edge at the ring heights
ring_bnd = [e for e in bnd_after
            if abs(e.verts[0].co.z - 1.584) < 1e-6 or abs(e.verts[0].co.z - 1.576) < 1e-6]
print(f"TEST: boundary edges at the rings: {len(ring_bnd)} (expect 0)")
print(f"TEST: total verts {len(bm.verts)}, faces {len(bm.faces)}")
# the loft quads must all be non-degenerate (area > 0)
bad = 0
for f in bm.faces:
    if f.calc_area() <= 1e-12:
        bad += 1
print(f"TEST: degenerate faces: {bad} (expect 0)")
assert n_faces == 124 + 74, f"expected 198 zipper faces, got {n_faces}"
assert _inward == 0, f"inward loft faces: {_inward}"
assert len(ring_bnd) == 0, f"boundary edges remain at the rings: {len(ring_bnd)}"
assert len(bnd_after) == 198, f"unexpected boundary count: {len(bnd_after)}"
assert bad == 0, f"degenerate faces: {bad}"
print("TEST LOFT PASS")
