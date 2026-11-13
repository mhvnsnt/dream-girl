"""S09 IK POLE SEARCH (ALL CHAINS) — the computed pole angles were wrong
(the atan2 convention was off ~120deg; the left knee's true best is 90deg,
not the computed -29.9deg). Empirical fix: for each of the 4 IK chains,
try 12 pole angles (every 30deg), measure the displacement of that
limb's region centroid from the IK-muted reference, keep the best.
Then unmute all IK with the best angles and save.
Saves over rig/quezada_s09_rig.blend.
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

# region filter per chain (evaluated mesh, world coords)
REGIONS = {
    "joint-l-elbow": lambda co: co.x > 0.15 and 1.00 < co.z < 1.50,
    "joint-r-elbow": lambda co: co.x < -0.15 and 1.00 < co.z < 1.50,
    "joint-l-knee": lambda co: co.x > 0.05 and 0.10 < co.z < 0.95,
    "joint-r-knee": lambda co: co.x < -0.05 and 0.10 < co.z < 0.95,
}


def region_centroid(region_fn):
    deps = bpy.context.evaluated_depsgraph_get()
    ev = h.evaluated_get(deps)
    evme = ev.to_mesh()
    pts = [Vector(v.co) for v in evme.vertices if region_fn(Vector(v.co))]
    ev.to_mesh_clear()
    if not pts:
        return None
    return sum(pts, Vector((0, 0, 0))) / len(pts)


# mute all IK, get the references
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
ik_cons = {}
for pb in arm.pose.bones:
    for con in pb.constraints:
        if con.type == "IK":
            ik_cons[pb.name] = con
            con.mute = True
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
refs = {}
for bname, fn in REGIONS.items():
    refs[bname] = region_centroid(fn)
    print(f"S09SEARCH2 ref {bname}: "
          f"{tuple(round(c,4) for c in refs[bname])}", flush=True)

# search each chain independently
best_angles = {}
for bname, fn in REGIONS.items():
    con = ik_cons[bname]
    con.mute = False
    best = None
    for deg in range(0, 360, 30):
        con.pole_angle = math.radians(deg)
        bpy.context.view_layer.update()
        cur = region_centroid(fn)
        disp = (cur - refs[bname]).length if cur is not None else 999
        if best is None or disp < best[1]:
            best = (deg, disp)
    best_angles[bname] = best[0]
    print(f"S09SEARCH2 {bname}: BEST pole {best[0]}deg "
          f"(disp {best[1]*1000:.1f}mm)", flush=True)
    con.mute = True

# apply the best angles and unmute all
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
for bname, deg in best_angles.items():
    con = ik_cons[bname]
    con.pole_angle = math.radians(deg)
    con.mute = False
    print(f"S09SEARCH2 {bname}: pole set to {deg}deg, unmuted", flush=True)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()

# verify: whole-body rest-pose displacement vs the muted reference
# (re-mute, measure all regions, unmute, measure again)
for bname, fn in REGIONS.items():
    ik_cons[bname].mute = True
bpy.context.view_layer.update()
refs2 = {b: region_centroid(f) for b, f in REGIONS.items()}
for bname in REGIONS:
    ik_cons[bname].mute = False
bpy.context.view_layer.update()
for bname, fn in REGIONS.items():
    cur = region_centroid(fn)
    disp = (cur - refs2[bname]).length
    print(f"S09SEARCH2 VERIFY {bname}: rest-pose disp {disp*1000:.1f}mm",
          flush=True)

bpy.ops.wm.save_mainfile()
print("S09SEARCH2 SAVED rig/quezada_s09_rig.blend", flush=True)
