"""S09 RIG — build the armature from the MPFB joint-group centroids
(the evaluated mesh's rest shape, with the S03/S04 face keys applied).
The joint groups are 8-vert locator cubes, NOT skinning weights, so this
script also computes PROXIMITY skinning weights (distance-to-bone-segment
falloff, per-bone radius) and assigns them to the vertex groups.
Adds the Armature modifier to the Human (first in the stack), IK for the
arms/legs (chain 2 + pole targets), brow control bones, and bone-parents
the face/dread/tattoo objects to the head/neck bones.
Saves rig/quezada_s09_rig.blend.
"""
import os
import math
import bpy
from mathutils import Vector

WD = os.path.expanduser("~/workspace/_quezada-rig-blender-20261112")
BLEND = os.path.join(WD, "rig", "quezada_s08_toon.blend")
bpy.ops.wm.open_mainfile(filepath=BLEND)
bpy.context.preferences.edit.use_global_undo = False

h = bpy.context.scene.objects["Human"]
deps = bpy.context.evaluated_depsgraph_get()
ev = h.evaluated_get(deps)
evme = ev.to_mesh()

# ---------- joint centroids from the evaluated mesh ----------
def centroid(gname):
    g = h.vertex_groups.get(gname)
    if not g:
        return None
    gi = g.index
    tot = Vector((0, 0, 0))
    wsum = 0.0
    for v in evme.vertices:
        for ge in v.groups:
            if ge.group == gi and ge.weight > 0.01:
                tot += Vector(v.co) * ge.weight
                wsum += ge.weight
    if wsum == 0:
        return None
    return tot / wsum

CENT = {}
for j in ["joint-pelvis", "joint-spine-1", "joint-spine-2", "joint-spine-3",
          "joint-spine-4", "joint-neck", "joint-head", "joint-head-2",
          "joint-jaw", "joint-mouth",
          "joint-l-clavicle", "joint-l-shoulder", "joint-l-elbow",
          "joint-l-hand", "joint-r-clavicle", "joint-r-shoulder",
          "joint-r-elbow", "joint-r-hand",
          "joint-l-upper-leg", "joint-l-knee", "joint-l-ankle",
          "joint-l-foot-1", "joint-l-foot-2",
          "joint-r-upper-leg", "joint-r-knee", "joint-r-ankle",
          "joint-r-foot-1", "joint-r-foot-2",
          "joint-l-eye", "joint-r-eye",
          "joint-l-upperlid", "joint-l-lowerlid",
          "joint-r-upperlid", "joint-r-lowerlid",
          "joint-l-scapula", "joint-r-scapula"]:
    CENT[j] = centroid(j)
# fingers: 5 fingers x 4 segments, both hands
for side in ("l", "r"):
    for f in range(1, 6):
        for s in range(1, 5):
            CENT[f"joint-{side}-finger-{f}-{s}"] = centroid(f"joint-{side}-finger-{f}-{s}")
ev.to_mesh_clear()
missing = [k for k, v in CENT.items() if v is None]
print(f"S09RIG centroids: {len(CENT)-len(missing)}/{len(CENT)} found; "
      f"missing={missing}", flush=True)

# ---------- armature ----------
arm_data = bpy.data.armatures.new("RIG_Quezada")
arm = bpy.data.objects.new("RIG_Quezada", arm_data)
bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")

# (bone, parent, head, tail, deform, radius)
BONES = []
def bone(name, parent, head, tail, deform=True, radius=0.06):
    BONES.append((name, parent, Vector(head), Vector(tail), deform, radius))

C = CENT
# spine chain (by height: pelvis -> spine-4 -> spine-3 -> spine-2 -> spine-1 -> neck -> head -> head-2)
bone("joint-pelvis", None, C["joint-pelvis"], C["joint-spine-4"], True, 0.12)
bone("joint-spine-4", "joint-pelvis", C["joint-spine-4"], C["joint-spine-3"], True, 0.10)
bone("joint-spine-3", "joint-spine-4", C["joint-spine-3"], C["joint-spine-2"], True, 0.10)
bone("joint-spine-2", "joint-spine-3", C["joint-spine-2"], C["joint-spine-1"], True, 0.10)
bone("joint-spine-1", "joint-spine-2", C["joint-spine-1"], C["joint-neck"], True, 0.10)
bone("joint-neck", "joint-spine-1", C["joint-neck"], C["joint-head"], True, 0.07)
bone("joint-head", "joint-neck", C["joint-head"], C["joint-head-2"], True, 0.09)
bone("joint-head-2", "joint-head", C["joint-head-2"],
     C["joint-head-2"] + Vector((0, 0, 0.06)), True, 0.09)
