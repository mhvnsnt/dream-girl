#!/usr/bin/env python3
"""Per-view silhouette check + V4 comparison boards for the Tammy 3D rig.

  <blender> -b --factory-startup -P tools/rig/make_proof_boards.py -- [--blend rig/tammy-3d/tammy_rig_v1.blend] [--out rig/tammy-3d/proofs]

1. ORTHO SILHOUETTE CHECK (ortho_silhouette_check.jpg + silhouette_iou.json): for FR / SD / BK
   the rig is rendered orthographically (transparent film) from the same side as the owner
   settei view, and the TAMMY_refs_ortho plane of that view is rendered alone with the same
   camera. Board per view: rig | sheet cutout | overlay (rig 50% over sheet) | diff
   (green = both, red = sheet only, blue = rig only) + IoU. Also per-part IoU for the FR parts.
2. compare_v4_sheet.jpg: the V4 sheet of record next to the rig's front / 3-4 / head front renders
   (needs render_rig_proofs.py outputs in --out).
Small JPGs only; temp renders are deleted.
"""
import json
import math
import os
import shutil
import sys
import tempfile

import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
args = {"--blend": os.path.join(REPO, "rig/tammy-3d/tammy_rig_v1.blend"), "--out": os.path.join(REPO, "rig/tammy-3d/proofs")}
for i, a in enumerate(argv):
    if a in args:
        args[a] = argv[i + 1]
OUT = os.path.abspath(args["--out"])
os.makedirs(OUT, exist_ok=True)
TMP = tempfile.mkdtemp(prefix="tammyboards_")
try:
    import PIL  # noqa: F401
except Exception:
    sys.path += ["/usr/lib/python3/dist-packages", "/usr/local/lib/python3.13/dist-packages"]
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

