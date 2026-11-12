#!/usr/bin/env python3
"""Inspect the fix blend: nose region verts, lid control, jaw verts.
Data-only (no render). Prints measurements to stdout.
Run: blender -b --factory-startup --python scripts/inspect_nose_lid_jaw.py
"""
import bpy
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
body = bpy.data.objects.get("TAMMY_body")
print("BODY:", body is not None, "verts:", len(body.data.vertices) if body else 0)

# --- NOSE: verts near nose tip (checkpoint: tip ~(0.001,-0.162,1.446)) ---
# Nose region: z in [1.42,1.48], y in [-0.20,-0.10], |x| < 0.06
nose = [v for v in body.data.vertices
        if 1.42 <= v.co.z <= 1.48 and -0.20 <= v.co.y <= -0.10 and abs(v.co.x) < 0.06]
print("NOSE REGION verts:", len(nose))
if nose:
    xs = [v.co.x for v in nose]
    ys = [v.co.y for v in nose]
    zs = [v.co.z for v in nose]
    print("NOSE x range: %.4f .. %.4f (width %.4f)" % (min(xs), max(xs), max(xs)-min(xs)))
    print("NOSE y range: %.4f .. %.4f" % (min(ys), max(ys)))
    print("NOSE z range: %.4f .. %.4f" % (min(zs), max(zs)))
    # width by z-band (tip vs bridge)
    for zlo, zhi, label in ((1.455, 1.48, "TIP"), (1.44, 1.455, "MID"), (1.42, 1.44, "BRIDGE")):
        band = [v for v in nose if zlo <= v.co.z <= zhi]
        if band:
            bx = [v.co.x for v in band]
            print("NOSE %s n=%d width=%.4f" % (label, len(band), max(bx)-min(bx)))

# --- LID CONTROL: search bones / shape keys / drivers mentioning lid/eye ---
arm = bpy.data.objects.get("TAMMY_armature") or next(
    (o for o in bpy.data.objects if o.type == 'ARMATURE'), None)
print("ARMATURE:", arm.name if arm else None)
if arm:
    lids = [b.name for b in arm.data.bones if 'lid' in b.name.lower() or 'eye' in b.name.lower()]
    print("LID/EYE BONES:", lids)
    for b in arm.pose.bones:
        if 'lid' in b.name.lower():
            print("LID POSE %s loc=%s rot=%s" % (b.name, tuple(round(x,3) for x in b.location), tuple(round(x,3) for x in b.rotation_euler)))
# Shape keys on body
if body.data.shape_keys:
    print("SHAPE KEYS:", [kb.name for kb in body.data.shape_keys.key_blocks])
else:
    print("SHAPE KEYS: none on TAMMY_body")
# Any object with 'lid' in the name
print("LID OBJECTS:", [o.name for o in bpy.data.objects if 'lid' in o.name.lower()])
print("EYE OBJECTS:", [o.name for o in bpy.data.objects if 'eye' in o.name.lower()])

# --- JAW: verts along the jawline (z ~1.30-1.38, |x| 0.05-0.12, y ~-0.10) ---
jaw = [v for v in body.data.vertices
       if 1.30 <= v.co.z <= 1.38 and 0.04 <= abs(v.co.x) <= 0.13 and -0.14 <= v.co.y <= -0.06]
print("JAW REGION verts:", len(jaw))
if jaw:
    xs = [v.co.x for v in jaw]
    zs = [v.co.z for v in jaw]
    print("JAW x range: %.4f .. %.4f  z range: %.4f .. %.4f" % (min(xs), max(xs), min(zs), max(zs)))
print("INSPECT DONE", flush=True)
