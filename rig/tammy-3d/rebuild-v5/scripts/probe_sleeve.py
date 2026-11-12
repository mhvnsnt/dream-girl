#!/usr/bin/env python3
"""Probe dress sleeve extent (data-only)."""
import bpy
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07.blend")
dress = bpy.data.objects["TAMMY_dress"]
def w(v):
    return dress.matrix_world @ v.co
for label, cond in [
    ("|x|>0.30 all z", lambda p: abs(p.x) > 0.30),
    ("|x|>0.30 z>0.95", lambda p: abs(p.x) > 0.30 and p.z > 0.95),
    ("|x|>0.30 z<=0.95", lambda p: abs(p.x) > 0.30 and p.z <= 0.95),
    ("|x|>0.30 z<0.75", lambda p: abs(p.x) > 0.30 and p.z < 0.75),
]:
    sel = [w(v) for v in dress.data.vertices if cond(w(v))]
    if sel:
        print("%-18s n=%4d x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f]" % (
            label, len(sel), min(p.x for p in sel), max(p.x for p in sel),
            min(p.y for p in sel), max(p.y for p in sel),
            min(p.z for p in sel), max(p.z for p in sel)), flush=True)
    else:
        print("%-18s n=0" % label, flush=True)
# wrist end: dress verts with |x|>0.50
sel = [w(v) for v in dress.data.vertices if abs(w(v).x) > 0.50]
print("sleeve tip |x|>0.50 n=%d z[%.3f,%.3f] y[%.3f,%.3f]" % (
    len(sel), min(p.z for p in sel), max(p.z for p in sel),
    min(p.y for p in sel), max(p.y for p in sel)), flush=True)
