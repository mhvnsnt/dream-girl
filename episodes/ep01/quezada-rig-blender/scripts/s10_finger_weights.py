"""S10 FINGER WEIGHT FIX — the finger bones have (almost) no weights
because the S09 proximity weights were computed from the BASE mesh vert
positions against the EVALUATED (shape-keyed) bone segments; the shape
keys moved the hand ~10cm, so no base vert fell within the fingers'
small 0.015m radius. Fix: recompute the finger weights from the
EVALUATED (shape-keyed, Armature-disabled) vert positions, then
renormalise each affected vert's weights to sum to 1. Saves the blend.
"""
import os
import math
import bpy
from mathutils import Vector

WD = os.path.expanduser("~/workspace/_quezada-rig-blender-20261112")
BLEND = os.path.join(WD, "rig", "quezada_s09_rig.blend")
bpy.ops.wm.open_mainfile(filepath=BLEND)
bpy.context.preferences.edit.use_global_undo = False

arm = bpy.context.scene.objects["RIG_Quezada"]
h = bpy.context.scene.objects["Human"]

# the deform bones (name -> (head, tail, radius)) for the fingers only,
# from the armature's edit bones (rest pose, in the mesh's space)
finger_bones = {}
for eb in arm.data.bones:
    if "-finger-" in eb.name:
        finger_bones[eb.name] = (Vector(eb.head_local), Vector(eb.tail_local),
                                 0.015)
print(f"S10FINGFIX finger bones: {len(finger_bones)}", flush=True)

# evaluated (shape-keyed, ALL modifiers DISABLED) vert positions — the
# evaluated mesh must have the SAME 19,158 verts as the base mesh or the
# indices will not match (Subdiv makes 107,028; Solidify adds ~7,600;
# Mask hides the 1,000 JointCubes).
saved = {}
for m in h.modifiers:
    saved[m.name] = (m.show_viewport, m.show_render)
    m.show_viewport = False
    m.show_render = False
bpy.context.view_layer.update()
deps = bpy.context.evaluated_depsgraph_get()
ev = h.evaluated_get(deps)
evme = ev.to_mesh()
eval_pos = [Vector(v.co) for v in evme.vertices]
ev.to_mesh_clear()
for m in h.modifiers:
    m.show_viewport, m.show_render = saved[m.name]
bpy.context.view_layer.update()
print(f"S10FINGFIX evaluated verts: {len(eval_pos)} "
      f"(base mesh: {len(h.data.vertices)})", flush=True)
assert len(eval_pos) == len(h.data.vertices), \
    "evaluated/base vert count mismatch — indices would be wrong"


def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + t * ab)).length


# compute the finger weights per vert (proximity, same falloff as S09)
new_w = {}  # vert index -> {bone: weight}
for vi, p in enumerate(eval_pos):
    ws = {}
    for bname, (a, b, r) in finger_bones.items():
        d = seg_dist(p, a, b)
        if d < r * 2.5:
            ws[bname] = 1.0 / (1.0 + (d / r) ** 2)
    if ws:
        new_w[vi] = ws
print(f"S10FINGFIX verts receiving finger weights: {len(new_w)}", flush=True)

# assign + renormalise (existing weights + new finger weights -> sum 1.0)
# build the existing weight map first
existing = {}  # vert index -> {group: weight}
for v in h.data.vertices:
    for g in v.groups:
        gn = h.vertex_groups[g.group].name
        existing.setdefault(v.index, {})[gn] = g.weight

count = 0
for vi, ws in new_w.items():
    combined = dict(existing.get(vi, {}))
    for bname, w in ws.items():
        combined[bname] = combined.get(bname, 0.0) + w
    total = sum(combined.values())
    if total <= 0:
        continue
    # remove the old groups for this vert, then re-add normalised
    for gname in list(existing.get(vi, {}).keys()):
        vg = h.vertex_groups.get(gname)
        if vg:
            vg.remove([vi])
    for gname, w in combined.items():
        vg = h.vertex_groups.get(gname)
        if vg is None:
            vg = h.vertex_groups.new(name=gname)
        vg.add([vi], w / total, "REPLACE")
    count += 1
print(f"S10FINGFIX renormalised {count} verts", flush=True)

bpy.ops.wm.save_mainfile()
print("S10FINGFIX SAVED rig/quezada_s09_rig.blend", flush=True)
