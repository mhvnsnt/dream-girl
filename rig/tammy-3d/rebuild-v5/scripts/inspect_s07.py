#!/usr/bin/env python3
"""S07 inspect — bboxes + materials + modifiers of the s07 blend (data-only)."""
import bpy
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07.blend")
print("OBJECTS:", sorted(o.name for o in bpy.data.objects), flush=True)
for o in bpy.data.objects:
    if o.type == 'MESH':
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
        xs = [v.x for v in bb]; ys = [v.y for v in bb]; zs = [v.z for v in bb]
        print("MESH %-22s verts=%5d x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f] mats=%s mods=%s parent=%s" % (
            o.name, len(o.data.vertices), min(xs), max(xs), min(ys), max(ys),
            min(zs), max(zs),
            [m.name if m else "-" for m in o.data.materials],
            [(m.type, m.name) for m in o.modifiers],
            o.parent.name if o.parent else "-"), flush=True)
    elif o.type == 'ARMATURE':
        print("ARMATURE %-18s bones=%d" % (o.name, len(o.data.bones)), flush=True)
    elif o.type == 'LIGHT':
        print("LIGHT %-22s energy=%s" % (o.name, o.data.energy), flush=True)

# skin material node check on the body
body = bpy.data.objects.get("TAMMY_v5")
if body:
    print("BODY UV layers:", [u.name for u in body.data.uv_layers], flush=True)
    print("BODY vertex groups:", sorted(g.name for g in body.vertex_groups), flush=True)
skin = bpy.data.materials.get("TAMMY_skin")
if skin and skin.use_nodes:
    for n in skin.node_tree.nodes:
        print("SKIN NODE %-28s type=%s" % (n.name, n.type), flush=True)
        if n.type == 'TEX_IMAGE':
            print("   image=%s" % (n.image.name if n.image else None), flush=True)
