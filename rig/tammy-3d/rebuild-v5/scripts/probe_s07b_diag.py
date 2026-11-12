#!/usr/bin/env python3
"""S07b diagnosis probe (data-only):
1. sleeve verts vs v5 arm axis (is the forearm sleeve buried?),
2. hair side-lock y-extent at nose height (z 1.40-1.52),
3. v5 face surface y at the feature positions (eye/brow/mouth/blush x,z).
"""
import bpy, math
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07b.blend")
body = bpy.data.objects["TAMMY_v5"]
dress = bpy.data.objects["TAMMY_dress"]
hair = bpy.data.objects["TAMMY_hair"]

def w(ob, v):
    return ob.matrix_world @ v.co

# --- 1. sleeve vs arm axis (left side, x>0) ---
# arm polyline: shoulder (0.28,0,1.22) -> elbow (0.40,0,1.02) -> wrist (0.51,0,0.80)
pts = [Vector((0.28, 0, 1.22)), Vector((0.40, 0, 1.02)), Vector((0.51, 0, 0.80))]
def dist_to_polyline(p):
    best = 1e9; bestseg = None
    for a, b in ((pts[0], pts[1]), (pts[1], pts[2])):
        ab = b - a
        t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
        d = (p - (a + t * ab)).length
        if d < best:
            best = d; bestseg = (a, b, t)
    return best, bestseg
print("SLEEVE vs ARM (L): z-band, n, mean radial dist, min, max", flush=True)
for z0, z1 in [(1.15, 1.25), (1.02, 1.15), (0.90, 1.02), (0.80, 0.90)]:
    sel = [w(dress, v) for v in dress.data.vertices
           if w(dress, v).x > 0.30 and z0 <= w(dress, v).z < z1]
    if not sel:
        print("  z %.2f-%.2f: n=0" % (z0, z1), flush=True)
        continue
    ds = [dist_to_polyline(p)[0] for p in sel]
    print("  z %.2f-%.2f: n=%4d radial mean=%.3f min=%.3f max=%.3f" % (
        z0, z1, len(sel), sum(ds) / len(ds), min(ds), max(ds)), flush=True)
print("ARM radii (S04): upper 0.135 elbow 0.125 mid 0.105 lower 0.082 wrist 0.067", flush=True)

# --- 2. side locks at nose height ---
for z0, z1, label in [(1.40, 1.52, "locks@nose-h"), (1.31, 1.40, "locks@mouth-chin"), (1.20, 1.31, "locks@neck")]:
    sel = [w(hair, v) for v in hair.data.vertices
           if abs(w(hair, v).x) > 0.13 and z0 <= w(hair, v).z < z1]
    print("HAIR %-16s n=%4d x[%.3f,%.3f] y[%.3f,%.3f]" % (
        label, len(sel), min(p.x for p in sel), max(p.x for p in sel),
        min(p.y for p in sel), max(p.y for p in sel)), flush=True)
# centre bangs: |x|<0.05, most-forward y by z band
for z0, z1 in [(1.50, 1.62), (1.45, 1.50), (1.40, 1.45)]:
    sel = [w(hair, v) for v in hair.data.vertices
           if abs(w(hair, v).x) < 0.05 and z0 <= w(hair, v).z < z1]
    if sel:
        print("BANGS centre z %.2f-%.2f n=%4d y[%.3f,%.3f]" % (
            z0, z1, len(sel), min(p.y for p in sel), max(p.y for p in sel)), flush=True)

# --- 3. face surface y at feature positions ---
# for a given (x, z): the most-forward (min y) body vert near that (x,z)
def surf_y(x, z, tol=0.015):
    cands = [w(body, v) for v in body.data.vertices
             if abs(w(body, v).x - x) < tol and abs(w(body, v).z - z) < tol]
    if not cands:
        return None
    return min(p.y for p in cands)
for label, x, z in [("eye L centre", 0.070, 1.509), ("eye R centre", -0.070, 1.509),
                    ("eye L outer", 0.105, 1.509), ("eye L inner", 0.035, 1.509),
                    ("brow L", 0.070, 1.556), ("mouth centre", 0.0, 1.386),
                    ("mouth edge", 0.055, 1.386), ("blush L", 0.105, 1.462),
                    ("nose tip", 0.0, 1.446), ("chin", 0.0, 1.311)]:
    print("SURFACE %-16s x=%.3f z=%.3f front y=%s" % (label, x, z, surf_y(x, z)), flush=True)
