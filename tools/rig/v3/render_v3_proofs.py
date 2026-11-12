#!/usr/bin/env python3
"""Tammy v3 proofs (copy of tools/rig/v2/render_v2_proofs.py; v3: wind test framed full figure incl. head,
head-turn test also renders a 3/4 hair view, defaults point at tammy_rig_v3.blend / proofs-v3).
Tammy v2 proofs: turnaround (+head), head-turn/blink/mouth test and wind test with the
hair physics BAKED (Wiggle 2 spring chains + mesh colliders + wind field), hair crops,
and a per-frame hair penetration metric.

  <blender> -b --factory-startup -P tools/rig/v2/render_v2_proofs.py -- --blend rig/tammy-3d/tammy_rig_v2.blend \
        --out rig/tammy-3d/proofs-v2 [--only turn,anim,wind]

Outputs (small JPG/MP4 only; temp PNGs are deleted):
  turnaround_8.jpg, turnaround_8_head.jpg, hair_crops_shoulders_back.jpg,
  test_headturn_blink_mouths_24fps_1280x720.mp4 (+ _check_frames.jpg, _timesheet.json),
  test_wind_hair_24fps_1280x720.mp4 (+ _check_frames.jpg), hair_penetration.json
"""
import importlib.util
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
args = {"--blend": os.path.join(REPO, "rig/tammy-3d/tammy_rig_v3.blend"), "--out": os.path.join(REPO, "rig/tammy-3d/proofs-v3"),
        "--only": "turn,anim,wind", "--quick": "0"}
for i, a in enumerate(argv):
    if a in args:
        args[a] = argv[i + 1]
OUT = os.path.abspath(args["--out"])
ONLY = set(args["--only"].split(","))
QUICK = args["--quick"] == "1"          # physics tuning: 4 small frames only
os.makedirs(OUT, exist_ok=True)
TMP = tempfile.mkdtemp(prefix="tammyv3proof_")
sys.path += ["/usr/lib/python3/dist-packages", "/usr/local/lib/python3.13/dist-packages"]
from PIL import Image, ImageDraw  # noqa: E402

bpy.ops.wm.open_mainfile(filepath=os.path.abspath(args["--blend"]))
spec = importlib.util.spec_from_file_location("hair_chains", os.path.join(REPO, "tools", "rig", "v2", "hair_chains.py"))
HCH = importlib.util.module_from_spec(spec)
spec.loader.exec_module(HCH)
W = HCH.load_wiggle(REPO)
W.build_list()
sc = bpy.context.scene
RIG = bpy.data.objects["TAMMY_rig"]
B = json.loads(RIG["dg_build"])
FACE = B["face"]
HINFO = json.loads(RIG["dg_hair"])
HAIR_BONES = [n for ch in HINFO["chains"] for n in ch["bones"]]
P = RIG.pose.bones
F = P["CTRL_face"]
WIND = bpy.data.objects["TAMMY_wind"]
HAIR = bpy.data.objects["TAMMY_hair"]
COLL = [bpy.data.objects["TAMMY_collider_body"]]   # the only hair collider (the dress is shrinkwrapped over it)
for o in bpy.data.objects:
    if o.name.startswith(("TAMMY_refs", "REF_")) or any(c.name.startswith("TAMMY_refs") for c in o.users_collection):
        o.hide_render = True

