#!/usr/bin/env python3
"""REBUILD S07a — APPEND the owner-approved hair + dress + choker from the
v4 blend into the rebuild. Hair is UNTOUCHED (owner-approved, stays).
The v4 accessories are parented to the v4 DAZ rig (TAMMY_rig) — for the
S07 gate stills they are placed STATICALLY (parent cleared, world
transform kept), since the gate is a still render, not a pose test.
The v4 skin/hair/dress/choker materials come with the append.
Input: tammy_rig_v5_s06b.blend + tammy_rig_v4_fix.blend.
Output: tammy_rig_v5_s07.blend.
"""
import bpy

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s06b.blend"
V4 = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s07.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

APPEND = ["TAMMY_hair", "TAMMY_dress", "TAMMY_chokers_black", "TAMMY_choker_heart"]
with bpy.data.libraries.load(V4, link=False) as (data_from, data_to):
    data_to.objects = [n for n in APPEND if n in data_from.objects]
print("S07a appended: %s" % [o.name for o in data_to.objects], flush=True)

for ob in data_to.objects:
    if ob is None:
        continue
    bpy.context.collection.objects.link(ob)
    # clear the v4-rig parent, KEEP the world transform (static placement)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
    ob.select_set(False)
    print("S07a placed %-24s verts=%d parent=%s" % (
        ob.name, len(ob.data.vertices), ob.parent.name if ob.parent else "-"), flush=True)

# --- apply the v4 skin material to the rebuild body (warm medium-brown) ---
skin = bpy.data.materials.get("TAMMY_skin")
body = bpy.data.objects.get("TAMMY_v5")
if skin is not None and body is not None:
    body.data.materials.clear()
    body.data.materials.append(skin)
    print("S07a skin material applied to TAMMY_v5: %s" % skin.name, flush=True)
else:
    print("S07a skin material NOT found (skin=%s)" % (skin is not None), flush=True)

# report the appended materials
for ob in data_to.objects:
    if ob is None:
        continue
    print("S07a %-24s materials=%s" % (
        ob.name, [m.name if m else "-" for m in ob.data.materials]), flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S07a SAVED", DST, flush=True)
