#!/usr/bin/env python3
"""Sleeve cross-section at z bands (data-only). Print (x,y) of dress verts
with |x|>0.30 in thin z bands to see if the sleeve is a ring around the arm."""
import bpy
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07b.blend")
dress = bpy.data.objects["TAMMY_dress"]
def w(v):
    return dress.matrix_world @ v.co
for z0, z1 in [(1.18, 1.22), (1.05, 1.09), (0.94, 0.98), (0.84, 0.88)]:
    sel = [w(v) for v in dress.data.vertices
           if w(v).x > 0.30 and z0 <= w(v).z < z1]
    sel = sorted(sel, key=lambda p: (p.x, p.y))
    print("z %.2f-%.2f n=%d" % (z0, z1, len(sel)), flush=True)
    for p in sel:
        print("   (%.3f, %.3f)" % (p.x, p.y), flush=True)