# face
bone("joint-jaw", "joint-head", C["joint-jaw"],
     C["joint-jaw"] + Vector((0, -0.01, -0.03)), True, 0.04)
bone("joint-mouth", "joint-head", C["joint-mouth"],
     C["joint-mouth"] + Vector((0, -0.02, 0)), True, 0.03)
for s in ("l", "r"):
    bone(f"joint-{s}-eye", "joint-head", C[f"joint-{s}-eye"],
         C[f"joint-{s}-eye"] + Vector((0, -0.02, 0)), True, 0.02)
    bone(f"joint-{s}-upperlid", "joint-head", C[f"joint-{s}-upperlid"],
         C[f"joint-{s}-upperlid"] + Vector((0, -0.01, 0.01)), True, 0.02)
    bone(f"joint-{s}-lowerlid", "joint-head", C[f"joint-{s}-lowerlid"],
         C[f"joint-{s}-lowerlid"] + Vector((0, -0.01, -0.01)), True, 0.02)
    bone(f"joint-{s}-scapula", "joint-spine-1", C[f"joint-{s}-scapula"],
         C[f"joint-{s}-shoulder"], True, 0.06)
    # arm chain
    bone(f"joint-{s}-clavicle", "joint-spine-1", C[f"joint-{s}-clavicle"],
         C[f"joint-{s}-shoulder"], True, 0.06)
    bone(f"joint-{s}-shoulder", f"joint-{s}-clavicle", C[f"joint-{s}-shoulder"],
         C[f"joint-{s}-elbow"], True, 0.07)
    bone(f"joint-{s}-elbow", f"joint-{s}-shoulder", C[f"joint-{s}-elbow"],
         C[f"joint-{s}-hand"], True, 0.06)
    bone(f"joint-{s}-hand", f"joint-{s}-elbow", C[f"joint-{s}-hand"],
         C[f"joint-{s}-hand"] + Vector((0, -0.05, -0.03)), True, 0.05)
    # fingers (parent: hand -> seg1 -> seg2 -> seg3 -> seg4)
    for f in range(1, 6):
        for sg in range(1, 5):
            nm = f"joint-{s}-finger-{f}-{sg}"
            if CENT.get(nm) is None:
                continue
            if sg < 4 and CENT.get(f"joint-{s}-finger-{f}-{sg+1}") is not None:
                tail = CENT[f"joint-{s}-finger-{f}-{sg+1}"]
            else:
                # last segment: extend along the finger direction
                prev = CENT[f"joint-{s}-finger-{f}-{sg-1}"] if sg > 1 else C[f"joint-{s}-hand"]
                d = CENT[nm] - prev
                tail = CENT[nm] + d.normalized() * 0.02 if d.length > 0 else CENT[nm] + Vector((0, -0.02, 0))
            parent = f"joint-{s}-hand" if sg == 1 else f"joint-{s}-finger-{f}-{sg-1}"
            bone(nm, parent, CENT[nm], tail, True, 0.015)
    # leg chain
    bone(f"joint-{s}-upper-leg", "joint-pelvis", C[f"joint-{s}-upper-leg"],
         C[f"joint-{s}-knee"], True, 0.09)
    bone(f"joint-{s}-knee", f"joint-{s}-upper-leg", C[f"joint-{s}-knee"],
         C[f"joint-{s}-ankle"], True, 0.07)
    bone(f"joint-{s}-ankle", f"joint-{s}-knee", C[f"joint-{s}-ankle"],
         C[f"joint-{s}-foot-1"], True, 0.05)
    bone(f"joint-{s}-foot-1", f"joint-{s}-ankle", C[f"joint-{s}-foot-1"],
         C[f"joint-{s}-foot-2"], True, 0.04)
    bone(f"joint-{s}-foot-2", f"joint-{s}-foot-1", C[f"joint-{s}-foot-2"],
         C[f"joint-{s}-foot-2"] + Vector((0, -0.05, 0)), True, 0.04)

