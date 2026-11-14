"""DIAG-FINGER — which rotation axis curls the fingers? (no render, no save)
For finger3 (middle): rest tip-to-wrist distance, then with -0.6 rad on
ALL 3 segments about X, about Y, about Z. Curling folds the tip toward the
palm, so the tip-to-wrist distance SHRINKS most on the true curl axis.
Spread/twist axes barely change the distance.
"""
import bpy
from mathutils import Vector

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones

def tip_wrist_dist():
    bpy.context.view_layer.update()
    tip = Vector(pb["finger3-3.R"].tail)
    wrist = Vector(pb["wrist.R"].head)
    return (tip - wrist).length, tuple(round(v, 3) for v in tip)

bpy.context.scene.frame_set(1)
d0, tip0 = tip_wrist_dist()
print(f"REST tip-wrist dist={d0:.4f} tip={tip0}", flush=True)
for axis in (0, 1, 2):
    for seg in (1, 2, 3):
        b = pb[f"finger3-{seg}.R"]
        b.rotation_mode = "XYZ"
        e = [0.0, 0.0, 0.0]
        e[axis] = -0.6
        b.rotation_euler = e
    d, tip = tip_wrist_dist()
    print(f"AXIS {'XYZ'[axis]} -0.6 all segs: tip-wrist dist={d:.4f} (delta {d-d0:+.4f}) tip={tip}", flush=True)
    for seg in (1, 2, 3):
        pb[f"finger3-{seg}.R"].rotation_euler = (0.0, 0.0, 0.0)
    bpy.context.view_layer.update()
print("DIAG-FINGER DONE", flush=True)