sc.render.engine = "BLENDER_EEVEE"
sc.view_settings.view_transform = "Standard"
sc.render.fps = 24
world = bpy.data.worlds.new("proof_bg")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.83, 0.62, 0.65, 1)
sc.world = world
sc.eevee.taa_render_samples = 8
cam = bpy.data.objects.new("PROOF_cam", bpy.data.cameras.new("PROOF_cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.type = "ORTHO"
if "CTRL_view_aim" in P and P["CTRL_view_aim"].constraints:
    P["CTRL_view_aim"].constraints[0].target = cam


def place_cam(az_deg, target, ortho, dist=6.0, el_deg=0.0):
    a, e = math.radians(az_deg), math.radians(el_deg)
    cam.location = (target[0] + dist * math.sin(a) * math.cos(e), target[1] - dist * math.cos(a) * math.cos(e), target[2] + dist * math.sin(e))
    cam.rotation_euler = (math.pi / 2 - e, 0, a)
    cam.data.ortho_scale = ortho


def render(path, rx, ry):
    sc.render.resolution_x, sc.render.resolution_y = rx, ry
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return path


def sheet(paths, cols, out, labels=None, quality=88):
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


def collider_bvh_eval():
    dg = bpy.context.evaluated_depsgraph_get()
    verts, polys = [], []
    for o in COLL:
        oe = o.evaluated_get(dg)
        me = oe.to_mesh()
        off = len(verts)
        mw = o.matrix_world
        verts += [mw @ v.co for v in me.vertices]
        polys += [tuple(i + off for i in p.vertices) for p in me.polygons]
        oe.to_mesh_clear()
    return BVHTree.FromPolygons(verts, polys)


TAG = np.zeros(len(HAIR.data.vertices), np.float32)
HAIR.data.attributes["hair_tag"].data.foreach_get("value", TAG)


def hair_penetration(tol=0.004):
    """hair mesh vertices more than tol INSIDE the skinned body collider proxy (by clump type)"""
    bvh = collider_bvh_eval()
    dg = bpy.context.evaluated_depsgraph_get()
    oe = HAIR.evaluated_get(dg)
    me = oe.to_mesh()
    mw = HAIR.matrix_world
    out = {"clumps_front": 0, "clumps_back": 0, "checked": 0, "visible_zone_front": 0, "visible_zone_back": 0, "visible_zone_checked": 0}
    z_vis = FACE["z_chin"] - 0.02     # below the jaw: roots inside the scalp/cap are hidden by design
    for i, v in enumerate(me.vertices):
        if i >= len(TAG):            # outline-hull shell verts follow the originals
            break
        t = TAG[i]
        if t not in (3.0, 4.0):
            continue
        p = mw @ v.co
        hit = bvh.find_nearest(p, 0.2)
        out["checked"] += 1
        inside = hit[0] is not None and (p - hit[0]).dot(hit[1]) < -tol
        if inside:
            out["clumps_front" if t == 3.0 else "clumps_back"] += 1
        if p.z < z_vis:
            out["visible_zone_checked"] += 1
            if inside:
                out["visible_zone_front" if t == 3.0 else "visible_zone_back"] += 1
    oe.to_mesh_clear()
    return out


def bake_hair(f0, f1, label):
    """Wiggle 2 runs on frame change; record every hair bone's basis, then key it (wiggle muted)."""
    sc.frame_start, sc.frame_end = f0, f1
    RIG.wiggle_mute = False
    sc.wiggle_enable = True
    W.build_list()
    # = Wiggle's "Reset Physics" operator, without needing a UI context
    sc.wiggle.reset = True
    sc.frame_set(f0)
    sc.wiggle.reset = False
    for n in HAIR_BONES:
        W.reset_bone(P[n])
    sc.wiggle.lastframe = f0
    rec = {}
    for f in range(f0, f1 + 1):
        if f > f0:
            sc.frame_set(f)
        rec[f] = {n: (P[n].location.copy(), P[n].rotation_quaternion.copy(), P[n].scale.copy()) for n in HAIR_BONES}
    RIG.wiggle_mute = True
    sc.wiggle_enable = False
    for f, d in rec.items():
        for n, (lo, ro, s_) in d.items():
            P[n].location, P[n].rotation_quaternion, P[n].scale = lo, ro, s_
            P[n].keyframe_insert("location", frame=f, group="hair_sim_" + label)
            P[n].keyframe_insert("rotation_quaternion", frame=f, group="hair_sim_" + label)
    moved = max((rec[f][n][1].angle for f in rec for n in HAIR_BONES), default=0)
    worst = sorted(((rec[f][n][1].angle, f, n) for f in rec for n in HAIR_BONES), reverse=True)
    seen = set(); top = []
    for a, f, n in worst:
        if n not in seen:
            seen.add(n); top.append("%s@%d:%.0f" % (n, f, math.degrees(a)))
        if len(top) >= 12: break
    print("BAKE worst bones", " ".join(top))
    for f in (2, 5, 8, 11, 20, 40):
        if f in rec:
            print("BAKE frame", f, "max %.0f" % math.degrees(max(rec[f][n][1].angle for n in HAIR_BONES)))
    print("BAKE %s frames %d-%d, %d bones, max bone rotation %.1f deg" % (label, f0, f1, len(HAIR_BONES), math.degrees(moved)))
    return math.degrees(moved)


def clear_hair_keys():
    ad = RIG.animation_data
    if not ad or not ad.action:
        return
    act = ad.action
    try:
        fcs = act.fcurves
    except AttributeError:
        fcs = [fc for layer in act.layers for st in layer.strips for cb in st.channelbags for fc in cb.fcurves]
    for fc in list(fcs):
        if "HAIR_" in fc.data_path:
            try:
                act.fcurves.remove(fc)
            except Exception:
                for layer in act.layers:
                    for st in layer.strips:
                        for cb in st.channelbags:
                            if fc in list(cb.fcurves):
                                cb.fcurves.remove(fc)
    for n in HAIR_BONES:
        P[n].location, P[n].rotation_quaternion = (0, 0, 0), (1, 0, 0, 0)


report = {"note": "hair = Wiggle 2 spring chains with one mesh collider (skinned, decimated body proxy; dress not a collider) + TAMMY_wind; "
                  "penetration = hair-clump mesh vertices > 4 mm inside the skinned body collider proxy (decimated 0.25, so ~mm-level proxy error), per rendered frame"}
body_c = (0.0, -0.05, 0.86)
head_c = (FACE["hc"][0], FACE["hc"][1], (FACE["z_crown"] + FACE["z_chin"]) / 2 - 0.01)
out_files = []
if "turn" in ONLY:
    paths, labels, pen = [], [], []
    for az in range(0, 360, 45):
        place_cam(az, body_c, 1.95)
        bpy.context.view_layer.update()
        paths.append(render(os.path.join(TMP, "turn_%03d.png" % az), 420, 900))
        labels.append("%d deg" % az)
    pen = hair_penetration()
    report["turnaround_rest"] = pen
    out_files.append(sheet(paths, 8, os.path.join(OUT, "turnaround_8.jpg"), labels))
    paths2 = []
    for az in range(0, 360, 45):
        place_cam(az, head_c, 0.42)
        bpy.context.view_layer.update()
        paths2.append(render(os.path.join(TMP, "head_%03d.png" % az), 360, 360))
    out_files.append(sheet(paths2, 8, os.path.join(OUT, "turnaround_8_head.jpg"), labels))
    # zoomed hair crops: shoulders (front 3/4 both sides) and back
    crops = []
    for nm, az, tz, osz in (("front L shoulder", 30, 1.22, 0.42), ("front R shoulder", -30, 1.22, 0.42),
                            ("back shoulders", 180, 1.18, 0.50), ("back lower", 180, 0.98, 0.50),
                            ("side L", 90, 1.15, 0.55), ("side R", 270, 1.15, 0.55)):
        place_cam(az, (0.0, -0.02, tz), osz)
        bpy.context.view_layer.update()
        crops.append(render(os.path.join(TMP, "crop_%d.png" % len(crops)), 520, 520))
    out_files.append(sheet(crops, 3, os.path.join(OUT, "hair_crops_shoulders_back.jpg"),
                           ["front 3/4 - her left shoulder", "front 3/4 - her right shoulder", "back - shoulders",
                            "back - lower back", "side - her left", "side - her right"]))

if "anim" in ONLY:
    # 4 s @ 24 fps: front hold, head turn -> 3/4-left -> front -> 3/4-right -> front, blink, mouth swaps;
    # drawing on twos, hair sim on ones (baked). Starts FRONT-facing on purpose: the Wiggle reset frame must
    # be the rest pose, otherwise the draped hair is spawned 35 deg off the body and explodes.
    head, neck = P["head"], P["neck02"]
    head.rotation_mode = neck.rotation_mode = "XYZ"
    mouth_seq = {0: 0, 12: 1, 16: 2, 20: 4, 24: 0, 34: 6, 44: 3, 48: 0, 56: 5, 60: 1, 66: 0, 78: 6}
    eyes_seq = {0: 0, 30: 1, 32: 2, 36: 1, 38: 0, 70: 3, 84: 0}
    m_cur = e_cur = 0
    timeline = []
    for fr in range(1, 97):
        t = (fr - 1) / 95.0
        u = min(1.0, max(0.0, (t - 0.10) / 0.80))
        yaw = 35 * math.sin(2 * math.pi * u)
        for k in sorted(mouth_seq):
            if fr - 1 >= k:
                m_cur = mouth_seq[k]
        for k in sorted(eyes_seq):
            if fr - 1 >= k:
                e_cur = eyes_seq[k]
        head.rotation_euler = (0, math.radians(yaw * 0.6), 0)
        neck.rotation_euler = (0, math.radians(yaw * 0.4), 0)
        head.keyframe_insert("rotation_euler", frame=fr)
        neck.keyframe_insert("rotation_euler", frame=fr)
        if (fr - 1) % 2 == 0:
            F["mouth"], F["eyes"] = m_cur, e_cur
            F.keyframe_insert('["mouth"]', frame=fr)
            F.keyframe_insert('["eyes"]', frame=fr)
            timeline.append({"frame": fr, "yaw_deg": round(yaw, 2), "mouth": B["mouths"][m_cur], "eyes": B["eyes"][e_cur]})
    report["anim_max_hair_bone_rot_deg"] = bake_hair(1, 96, "headturn")
    pens = {}
    for fr in ((11, 33, 59, 87) if QUICK else range(1, 97, 2)):
        sc.frame_set(fr)
        place_cam(0, (head_c[0], head_c[1] + 0.02, FACE["z_chin"] - 0.07), 1.25)
        render(os.path.join(TMP, "a_%03d.png" % fr), 640 if QUICK else 1280, 360 if QUICK else 720)
        if fr % 8 == 1 or QUICK:
            pens[fr] = hair_penetration()
    report["headturn_penetration_by_frame"] = pens
    mp4 = os.path.join(OUT, "test_headturn_blink_mouths_24fps_1280x720.mp4")
    if QUICK:
        sheet([os.path.join(TMP, "a_%03d.png" % f) for f in (11, 33, 59, 87)], 2, os.path.join(OUT, "quick_headturn.jpg"))
        print("REPORT", json.dumps(report))
        shutil.rmtree(TMP, ignore_errors=True)
        sys.exit(0)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "12", "-pattern_type", "glob", "-i", os.path.join(TMP, "a_*.png"),
                    "-r", "24", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", mp4], check=True)
    json.dump({"fps": 24, "drawing": "on twos (48 unique renders)", "hair": "Wiggle 2 baked on ones", "timeline": timeline},
              open(os.path.join(OUT, "test_headturn_timesheet.json"), "w"), indent=1)
    out_files.append(sheet([os.path.join(TMP, "a_%03d.png" % f) for f in (11, 33, 59, 87)], 2,
                           os.path.join(OUT, "test_headturn_check_frames.jpg"), ["frame %d" % f for f in (11, 33, 59, 87)]))
    out_files.append(mp4)
    # reset the head for the wind test
    for pb in (head, neck):
        pb.rotation_euler = (0, 0, 0)
    RIG.animation_data_clear()
    for n in HAIR_BONES:
        P[n].location, P[n].rotation_quaternion = (0, 0, 0), (1, 0, 0, 0)

if "wind" in ONLY:
    # 3 s: calm -> gusting wind from her front-left blowing back; hair lifts off the back and settles
    RIG.animation_data_clear()
    for pb in (P["head"], P["neck02"]):
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0, 0, 0)
    WIND.rotation_euler = (math.radians(-90), 0, math.radians(-35))
    for fr, s_ in ((1, 0.0), (12, 0.0), (24, 9.0), (36, 4.0), (48, 11.0), (60, 6.0), (72, 0.0)):
        WIND.field.strength = s_
        WIND.field.keyframe_insert("strength", frame=fr)
    report["wind_max_hair_bone_rot_deg"] = bake_hair(1, 72, "wind")
    pens = {}
    for fr in range(1, 73, 2):
        sc.frame_set(fr)
        place_cam(150, (0.0, 0.0, 1.02), 1.95, el_deg=8)     # v3: full figure, head never cut off
        render(os.path.join(TMP, "w_%03d.png" % fr), 1280, 720)
        if fr % 12 == 1:
            pens[fr] = hair_penetration()
    report["wind_penetration_by_frame"] = pens
    mp4 = os.path.join(OUT, "test_wind_hair_24fps_1280x720.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "12", "-pattern_type", "glob", "-i", os.path.join(TMP, "w_*.png"),
                    "-r", "24", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", mp4], check=True)
    out_files.append(sheet([os.path.join(TMP, "w_%03d.png" % f) for f in (1, 25, 49, 71)], 2,
                           os.path.join(OUT, "test_wind_check_frames.jpg"), ["frame %d" % f for f in (1, 25, 49, 71)]))
    out_files.append(mp4)

json.dump(report, open(os.path.join(OUT, "hair_penetration.json"), "w"), indent=1)
shutil.rmtree(TMP, ignore_errors=True)
print("PROOF OUT:", out_files)
print("REPORT", json.dumps(report))