# control bones (non-deforming): IK targets + poles + brow controls
for s in ("l", "r"):
    side = "L" if s == "l" else "R"
    # IK hand target at the hand centroid
    bone(f"IK_Hand_{side}", None, C[f"joint-{s}-hand"],
         C[f"joint-{s}-hand"] + Vector((0, 0, 0.05)), False, 0.05)
    # elbow pole behind the elbow (+Y = behind, he faces -Y)
    bone(f"Pole_Elbow_{side}", None,
         C[f"joint-{s}-elbow"] + Vector((0, 0.30, 0)),
         C[f"joint-{s}-elbow"] + Vector((0, 0.30, 0.05)), False, 0.03)
    # IK foot target at the ankle centroid
    bone(f"IK_Foot_{side}", None, C[f"joint-{s}-ankle"],
         C[f"joint-{s}-ankle"] + Vector((0, 0, 0.05)), False, 0.05)
    # knee pole in front of the knee (-Y = front)
    bone(f"Pole_Knee_{side}", None,
         C[f"joint-{s}-knee"] + Vector((0, -0.30, 0)),
         C[f"joint-{s}-knee"] + Vector((0, -0.30, 0.05)), False, 0.03)

# brow controls (from the Brow mesh objects' locations)
for s, oname in (("L", "Brow_L"), ("R", "Brow_R")):
    ob = bpy.context.scene.objects.get(oname)
    if ob:
        loc = Vector(ob.location)
        bone(f"CTRL_Brow_{s}", "joint-head", loc, loc + Vector((0, 0, 0.03)),
             False, 0.02)
        print(f"S09RIG CTRL_Brow_{s} at {tuple(round(c,3) for c in loc)}", flush=True)

# create the edit bones
for name, parent, head, tail, deform, radius in BONES:
    eb = arm_data.edit_bones.new(name)
    eb.head = head
    eb.tail = tail
    eb.use_deform = deform
    eb.head_radius = radius
    eb.tail_radius = radius * 0.8
    if parent:
        eb.parent = arm_data.edit_bones[parent]
    # roll: bone local Z toward the character's front (-Y)
    try:
        eb.align_roll(Vector((0, -1, 0)))
    except Exception:
        pass
print(f"S09RIG created {len(BONES)} bones", flush=True)

bpy.ops.object.mode_set(mode="OBJECT")

# ---------- IK constraints ----------
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
for s in ("l", "r"):
    side = "L" if s == "l" else "R"
    # arm IK on the elbow (forearm), chain 2
    pb = arm.pose.bones[f"joint-{s}-elbow"]
    ik = pb.constraints.new("IK")
    ik.target = arm
    ik.subtarget = f"IK_Hand_{side}"
    ik.chain_count = 2
    ik.pole_target = arm
    ik.pole_subtarget = f"Pole_Elbow_{side}"
    ik.pole_angle = 0.0
    # leg IK on the knee (shin), chain 2
    pb2 = arm.pose.bones[f"joint-{s}-knee"]
    ik2 = pb2.constraints.new("IK")
    ik2.target = arm
    ik2.subtarget = f"IK_Foot_{side}"
    ik2.chain_count = 2
    ik2.pole_target = arm
    ik2.pole_subtarget = f"Pole_Knee_{side}"
    ik2.pole_angle = 0.0
    print(f"S09RIG IK added: arm {side} (elbow, chain 2) + leg {side} (knee, chain 2)",
          flush=True)
bpy.ops.object.mode_set(mode="OBJECT")

# ---------- proximity skinning weights ----------
def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared)) if ab.length_squared > 0 else 0.0
    return (p - (a + ab * t)).length

# bone segments (deform bones only) from the created armature
segs = []
for name, parent, head, tail, deform, radius in BONES:
    if deform:
        segs.append((name, head, tail, radius))

