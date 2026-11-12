#!/usr/bin/env python3
"""Compare v4-fix hair/head/dress fit vs v5 head/body (data-only)."""
import bpy
from mathutils import Vector

def bbox(ob):
    bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    xs = [v.x for v in bb]; ys = [v.y for v in bb]; zs = [v.z for v in bb]
    return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))

def head_band(ob, z0, z1):
    vs = [ob.matrix_world @ v.co for v in ob.data.vertices if z0 <= (ob.matrix_world @ v.co).z <= z1]
    if not vs:
        return None
    xs = [v.x for v in vs]; ys = [v.y for v in vs]
    return (len(vs), min(xs), max(xs), min(ys), max(ys))

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
print("=== V4-FIX ===", flush=True)
for name in ["TAMMY_body", "TAMMY_hair", "TAMMY_dress"]:
    ob = bpy.data.objects.get(name)
    if ob:
        print("V4 %-12s bbox x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f] verts=%d" % (name, *bbox(ob), len(ob.data.vertices)), flush=True)
body = bpy.data.objects.get("TAMMY_body")
for z0, z1, label in [(1.55, 1.62, "crown"), (1.46, 1.52, "eye-line"), (1.40, 1.46, "nose"), (1.31, 1.36, "chin")]:
    print("V4 head band %-9s %s" % (label, head_band(body, z0, z1)), flush=True)
hair = bpy.data.objects.get("TAMMY_hair")
# front hair verts (y > 0.05 = in front of head centre plane) by z band
for z0, z1, label in [(1.50, 1.62, "hair-top"), (1.40, 1.50, "hair-bangs"), (1.20, 1.40, "hair-sidelock"), (0.70, 1.20, "hair-backlen")]:
    vs = [hair.matrix_world @ v.co for v in hair.data.vertices if z0 <= (hair.matrix_world @ v.co).z <= z1]
    xs = [v.x for v in vs]; ys = [v.y for v in vs]
    print("V4 %-14s n=%5d x[%.3f,%.3f] y[%.3f,%.3f]" % (label, len(vs), min(xs), max(xs), min(ys), max(ys)), flush=True)

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07.blend")
print("=== V5-S07 ===", flush=True)
v5 = bpy.data.objects.get("TAMMY_v5")
for z0, z1, label in [(1.55, 1.62, "crown"), (1.46, 1.52, "eye-line"), (1.40, 1.46, "nose"), (1.31, 1.36, "chin")]:
    print("V5 head band %-9s %s" % (label, head_band(v5, z0, z1)), flush=True)
hair5 = bpy.data.objects.get("TAMMY_hair")
for z0, z1, label in [(1.50, 1.62, "hair-top"), (1.40, 1.50, "hair-bangs"), (1.20, 1.40, "hair-sidelock"), (0.70, 1.20, "hair-backlen")]:
    vs = [hair5.matrix_world @ v.co for v in hair5.data.vertices if z0 <= (hair5.matrix_world @ v.co).z <= z1]
    xs = [v.x for v in vs]; ys = [v.y for v in vs]
    print("V5 %-14s n=%5d x[%.3f,%.3f] y[%.3f,%.3f]" % (label, len(vs), min(xs), max(xs), min(ys), max(ys)), flush=True)
# v5 arm direction: shoulder->wrist from the rig bones
rig = bpy.data.objects.get("TAMMY_rig_v5")
for bn in ["upperarm.L", "forearm.L"]:
    b = rig.data.bones.get(bn)
    print("V5 bone %-12s head=%s tail=%s" % (bn, tuple(round(v, 3) for v in b.head_local), tuple(round(v, 3) for v in b.tail_local)), flush=True)
# v4 rig arm bones
bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
rig4 = bpy.data.objects.get("TAMMY_rig")
if rig4:
    for bn in ["upperarm01.L", "upperarm.L", "arm.L"]:
        b = rig4.data.bones.get(bn)
        if b:
            print("V4 bone %-14s head=%s tail=%s" % (bn, tuple(round(v, 3) for v in b.head_local), tuple(round(v, 3) for v in b.tail_local)), flush=True)
    print("V4 rig bones sample:", [b.name for b in rig4.data.bones][:20], flush=True)
