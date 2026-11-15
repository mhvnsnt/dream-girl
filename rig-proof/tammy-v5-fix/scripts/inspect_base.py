"""inspect_base.py — inspect-only inventory + measurements of tammy_v5_fix.blend.
No render, no save. Prints to stdout; run with --factory-startup -b --python.
Usage: blender -b --factory-startup <blend> --python inspect_base.py
"""
import bpy, json, math
from collections import defaultdict

def log(*a):
    print("[INSPECT]", *a)

log("BLEND:", bpy.data.filepath)
log("OBJECTS:")
for ob in bpy.data.objects:
    extra = ""
    if ob.type == 'MESH':
        me = ob.data
        extra = f"verts={len(me.vertices)} polys={len(me.polygons)} shape_keys={len(me.shape_keys.key_blocks) if me.shape_keys else 0}"
    if ob.type == 'ARMATURE':
        extra = f"bones={len(ob.data.bones)}"
    log(f"  {ob.name} type={ob.type} parent={ob.parent.name if ob.parent else None} hide_render={ob.hide_render} {extra}")

log("ARMATURE BONES:")
arm = None
for ob in bpy.data.objects:
    if ob.type == 'ARMATURE':
        arm = ob
        break
if arm:
    for b in arm.data.bones:
        log(f"  {b.name} head={tuple(round(v,3) for v in b.head_local)} tail={tuple(round(v,3) for v in b.tail_local)} len={b.length:.3f} parent={b.parent.name if b.parent else None}")
    log("POSE BONE CONSTRAINTS/DRIVERS (non-empty only):")
    for pb in arm.pose.bones:
        if pb.constraints:
            log(f"  {pb.name} constraints: {[(c.type, round(c.influence,3)) for c in pb.constraints]}")
    # drivers on pose bones
    if arm.animation_data and arm.animation_data.drivers:
        for d in arm.animation_data.drivers:
            log(f"  DRIVER {d.data_path} expr={d.driver.expression}")
    log("CUSTOM PROPS on armature object:")
    for k in arm.keys():
        if k.startswith("dg_") or k.startswith("ik_"):
            v = arm[k]
            log(f"  {k} = {str(v)[:200]}")
    log("CTRL_master custom props:")
    cm = arm.pose.bones.get("CTRL_master")
    if cm:
        for k in cm.keys():
            log(f"  CTRL_master[{k}] = {cm[k]}")

log("SHAPE KEYS (all meshes):")
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ob.data.shape_keys:
        for kb in ob.data.shape_keys.key_blocks:
            log(f"  {ob.name}: {kb.name} value={kb.value:.2f}")

log("MATERIALS + IMAGES:")
for mat in bpy.data.materials:
    log(f"  MAT {mat.name} use_nodes={mat.use_nodes}")
    if mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image:
                log(f"    TEX_IMAGE {n.image.name} size={n.image.size[0]}x{n.image.size[1]}")
for img in bpy.data.images:
    log(f"  IMG {img.name} {img.size[0]}x{img.size[1]} packed={img.packed_file is not None}")

def zband_profile(me, name, z0, z1, step=0.05):
    """x/y extent of verts in z bands."""
    log(f"PROFILE {name} (z bands, x_min..x_max, y_min..y_max, n):")
    z = z0
    while z < z1:
        vs = [v.co for v in me.vertices if z <= v.co.z < z + step]
        if vs:
            xs = [c.x for c in vs]; ys = [c.y for c in vs]
            log(f"  z={z:.2f} x[{min(xs):.3f},{max(xs):.3f}] w={max(xs)-min(xs):.3f} y[{min(ys):.3f},{max(ys):.3f}] d={max(ys)-min(ys):.3f} n={len(vs)}")
        z += step

body = bpy.data.objects.get("TAMMY_body")
if body:
    me = body.data
    log(f"TAMMY_body bbox: x[{min(v.co.x for v in me.vertices):.3f},{max(v.co.x for v in me.vertices):.3f}] y[{min(v.co.y for v in me.vertices):.3f},{max(v.co.y for v in me.vertices):.3f}] z[{min(v.co.z for v in me.vertices):.3f},{max(v.co.z for v in me.vertices):.3f}]")
    zband_profile(me, "TAMMY_body", 0.0, 1.62, 0.05)

