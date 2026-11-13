"""S10 FULL REWEIGHT — recompute ALL deform-bone proximity weights from
the EVALUATED (shape-keyed, all modifiers disabled) vert positions.
The S09 weights were computed from the BASE mesh positions against the
evaluated bone segments; the shape keys offset them, so the arm weights
are wrong (the forearm is weighted to the shoulder, so the elbow never
bends in the guard — the mesh stays straight while the bones bend) and
the shoulder verts spike. The finger fix proved the evaluated-position
method works. Same proximity function + radii as S09. Only the
deform-bone groups are touched; the region groups (body/Left/Right/
scalp/HelperGeometry/JointCubes) are left alone (the Mask uses "body").
Saves the blend.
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


def radius_for(name):
    n = name.lower()
    if "pelvis" in n:
        return 0.12
    if "spine" in n:
        return 0.10
    if "head" in n or "upper-leg" in n:
        return 0.09
    if "shoulder" in n or "neck" in n:
        return 0.07
    if "elbow" in n or "knee" in n or "clavicle" in n or "scapula" in n:
        return 0.06
    if "hand" in n or "foot" in n or "ankle" in n:
        return 0.05
    if "jaw" in n:
        return 0.04
    if "mouth" in n:
        return 0.03
    if "eye" in n or "lid" in n:
        return 0.02
    if "finger" in n:
        return 0.015
    return 0.06


# deform bones only (skip the control bones)
deform = {}
for eb in arm.data.bones:
    if not eb.use_deform:
        continue
    deform[eb.name] = (Vector(eb.head_local), Vector(eb.tail_local),
                       radius_for(eb.name))
print(f"S10REW deform bones: {len(deform)}", flush=True)

# evaluated (shape-keyed, ALL modifiers disabled) vert positions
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
print(f"S10REW evaluated verts: {len(eval_pos)} "
      f"(base: {len(h.data.vertices)})", flush=True)
assert len(eval_pos) == len(h.data.vertices)


def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + t * ab)).length


# compute the new weights
new_w = {}
for vi, p in enumerate(eval_pos):
    ws = {}
    for bname, (a, b, r) in deform.items():
        d = seg_dist(p, a, b)
        if d < r * 2.5:
            ws[bname] = 1.0 / (1.0 + (d / r) ** 2)
    if ws:
        tot = sum(ws.values())
        new_w[vi] = {k: v / tot for k, v in ws.items()}
print(f"S10REW verts with weights: {len(new_w)} / {len(eval_pos)}", flush=True)

# replace ONLY the deform-bone groups (leave region groups alone)
deform_names = set(deform.keys())
for vi, ws in new_w.items():
    # remove this vert from its current deform groups
    for g in list(h.data.vertices[vi].groups):
        gn = h.vertex_groups[g.group].name
        if gn in deform_names:
            h.vertex_groups[g.group].remove([vi])
    for gname, w in ws.items():
        vg = h.vertex_groups.get(gname)
        if vg is None:
            vg = h.vertex_groups.new(name=gname)
        vg.add([vi], w, "REPLACE")
print("S10REW assigned new weights", flush=True)

bpy.ops.wm.save_mainfile()
print("S10REW SAVED rig/quezada_s09_rig.blend", flush=True)
