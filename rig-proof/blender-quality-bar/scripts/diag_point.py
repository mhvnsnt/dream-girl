import bpy
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath="tammy_proof_clip.blend")
sc = bpy.context.scene
arm = bpy.data.objects["TAMMY_rig"]
cam = bpy.data.objects.get("PROOF_cam")
print("CAMERA:", tuple(round(v, 3) for v in cam.location) if cam else None)

def ev(frame):
    sc.frame_set(frame)
    dg = bpy.context.evaluated_depsgraph_get()
    a = arm.evaluated_get(dg)
    def w(bone):
        pb = a.pose.bones[bone]
        return (pb.head, pb.tail)  # head/tail are already world-space on evaluated pose bones? verify via matrix
    # use matrix translation for head, and head+ Y-axis for tail direction
    out = {}
    for b in ["IK_hand.R", "finger2-1.R", "finger2-2.R", "finger2-3.R",
              "lowerarm02.R", "upperarm02.R", "head"]:
        pb = a.pose.bones[b]
        m = pb.matrix  # world matrix
        head = m.translation
        # tail = head + Y column * length (bone Y axis points head->tail)
        tail = head + Vector((m[0][1], m[1][1], m[2][1])) * pb.length
        out[b] = (Vector(head), Vector(tail))
    return out

for f in (72, 96, 168):
    o = ev(f)
    wrist = o["IK_hand.R"][0]
    tip = o["finger2-3.R"][1]
    d = tip - wrist
    el = o["lowerarm02.R"][0]  # elbow = lowerarm head
    sh = o["upperarm02.R"][0]  # shoulder = upperarm head
    print(f"f{f}: wrist={tuple(round(v,3) for v in wrist)} "
          f"index_tip={tuple(round(v,3) for v in tip)} "
          f"point_dir={tuple(round(v,3) for v in d.normalized())} "
          f"|point|={d.length:.3f} elbow={tuple(round(v,3) for v in el)} "
          f"elbow_dir_from_shoulder={tuple(round(v,3) for v in (el-sh).normalized())}")