# clear the old locator-only joint groups (keep the group objects, reset weights)
for name, _, _, _ in segs:
    g = h.vertex_groups.get(name)
    if g:
        h.vertex_groups.remove(g)
# (re)create groups and fill by proximity falloff
groups = {name: h.vertex_groups.new(name=name) for name, _, _, _ in segs}
print(f"S09RIG assigning proximity weights over {len(h.data.vertices)} verts x "
      f"{len(segs)} bones ...", flush=True)
for v in h.data.vertices:
    p = Vector(v.co)
    ws = []
    for name, a, b, radius in segs:
        d = seg_dist(p, a, b)
        if d < radius * 2.5:
            w = 1.0 / (1.0 + (d / radius) ** 2)
            ws.append((name, w))
    if not ws:
        # fall back: nearest bone, weight 1
        best = min(segs, key=lambda s: seg_dist(p, s[1], s[2]))
        ws = [(best[0], 1.0)]
    tot = sum(w for _, w in ws)
    for name, w in ws:
        groups[name].add([v.index], w / tot, "REPLACE")
print("S09RIG proximity weights assigned", flush=True)

# ---------- Armature modifier (first in the stack) ----------
mod = h.modifiers.new("Armature", "ARMATURE")
mod.object = arm
# move it to the top
while h.modifiers.find("Armature") > 0:
    bpy.context.view_layer.objects.active = h
    bpy.ops.object.modifier_move_up(modifier="Armature")
print("S09RIG Armature modifier added (top of stack):",
      [(m.name, m.type) for m in h.modifiers], flush=True)

# ---------- bone-parent the face/dread/tattoo objects ----------
def bone_parent(obj_name, bone_name):
    ob = bpy.context.scene.objects.get(obj_name)
    if not ob:
        print(f"S09RIG bone-parent {obj_name}: MISSING", flush=True)
        return
    ob.parent = arm
    ob.parent_type = "BONE"
    ob.parent_bone = bone_name
    print(f"S09RIG {obj_name} -> bone {bone_name}", flush=True)

# face pieces -> head bone (eyes to the eye bones, brows to the brow controls)
for nm in ("EyeBall_L", "EyeIris_L"):
    bone_parent(nm, "joint-l-eye")
for nm in ("EyeBall_R", "EyeIris_R"):
    bone_parent(nm, "joint-r-eye")
for nm in ("SeptumHoop", "NostrilStud_L", "CheekCrack"):
    bone_parent(nm, "joint-head")
# brows: parent to the brow control bones (not the eye bones)
for nm, b in (("Brow_L", "CTRL_Brow_L"), ("Brow_R", "CTRL_Brow_R")):
    bone_parent(nm, b)
# neck tattoo -> neck bone
for nm in ("NeckRing_0", "NeckRing_1", "NeckRing_2", "NeckRing_3",
           "NeckBar_0", "NeckBar_1", "NeckBar_2", "NeckBar_3",
           "NeckBar_b0", "NeckBar_b1", "NeckBar_b2",
           "ThroatEyeOutline", "ThroatEyeIris", "ThroatEyePupil",
           "NeckTri_0", "NeckTri_1", "NeckTri_2", "NeckTri_3"):
    bone_parent(nm, "joint-neck")
# dreads + rings + haircap -> head bone
for nm in [f"Dread_{s}_{c}" for s in ("L", "R") for c in "ABCDEFGH"]:
    bone_parent(nm, "joint-head")
for nm in ("Ring_L_A", "Ring_R_A", "Ring_L_C", "Ring_R_C", "HairCap"):
    bone_parent(nm, "joint-head")
# finger symbols -> the right-hand finger bones (middle phalanx = segment 2)
bone_parent("FingerSym_Index", "joint-r-finger-2-2")
bone_parent("FingerSym_Middle", "joint-r-finger-3-2")
bone_parent("FingerSym_Ring", "joint-r-finger-4-2")

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "rig", "quezada_s09_rig.blend"))
print("S09RIG SAVED rig/quezada_s09_rig.blend", flush=True)
