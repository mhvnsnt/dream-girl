#!/usr/bin/env python3
"""2D cut-out rig (Harmony / Animate style) from the cut sheet parts.

  <blender> -b --factory-startup -P tools/rig/build_cutout_rig_2d.py -- [--char tammy] [--view FR] [--proof]

Reads rig/parts/<char>/<view>/parts.json (tools/rig/cut_sheet_parts.py) and builds
rig/<char>-2d-cutout/<char>_cutout_<view>_v1.blend:
  * armature CUT_<CHAR>_<VIEW>: one bone per part, bone HEAD = the part's pivot from the
    manifest (shoulder, elbow, wrist, hip, knee, ankle, neck, head), hierarchy = the manifest
    parents (root > torso > neck > head > hair, torso > upperarm > lowerarm > hand,
    torso > pelvis > thigh > shin > foot) - the Harmony/Animate peg hierarchy.
  * one image plane per part (Emission + alpha, Closest), parented to its bone, stacked in
    depth by the manifest z order (camera looks +Y; lower z = further back).
    The overlap padding baked into the parts hides the joint seams when a bone rotates.
  * everything in collection <CHAR>_CUTOUT_<VIEW> with a root bone -> linkable into a shot like
    the 3D rig (link the collection, make library override).
--proof writes rig/<char>-2d-cutout/proofs/cutout_pose_check.jpg (rest | posed) - small JPG.
"""
import json
import math
import os
import shutil
import sys
import tempfile

import bpy
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
A = {"--char": "tammy", "--view": "FR"}
for i, a in enumerate(argv):
    if a in A:
        A[a] = argv[i + 1]