bpy.ops.wm.open_mainfile(filepath=os.path.abspath(args["--blend"]))
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 4
sc.render.film_transparent = True
sc.view_settings.view_transform = "Standard"
RIG = bpy.data.objects["TAMMY_rig"]
refc = bpy.data.collections["TAMMY_refs_ortho"]
refc.hide_render = False
refs = list(refc.objects)
rig_objs = [o for o in bpy.data.collections["TAMMY_RIG"].all_objects if o not in refs and o.type == "MESH" and not o.hide_render]
cam = bpy.data.objects.new("BOARD_cam", bpy.data.cameras.new("BOARD_cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.type = "ORTHO"
ztop = max(max((o.matrix_world @ __import__("mathutils").Vector(c)).z for c in o.bound_box) for o in rig_objs)
H = ztop + 0.06
cam.data.ortho_scale = H
CAMS = {"FR": ((0, -6, H / 2 - 0.03), (math.pi / 2, 0, 0)),
        "SD": ((-6, 0, H / 2 - 0.03), (math.pi / 2, 0, -math.pi / 2)),
        "BK": ((0, 6, H / 2 - 0.03), (math.pi / 2, 0, math.pi))}
RX, RY = 300, int(300 * 1.0)
if "CTRL_view_aim" in RIG.pose.bones and RIG.pose.bones["CTRL_view_aim"].constraints:
    RIG.pose.bones["CTRL_view_aim"].constraints[0].target = cam


def show(objs_on):
    for o in rig_objs + refs:
        o.hide_render = o not in objs_on
        o.hide_viewport = o not in objs_on


def render(name):
    sc.render.resolution_x, sc.render.resolution_y = RX, RY
    sc.render.filepath = os.path.join(TMP, name + ".png")
    bpy.ops.render.render(write_still=True)
    return Image.open(sc.render.filepath).convert("RGBA")


def iou(a, b):
    return float((a & b).sum()) / max(1, float((a | b).sum()))


res = {"note": "IoU of the orthographic rig silhouette vs the owner settei cutout scaled to the same height (hair top -> sole). 1.0 = identical outline.", "views": {}}
rows = []
for view, (loc, rot) in CAMS.items():
    full = bpy.data.objects.get("REF_%s_full" % view)
    if full is None:
        continue
    cam.location, cam.rotation_euler = loc, rot
    show(rig_objs)
    a = render("rig_" + view)
    show([full])
    b = render("ref_" + view)
    ma, mb = np.array(a)[..., 3] > 128, np.array(b)[..., 3] > 128
    v = {"iou": round(iou(ma, mb), 3)}
    diff = np.full(ma.shape + (3,), 255, np.uint8)
    diff[ma & mb] = (120, 200, 120)
    diff[mb & ~ma] = (220, 60, 60)
    diff[ma & ~mb] = (60, 90, 220)
    bgc = Image.new("RGBA", a.size, (238, 226, 228, 255))
    over = bgc.copy()
    over.alpha_composite(b)
    a50 = a.copy()
    a50.putalpha(a.getchannel("A").point(lambda x: x // 2))
    over.alpha_composite(a50)
    ra, rb = bgc.copy(), bgc.copy()
    ra.alpha_composite(a)
    rb.alpha_composite(b)
    if view == "FR":
        parts = {}
        for o in refs:
            if not o.name.startswith("REF_FR_") or o.name == "REF_FR_full":
                continue
            show([o])
            pm = np.array(render("p_" + o.name))[..., 3] > 128
            parts[o["dg_part"]] = round(float((pm & ma).sum()) / max(1, float(pm.sum())), 3)
        v["part_coverage_by_rig"] = parts
        v["part_note"] = "fraction of each cut sheet part's pixels covered by the rig silhouette (1.0 = the 3D part fills the 2D part)"
    res["views"][view] = v
    rows.append((view, [ra.convert("RGB"), rb.convert("RGB"), over.convert("RGB"), Image.fromarray(diff)], v["iou"]))

W = RX * 4
S = Image.new("RGB", (W, (RY + 24) * len(rows) + 30), (250, 246, 247))
d = ImageDraw.Draw(S)
d.text((8, 8), "ORTHO SILHOUETTE CHECK  rig | owner settei cutout | overlay | diff (green both, red sheet-only, blue rig-only)", fill=(30, 20, 30))
for r, (view, ims, sc_) in enumerate(rows):
    y = 30 + r * (RY + 24)
    for c, im in enumerate(ims):
        S.paste(im, (c * RX, y))
    d.text((8, y + RY + 4), "%s  IoU %.3f" % (view, sc_), fill=(30, 20, 30))
S.save(os.path.join(OUT, "ortho_silhouette_check.jpg"), quality=86)
json.dump(res, open(os.path.join(OUT, "silhouette_iou.json"), "w"), indent=1)
print("BOARDS: silhouette", json.dumps({k: v["iou"] for k, v in res["views"].items()}))

# ---- V4 comparison
v4p = os.path.join(REPO, "designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp")
turn = os.path.join(OUT, "turnaround_8.jpg")
headp = os.path.join(OUT, "turnaround_8_head.jpg")
if os.path.exists(turn) and os.path.exists(headp):
    v4 = Image.open(v4p).convert("RGB")
    hh = 900
    v4 = v4.resize((int(v4.width * hh / v4.height), hh))
    t = Image.open(turn).convert("RGB")
    cw = t.width // 8
    fr, tq = t.crop((0, 0, cw, t.height - 30)), t.crop((cw, 0, 2 * cw, t.height - 30))
    fr, tq = [i.resize((int(i.width * hh / i.height), hh)) for i in (fr, tq)]
    hd = Image.open(headp).convert("RGB")
    hw_ = hd.width // 8
    hf = hd.crop((0, 0, hw_, hd.height - 30))
    hf = hf.resize((int(hf.width * 440 / hf.height), 440))
    h3 = hd.crop((hw_, 0, 2 * hw_, hd.height - 30))
    h3 = h3.resize((int(h3.width * 440 / h3.height), 440))
    Wb = v4.width + fr.width + tq.width + max(hf.width, h3.width) + 30
    B = Image.new("RGB", (Wb, hh + 40), (250, 246, 247))
    x = 0
    for im, lab in ((v4, "V4 SHEET OF RECORD (owner)"), (fr, "RIG front (3D, toon)"), (tq, "RIG 3/4")):
        B.paste(im, (x, 40))
        ImageDraw.Draw(B).text((x + 6, 12), lab, fill=(30, 20, 30))
        x += im.width + 10
    B.paste(hf, (x, 40))
    B.paste(h3, (x, 40 + 450))
    ImageDraw.Draw(B).text((x + 6, 12), "RIG head front / 3-4", fill=(30, 20, 30))
    B.save(os.path.join(OUT, "compare_v4_sheet.jpg"), quality=86)
    print("BOARDS: compare_v4_sheet.jpg")
shutil.rmtree(TMP, ignore_errors=True)
