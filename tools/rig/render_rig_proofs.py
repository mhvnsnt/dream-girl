#!/usr/bin/env python3
"""Proof renders for the Tammy 3D anime rig — done the way a SHOT would use it:
the rig .blend is LINKED into an empty scene (collection TAMMY_RIG) and made
editable with a library override, so every proof also proves linkability.

  <blender> -b --factory-startup -P tools/rig/render_rig_proofs.py -- \
      [--blend rig/tammy-3d/tammy_rig_v1.blend] [--out rig/tammy-3d/proofs] [--only turn,mouths,eyes,anim]

Outputs (small, JPG/MP4 only — no PNG sequences are kept):
  turnaround_8.jpg, mouth_chart.jpg, eye_chart.jpg, test_headturn_blink_mouths_24fps.mp4,
  compare_v4_sheet.jpg (built by make_proof_boards.py), check frames.
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
args = {"--blend": os.path.join(REPO, "rig/tammy-3d/tammy_rig_v1.blend"), "--out": os.path.join(REPO, "rig/tammy-3d/proofs"), "--only": "turn,mouths,eyes,anim"}
for i, a in enumerate(argv):
    if a in args:
        args[a] = argv[i + 1]
OUT = os.path.abspath(args["--out"])
ONLY = set(args["--only"].split(","))
os.makedirs(OUT, exist_ok=True)
TMP = tempfile.mkdtemp(prefix="tammyproof_")

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
with bpy.data.libraries.load(os.path.abspath(args["--blend"]), link=True) as (src, dst):
    dst.collections = ["TAMMY_RIG"]
lib_coll = dst.collections[0]
sc.collection.children.link(lib_coll)
ov = lib_coll.override_hierarchy_create(sc, bpy.context.view_layer, do_fully_editable=True)
if lib_coll.name in sc.collection.children:
    sc.collection.children.unlink(lib_coll)
RIG = [o for o in ov.all_objects if o.type == "ARMATURE"][0]
print("PROOF: linked + overridden", ov.name, "rig object:", RIG.name, "library:", RIG.override_library.reference.library.filepath)
B = json.loads(RIG["dg_build"])
FACE = B["face"]
P = RIG.pose.bones
M, F = P["CTRL_master"], P["CTRL_face"]

sc.render.engine = "BLENDER_EEVEE"
sc.view_settings.view_transform = "Standard"
sc.render.fps = 24
world = bpy.data.worlds.new("proof_bg")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.83, 0.62, 0.65, 1)   # sheet pink (flat)
sc.world = world
sc.eevee.taa_render_samples = 8
cam = bpy.data.objects.new("PROOF_cam", bpy.data.cameras.new("PROOF_cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.type = "ORTHO"
# the shot camera drives the angle-correct silhouette cheats
P["CTRL_view_aim"].constraints[0].target = cam


def place_cam(az_deg, target, ortho, dist=6.0):
    a = math.radians(az_deg)
    cam.location = (target[0] + dist * math.sin(a), target[1] - dist * math.cos(a), target[2])
    cam.rotation_euler = (math.pi / 2, 0, a)
    cam.data.ortho_scale = ortho


def render(path, rx, ry):
    sc.render.resolution_x, sc.render.resolution_y = rx, ry
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return path


def sheet(paths, cols, out, labels=None, quality=88):
    from PIL import Image, ImageDraw  # noqa: F401  (Blender's bundled python may lack PIL -> fallback below)
    ims = [Image.open(p).convert("RGB") for p in paths]
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (w * cols, (h + 30) * rows), (245, 232, 235))
    d = ImageDraw.Draw(S)
    for i, im in enumerate(ims):
        x, y = (i % cols) * w, (i // cols) * (h + 30)
        S.paste(im, (x, y))
        if labels:
            d.text((x + 8, y + h + 8), labels[i], fill=(40, 20, 30))
    S.save(out, quality=quality)
    return out


try:
    import PIL  # noqa: F401
    HAVE_PIL = True
except Exception:
    HAVE_PIL = False
    sys.path.append("/usr/lib/python3/dist-packages")
    sys.path.append("/usr/local/lib/python3.13/dist-packages")

body_c = (0.0, -0.05, 0.84)
head_c = (FACE["hc"][0], FACE["hc"][1], (FACE["z_crown"] + FACE["z_chin"]) / 2 - 0.01)
out_files = []
if "turn" in ONLY:
    paths, labels = [], []
    for k, az in enumerate(range(0, 360, 45)):
        place_cam(az, body_c, 1.95)
        bpy.context.view_layer.update()
        paths.append(render(os.path.join(TMP, "turn_%03d.png" % az), 420, 900))
        labels.append("%d deg" % az)
    out_files.append(sheet(paths, 8, os.path.join(OUT, "turnaround_8.jpg"), labels))
    paths2 = []
    for az in range(0, 360, 45):
        place_cam(az, head_c, 0.42)
        bpy.context.view_layer.update()
        paths2.append(render(os.path.join(TMP, "head_%03d.png" % az), 360, 360))
    out_files.append(sheet(paths2, 8, os.path.join(OUT, "turnaround_8_head.jpg"), labels))
if "mouths" in ONLY:
    place_cam(0, (head_c[0], head_c[1], FACE["z_chin"] + 0.035), 0.16)
    paths, labels = [], []
    for i, n in enumerate(B["mouths"]):
        F["mouth"] = i
        RIG.update_tag()
        bpy.context.view_layer.update()
        paths.append(render(os.path.join(TMP, "m_%d.png" % i), 300, 300))
        rh = [k for k, v in B["rhubarb"].items() if v == n]
        labels.append("%d %s  rhubarb:%s" % (i, n, ",".join(rh) or "-"))
    F["mouth"] = 0
    out_files.append(sheet(paths, 4, os.path.join(OUT, "mouth_chart.jpg"), labels))
if "eyes" in ONLY:
    place_cam(0, (head_c[0], head_c[1], FACE["z_eye"] + 0.005), 0.17)
    paths, labels = [], []
    for i, n in enumerate(B["eyes"]):
        F["eyes"] = i
        bpy.context.view_layer.update()
        paths.append(render(os.path.join(TMP, "e_%d.png" % i), 360, 240))
        labels.append("%d %s" % (i, n))
    F["eyes"] = 0
    for nm, loc in (("look L", (-0.012, 0, 0)), ("look R", (0.012, 0, 0)), ("look up", (0, 0.012, 0)), ("look down", (0, -0.012, 0))):
        P["CTRL_eye_look"].location = loc
        bpy.context.view_layer.update()
        paths.append(render(os.path.join(TMP, "e_%s.png" % nm.replace(" ", "")), 360, 240))
        labels.append("OPEN + pupils " + nm)
    P["CTRL_eye_look"].location = (0, 0, 0)
    for i, n in enumerate(B["brows"]):
        F["brows"] = i
        bpy.context.view_layer.update()
        paths.append(render(os.path.join(TMP, "b_%d.png" % i), 360, 240))
        labels.append("brows %d %s" % (i, n))
    F["brows"] = 0
    out_files.append(sheet(paths, 4, os.path.join(OUT, "eye_chart.jpg"), labels))

if "anim" in ONLY:
    # 4 s @ 24 fps, animated ON TWOS (a new drawing every 2 frames): head turn 3/4-left -> front -> 3/4-right,
    # a blink, and mouth swaps. Only the 48 unique drawings are rendered; ffmpeg holds each for 2 frames.
    place_cam(0, (head_c[0], head_c[1], head_c[2] - 0.08), 0.62)
    head = P["head"]
    neck = P["neck02"]
    head.rotation_mode = "XYZ"
    neck.rotation_mode = "XYZ"
    mouth_seq = {0: 0, 12: 1, 16: 2, 20: 4, 24: 0, 34: 6, 44: 3, 48: 0, 56: 5, 60: 1, 66: 0, 78: 6}
    eyes_seq = {0: 0, 30: 1, 32: 2, 36: 1, 38: 0, 70: 3, 84: 0}
    frames = list(range(1, 97, 2))
    timeline = []
    m_cur, e_cur = 0, 0
    for fr in frames:
        t = (fr - 1) / 95.0
        # ease: hold-move-hold (limited animation: key poses + few in-betweens)
        yaw = 35 * math.cos(math.pi * min(1.0, max(0.0, (t - 0.1) / 0.75)))
        for k in sorted(mouth_seq):
            if fr - 1 >= k:
                m_cur = mouth_seq[k]
        for k in sorted(eyes_seq):
            if fr - 1 >= k:
                e_cur = eyes_seq[k]
        head.rotation_euler = (0, 0, 0)
        neck.rotation_euler = (0, 0, 0)
        # head bone points up (+Y bone = world up): yaw about the bone's own Y axis
        head.rotation_euler = (0, math.radians(yaw * 0.6), 0)
        neck.rotation_euler = (0, math.radians(yaw * 0.4), 0)
        P["CTRL_eye_look"].location = (-0.006 * yaw / 35.0, 0, 0)
        F["mouth"], F["eyes"] = m_cur, e_cur
        bpy.context.view_layer.update()
        render(os.path.join(TMP, "a_%03d.png" % fr), 640, 640)
        timeline.append({"frame": fr, "hold": 2, "yaw_deg": round(yaw, 2), "mouth": B["mouths"][m_cur], "eyes": B["eyes"][e_cur]})
    mp4 = os.path.join(OUT, "test_headturn_blink_mouths_24fps.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "12", "-pattern_type", "glob", "-i", os.path.join(TMP, "a_*.png"),
                    "-r", "24", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", mp4], check=True)
    json.dump({"fps": 24, "on": "twos", "unique_drawings": len(frames), "frames": 96, "timeline": timeline},
              open(os.path.join(OUT, "test_headturn_timesheet.json"), "w"), indent=1)
    for fr in (9, 33, 59, 87):
        shutil.copy(os.path.join(TMP, "a_%03d.png" % fr), os.path.join(TMP, "chk_%03d.png" % fr))
    out_files.append(sheet([os.path.join(TMP, "chk_%03d.png" % f) for f in (9, 33, 59, 87)], 4, os.path.join(OUT, "test_check_frames.jpg"),
                           ["frame %d" % f for f in (9, 33, 59, 87)]))
    out_files.append(mp4)
shutil.rmtree(TMP, ignore_errors=True)
print("PROOF OUT:", out_files)