PROOF = "--proof" in argv
CH, VIEW = A["--char"], A["--view"]
PDIR = os.path.join(REPO, "rig", "parts", CH, VIEW)
man = json.load(open(os.path.join(PDIR, "parts.json")))
ODIR = os.path.join(REPO, "rig", "%s-2d-cutout" % CH)
os.makedirs(ODIR, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
fb = man["full"]["bbox_sheet_px"]
S = 1.60 / float(fb[3] - fb[1])          # staging scale: figure (hair top -> sole) = 1.60 m (NOT canon height)
CX = (fb[0] + fb[2]) / 2.0


def w(px, py, depth=0.0):
    """sheet px -> world: x right, z up, y = depth (camera at -Y)"""
    return Vector(((px - CX) * S, depth, (fb[3] - py) * S))


coll = bpy.data.collections.new("%s_CUTOUT_%s" % (CH.upper(), VIEW))
sc.collection.children.link(coll)
arm_d = bpy.data.armatures.new("CUT_%s_%s_data" % (CH.upper(), VIEW))
arm = bpy.data.objects.new("CUT_%s_%s" % (CH.upper(), VIEW), arm_d)
coll.objects.link(arm)
bpy.context.view_layer.objects.active = arm
arm.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
eb = arm_d.edit_bones
root = eb.new("root")
root.head, root.tail = Vector((0, 0, 0)), Vector((0, 0, 0.15))
parts = {p["name"]: p for p in man["parts"]}
children = {}
for p in man["parts"]:
    children.setdefault(p["parent"], []).append(p["name"])
for p in man["parts"]:
    b = eb.new("P_" + p["name"])
    h = w(*p["pivot_sheet_px"])
    kids = [k for k in children.get(p["name"], []) if not k.startswith("hair")]
    if kids:
        t = w(*parts[kids[0]]["pivot_sheet_px"])
    else:   # leaf: point from the pivot to the far end of the part's bbox
        bb = p["bbox_sheet_px"]
        far = max([(bb[0], bb[1]), (bb[2], bb[1]), (bb[0], bb[3]), (bb[2], bb[3]), ((bb[0] + bb[2]) / 2, bb[3]), ((bb[0] + bb[2]) / 2, bb[1])],
                  key=lambda c: (Vector(c) - Vector(p["pivot_sheet_px"])).length)
        t = w(*far)
    if (t - h).length < 0.02:
        t = h + Vector((0, 0, 0.05))
    b.head, b.tail = h, t
for p in man["parts"]:
    par = p["parent"]
    eb["P_" + p["name"]].parent = eb["P_" + par] if ("P_" + par) in eb else eb["root"]
bpy.ops.object.mode_set(mode="OBJECT")


def mat(name, image):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image, tx.interpolation = image, "Closest"
    em, tr, mx, out = (nt.nodes.new(t) for t in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial"))
    nt.links.new(tx.outputs["Color"], em.inputs["Color"])
    nt.links.new(tx.outputs["Alpha"], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    m.surface_render_method = "BLENDED"
    return m


for p in man["parts"]:
    bb = p["bbox_sheet_px"]
    img = bpy.data.images.load(os.path.join(PDIR, p["file"]))
    depth = -0.001 * p["z"]                       # higher z = closer to the camera at -Y
    c00, c11 = w(bb[0], bb[3], depth), w(bb[2], bb[1], depth)
    me = bpy.data.meshes.new("PART_" + p["name"])
    me.from_pydata([(c00.x, depth, c00.z), (c11.x, depth, c00.z), (c11.x, depth, c11.z), (c00.x, depth, c11.z)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    me.materials.append(mat("MAT_" + p["name"], img))
    o = bpy.data.objects.new("PART_" + p["name"], me)
    coll.objects.link(o)
    bn = arm_d.bones["P_" + p["name"]]
    o.parent, o.parent_type, o.parent_bone = arm, "BONE", bn.name
    o.matrix_parent_inverse = (arm.matrix_world @ bn.matrix_local @ Matrix.Translation((0, bn.length, 0))).inverted()
    o["dg_pivot_sheet_px"] = p["pivot_sheet_px"]
arm.show_in_front = True
arm["dg_cutout"] = json.dumps({"char": CH, "view": VIEW, "m_per_px": S, "source": man["source_sheet"], "source_sha256": man["source_sha256"]})
sc.render.engine = "BLENDER_EEVEE"
sc.view_settings.view_transform = "Standard"
sc.render.fps = 24
bpy.context.preferences.filepaths.save_version = 0   # no .blend1 backups in the repo
bpy.ops.file.pack_all()
OUT = os.path.join(ODIR, "%s_cutout_%s_v1.blend" % (CH, VIEW))
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
print("CUTOUT: SAVED", OUT, "%.1f MB" % (os.path.getsize(OUT) / 1e6), "bones", len(arm_d.bones), "parts", len(man["parts"]))

if PROOF:
    try:
        import PIL  # noqa: F401
    except Exception:
        sys.path += ["/usr/lib/python3/dist-packages", "/usr/local/lib/python3.13/dist-packages"]
    from PIL import Image, ImageDraw
    tmp = tempfile.mkdtemp(prefix="cutproof_")
    bpy.ops.wm.open_mainfile(filepath=OUT)          # prove the SAVED file, not the build session
    sc = bpy.context.scene
    arm = bpy.data.objects["CUT_%s_%s" % (CH.upper(), VIEW)]
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type, cam.data.ortho_scale = "ORTHO", 1.9
    cam.location, cam.rotation_euler = (0, -5, 0.82), (math.pi / 2, 0, 0)
    world = bpy.data.worlds.new("bg")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.86, 0.80, 0.80, 1)
    sc.world = world
    sc.eevee.taa_render_samples = 4
    sc.render.resolution_x, sc.render.resolution_y = 420, 520
    P = arm.pose.bones
    for pb in P:
        pb.rotation_mode = "XYZ"

    def shot(name):
        sc.render.filepath = os.path.join(tmp, name + ".png")
        bpy.ops.render.render(write_still=True)
        return Image.open(sc.render.filepath).convert("RGB")
    a = shot("rest")
    # a pose: wave with her left arm, tilt head, bend her right elbow, step - rotations about the
    # camera axis (bone-local axes differ per bone, so rotate in armature space)
    def rot(bone, deg):
        """2D rotation about the camera axis (world Y), expressed in the bone's own rest frame:
        every bone in a cut-out rig turns in the picture plane, so parent + child compose cleanly."""
        pb = P[bone]
        ax = pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, 1, 0))
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = __import__("mathutils").Quaternion(ax, math.radians(deg))
    for b_, d_ in (("P_upperarm_L", -95), ("P_lowerarm_L", -35), ("P_hand_L", -10), ("P_lowerarm_R", 40), ("P_head", 8), ("P_thigh_L", -12), ("P_shin_L", 18), ("P_torso", -3)):
        if b_ in P:
            rot(b_, d_)
    bpy.context.view_layer.update()
    b = shot("pose")
    B = Image.new("RGB", (a.width * 2, a.height + 26), (250, 246, 247))
    B.paste(a, (0, 26))
    B.paste(b, (a.width, 26))
    d = ImageDraw.Draw(B)
    d.text((6, 6), "2D CUTOUT %s %s  rest (parts re-assembled at pivots)" % (CH.upper(), VIEW), fill=(30, 20, 30))
    d.text((a.width + 6, 6), "posed: L arm up, R elbow, head tilt, L leg step", fill=(30, 20, 30))
    os.makedirs(os.path.join(ODIR, "proofs"), exist_ok=True)
    B.save(os.path.join(ODIR, "proofs", "cutout_pose_check.jpg"), quality=88)
    shutil.rmtree(tmp, ignore_errors=True)
    print("CUTOUT: proof", os.path.join(ODIR, "proofs", "cutout_pose_check.jpg"))
