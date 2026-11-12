"""Clean neck bridge for Janae v1.4 (zipper loft).

History:
- v1/v1.1: bmesh.ops.bridge_loops fanned a 124-vert head ring onto a
  74-vert body ring -> sawtooth + open fragment edges.
- v1.2/v1.3: bridge_1to1 subdivided the smaller ring to match the larger
  and stitched quads 1:1 BY INDEX. That assumes the two rings' vertices
  sit at corresponding angles -- they do not (GNM vs MPFB topology), so
  the quads were sheared (mean angular mismatch 28 deg, max 161 deg;
  all 124 loft quads non-planar) and rendered as a thick black band.

This version is a ZIPPER loft: both rings are ordered by angle around
the neck centre, then a strip of triangles is built by always advancing
the ring whose next vertex sits at the smaller angle. That tiles the
strip between the rings with no twist, regardless of the two rings'
vertex counts or distributions. The endpoints are the REAL head and body
rings; the loft only interpolates between them.

BMESH GOTCHA: a bmesh op that changes topology invalidates previously
fetched BMVert/BMEdge Python objects, so this module works with vertex
INDICES throughout and re-fetches via bm.verts[i] (after
ensure_lookup_table) whenever it needs a live object.

Usage:
    n_faces = bridge_zipper(bm, head_ring_edges, body_ring_edges, centre)
"""
import math

import bmesh


def _ordered_loop_idx(bm, edges):
    """Order a closed edge loop into a list of vertex INDICES."""
    adj = {}
    for e in edges:
        a, b = e.verts[0].index, e.verts[1].index
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    start = edges[0].verts[0].index
    loop = [start]
    prev, cur = None, start
    while True:
        nxts = [v for v in adj[cur] if v != prev]
        if not nxts:
            break
        nxt = nxts[0]
        if nxt == start:
            break
        loop.append(nxt)
        prev, cur = cur, nxt
        if len(loop) > len(edges) + 2:
            break
    return loop


def _signed_area_xy(bm, loop):
    """Signed area of the loop projected onto XY (winding direction)."""
    a = 0.0
    n = len(loop)
    for i in range(n):
        v1, v2 = bm.verts[loop[i]], bm.verts[loop[(i + 1) % n]]
        a += v1.co.x * v2.co.y - v2.co.x * v1.co.y
    return a * 0.5


def _angles_unwrapped(bm, loop, centre):
    """Angles of the loop's verts around centre, unwrapped to increase
    monotonically (the loop winds once around the centre). Returns a list
    of length len(loop)+1 (the last entry is the first angle + 2*pi)."""
    angs = [math.atan2(bm.verts[i].co.y - centre.y, bm.verts[i].co.x - centre.x)
            for i in loop]
    out = [angs[0]]
    for a in angs[1:]:
        while a < out[-1] - math.pi:
            a += 2 * math.pi
        while a > out[-1] + math.pi:
            a -= 2 * math.pi
        out.append(a)
    out.append(out[0] + 2 * math.pi)
    return out


def _rotate_to_angle0(bm, loop, centre):
    """Rotate the loop list so it starts at the vert closest to angle 0
    (+X from the centre), preserving winding."""
    angs = [math.atan2(bm.verts[i].co.y - centre.y, bm.verts[i].co.x - centre.x) for i in loop]
    i0 = min(range(len(loop)), key=lambda i: abs(angs[i]))
    return loop[i0:] + loop[:i0]


def bridge_zipper(bm, head_ring_edges, body_ring_edges, centre):
    """Zipper-triangulate the strip between the two rings. Returns the
    number of faces created."""
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    head = _ordered_loop_idx(bm, head_ring_edges)
    body = _ordered_loop_idx(bm, body_ring_edges)
    if len(head) < 3 or len(body) < 3:
        raise RuntimeError(f"bridge: ring too short head={len(head)} body={len(body)}")
    # same winding direction (signed area in XY); then force CCW so the
    # unwrapped angles increase monotonically and the triangle winding
    # below (derived for CCW rings, head above body) points outward.
    if (_signed_area_xy(bm, head) > 0) != (_signed_area_xy(bm, body) > 0):
        body = body[::-1]
    if _signed_area_xy(bm, head) < 0:
        head = head[::-1]
        body = body[::-1]
    # same phase: start both at angle 0
    head = _rotate_to_angle0(bm, head, centre)
    body = _rotate_to_angle0(bm, body, centre)
    ha = _angles_unwrapped(bm, head, centre)
    ba = _angles_unwrapped(bm, body, centre)
    H, B = len(head), len(body)
    bm.verts.ensure_lookup_table()
    faces = 0
    i = j = 0
    # zipper: advance the ring whose next vertex is at the smaller angle.
    # Triangle orders are for CCW rings (head above body) and give
    # outward normals (verified by cross-product: radial component > 0).
    while i < H or j < B:
        a_next = ha[i + 1] if i < H else float("inf")
        b_next = ba[j + 1] if j < B else float("inf")
        if a_next <= b_next:
            # advance head: triangle (head[i], body[j], head[i+1])
            try:
                f = bm.faces.new((bm.verts[head[i % H]], bm.verts[body[j % B]],
                                  bm.verts[head[(i + 1) % H]]))
                f.smooth = True
                faces += 1
            except ValueError:
                pass
            i += 1
        else:
            # advance body: triangle (head[i], body[j], body[j+1])
            try:
                f = bm.faces.new((bm.verts[head[i % H]], bm.verts[body[j % B]],
                                  bm.verts[body[(j + 1) % B]]))
                f.smooth = True
                faces += 1
            except ValueError:
                pass
            j += 1
    return faces
