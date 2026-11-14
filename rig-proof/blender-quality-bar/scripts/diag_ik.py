"""DIAG-IK — why didn't the point land in f96? Inspect-only, never saves.
Prints: IK_hand.R parent + rest location; its location fcurve keys;
IK constraint on lowerarm02.R (influence, mute, chain, pole); finger3-1.R
rotation fcurve keys; head rotation fcurve keys (control: these DID work).
"""
import bpy

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones
ik = pb["IK_hand.R"]
print("IK_hand.R parent:", ik.parent.name if ik.parent else None)
print("IK_hand.R rest head:", tuple(round(v, 3) for v in ik.head))
print("IK_hand.R location now:", tuple(round(v, 3) for v in ik.location))
print("IK_hand.R rotation_mode:", ik.rotation_mode)
print("IK_hand.R lock_location:", tuple(ik.lock_location))

for c in pb["lowerarm02.R"].constraints:
    print(f"CONSTRAINT lowerarm02.R: type={c.type} mute={getattr(c,'mute',None)} "
          f"influence={getattr(c,'influence',None)} target={c.target.name if c.target else None} "
          f"subtarget={c.subtarget} chain={getattr(c,'chain_count',None)}")

act = rig.animation_data.action
slot = rig.animation_data.action_slot
print("ACTION:", act.name if act else None, "SLOT:", slot)
fcurves = []
for layer in act.layers:
    for strip in layer.strips:
        fcurves.extend(strip.channelbag(slot).fcurves)
print("FCURVE COUNT:", len(fcurves))

def dump(path, idx=None):
    for fc in fcurves:
        if fc.data_path == path and (idx is None or fc.array_index == idx):
            print(f"FC {path}[{fc.array_index}]: "
                  f"{[(round(k.co[0]), round(k.co[1], 3)) for k in fc.keyframe_points]}")

dump('pose.bones["IK_hand.R"].location', 0)
dump('pose.bones["IK_hand.R"].location', 1)
dump('pose.bones["IK_hand.R"].location', 2)
dump('pose.bones["head"].rotation_euler', 1)
dump('pose.bones["finger3-1.R"].rotation_euler', 0)
dump('pose.bones["finger3-3.R"].rotation_euler', 0)
dump('pose.bones["HAIR_back_19_14"].rotation_euler', 2)
print("DIAG-IK DONE")