# dress mesh (find by name)
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ('WARDROBE' in ob.name or 'dress' in ob.name.lower() or 'sweater' in ob.name.lower()):
        log(f"DRESS MESH: {ob.name}")
        me = ob.data
        log(f"  bbox: x[{min(v.co.x for v in me.vertices):.3f},{max(v.co.x for v in me.vertices):.3f}] z[{min(v.co.z for v in me.vertices):.3f},{max(v.co.z for v in me.vertices):.3f}]")
        zband_profile(me, ob.name, 0.55, 1.35, 0.05)

# finger bones
if arm:
    log("FINGER BONES:")
    for b in arm.data.bones:
        if 'finger' in b.name.lower() or 'thumb' in b.name.lower() or 'index' in b.name.lower() or 'middle' in b.name.lower() or 'ring' in b.name.lower() or 'pinky' in b.name.lower():
            log(f"  {b.name} head={tuple(round(v,3) for v in b.head_local)} tail={tuple(round(v,3) for v in b.tail_local)} len={b.length:.4f} parent={b.parent.name if b.parent else None}")
    log("HAND/WRIST BONES:")
    for b in arm.data.bones:
        if 'hand' in b.name.lower() or 'wrist' in b.name.lower() or 'palm' in b.name.lower():
            log(f"  {b.name} head={tuple(round(v,3) for v in b.head_local)} tail={tuple(round(v,3) for v in b.tail_local)} len={b.length:.4f} parent={b.parent.name if b.parent else None}")
    # vertex groups on body for fingers
    if body:
        log("BODY VERTEX GROUPS (finger/hand related):")
        for vg in body.vertex_groups:
            if 'finger' in vg.name.lower() or 'thumb' in vg.name.lower() or 'hand' in vg.name.lower() or 'wrist' in vg.name.lower():
                n = sum(1 for v in body.data.vertices if any(g.group == vg.index and g.weight > 0.01 for g in v.groups))
                log(f"  {vg.name} verts={n}")
        log("BODY VERTEX GROUPS (arm/shoulder/neck/torso):")
        for vg in body.vertex_groups:
            if any(k in vg.name.lower() for k in ('arm','shoulder','clavicle','neck','spine','chest','pelvis','hip','torso')):
                n = sum(1 for v in body.data.vertices if any(g.group == vg.index and g.weight > 0.01 for g in v.groups))
                log(f"  {vg.name} verts={n}")

# face region measurements on body
if body:
    me = body.data
    log("FACE REGION (z 1.31-1.62):")
    face = [v.co for v in me.vertices if 1.31 <= v.co.z <= 1.62]
    if face:
        xs = [c.x for c in face]; ys = [c.y for c in face]; zs = [c.z for c in face]
        log(f"  x[{min(xs):.3f},{max(xs):.3f}] w={max(xs)-min(xs):.3f} y[{min(ys):.3f},{max(ys):.3f}] z[{min(zs):.3f},{max(zs):.3f}] n={len(face)}")
    # nose: front-most verts near center, z 1.40-1.52
    nose = [v.co for v in me.vertices if abs(v.co.x) < 0.04 and 1.40 <= v.co.z <= 1.52]
    if nose:
        log(f"  NOSE band: y front max={max(c.y for c in nose):.3f} (frontmost), x extent {min(c.x for c in nose):.3f}..{max(c.x for c in nose):.3f}, n={len(nose)}")
    # neck: z 1.28-1.42
    neck = [v.co for v in me.vertices if 1.28 <= v.co.z <= 1.42]
    if neck:
        xs = [c.x for c in neck]; ys = [c.y for c in neck]
        log(f"  NECK z1.28-1.42: x w={max(xs)-min(xs):.3f} y d={max(ys)-min(ys):.3f} n={len(neck)}")
    # eyes: verts near z 1.49, front
    eyes = [v.co for v in me.vertices if 1.46 <= v.co.z <= 1.52 and v.co.y < -0.08]
    if eyes:
        xs = sorted(c.x for c in eyes)
        log(f"  EYE band z1.46-1.52 front: x range {xs[0]:.3f}..{xs[-1]:.3f} n={len(eyes)}")
    # mouth: z 1.36-1.40 front
    mouth = [v.co for v in me.vertices if 1.36 <= v.co.z <= 1.40 and v.co.y < -0.08]
    if mouth:
        xs = [c.x for c in mouth]
        log(f"  MOUTH band z1.36-1.40 front: x[{min(xs):.3f},{max(xs):.3f}] w={max(xs)-min(xs):.3f} n={len(mouth)}")

log("INSPECT DONE")
