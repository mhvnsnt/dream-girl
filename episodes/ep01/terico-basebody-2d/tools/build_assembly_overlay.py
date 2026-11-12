#!/usr/bin/env python3
"""Terico 2D lane — B5 assembly check + B4 2D overlay (PIL, no Blender).

1. Composites the v1 puppet FRONT pieces per pieces_manifest.json offsets
   (draw order: body, limbs, head base, fade, beard, eyes, mouth) onto a
   transparent 772x1701 canvas and diffs vs DG_TERICO_FRONT_FULLFIGURE.
2. Draws the Grease-Pencil-style overlay on the composite: frame border,
   center cross, 90% safe area, joint markers computed from piece offsets,
   piece bounding boxes + labels. Writes placement table JSON.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

PUPPET = "/home/hatch/workspace/dream-girl/episodes/ep01/terico-puppet/pieces"
WORK = "/home/hatch/workspace/_cast-basebodies-20261112/terico-2d"
OUT = os.path.join(WORK, "assembly")
os.makedirs(OUT, exist_ok=True)

man = json.load(open("/home/hatch/workspace/dream-girl/episodes/ep01/terico-puppet/pieces_manifest.json"))
pieces = man["pieces"]

ORDER = [
    "DG_TERICO_FRONT_BODYCOMP",
    "DG_TERICO_FRONT_ARM_UPPER_L", "DG_TERICO_FRONT_ARM_FORE_L", "DG_TERICO_FRONT_HAND_L",
    "DG_TERICO_FRONT_ARM_UPPER_R", "DG_TERICO_FRONT_ARM_FORE_R", "DG_TERICO_FRONT_HAND_R",
    "DG_TERICO_FRONT_THIGH_L", "DG_TERICO_FRONT_SHIN_L", "DG_TERICO_FRONT_FOOT_L",
    "DG_TERICO_FRONT_THIGH_R", "DG_TERICO_FRONT_SHIN_R", "DG_TERICO_FRONT_FOOT_R",
    "DG_TERICO_FRONT_HEADCOMP", "DG_TERICO_FRONT_FADE",
    "DG_TERICO_FRONT_EYES_OPEN", "DG_TERICO_FRONT_MOUTH_REST",
    "DG_TERICO_FRONT_BEARD",  # beard LAST: mouth window punched, mouth shows through
]

W, H = 772, 1701
canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for name in ORDER:
    info = pieces[name]
    im = Image.open(os.path.join(PUPPET, "front", info["file"])).convert("RGBA")
    x, y = info["offset_in_full"]
    canvas.alpha_composite(im, (x, y))

full = Image.open(os.path.join(PUPPET, "front", "DG_TERICO_FRONT_FULLFIGURE.png")).convert("RGBA")

# --- diff vs FULLFIGURE: alpha overlap + mean RGB diff on jointly-solid pixels
import numpy as np
a = np.asarray(canvas).astype(int)
b = np.asarray(full).astype(int)
sa = a[..., 3] > 128
sb = b[..., 3] > 128
inter = (sa & sb).sum()
union = (sa | sb).sum()
overlap = inter / union if union else 0.0
rgb_diff = np.abs(a[..., :3] - b[..., :3])[sa & sb].mean() if inter else float("nan")
print(f"ALPHA_OVERLAP={overlap:.4f} JOINT_SOLID_PX={inter} MEAN_RGB_DIFF={rgb_diff:.2f}")
print(f"composite solid px={sa.sum()} fullfigure solid px={sb.sum()}")

canvas.save(os.path.join(OUT, "terico-front-assembly-composite-v1.png"))

# --- overlay: border, center cross, safe area, joints, piece boxes
ov = canvas.copy()
pink = Image.new("RGBA", (W, H), (243, 184, 205, 255))
pink.alpha_composite(ov)
d = ImageDraw.Draw(pink)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
except Exception:
    font = ImageFont.load_default(); small = font

# frame border + safe area 90% + center cross
d.rectangle([0, 0, W - 1, H - 1], outline=(255, 0, 0), width=4)
mx, my = int(W * 0.05), int(H * 0.05)
d.rectangle([mx, my, W - 1 - mx, H - 1 - my], outline=(255, 0, 0), width=2)
d.line([(W // 2, 0), (W // 2, H)], fill=(255, 0, 0), width=2)
d.line([(0, H // 2), (W, H // 2)], fill=(255, 0, 0), width=2)

# joints computed from manifest offsets + piece dims (FULLFIGURE space)
def off(name):
    x, y = pieces[name]["offset_in_full"]; w, h = pieces[name]["px"]
    return x, y, w, h
joints = {
    "NECK": (408, 232),
    "SHOULDER_L": (280, 295), "SHOULDER_R": (545, 295),
    "ELBOW_L": (130, 650), "ELBOW_R": (665, 630),
    "WRIST_L": (75, 970), "WRIST_R": (650, 925),
    "HIP_L": (280, 940), "HIP_R": (560, 940),
    "KNEE_L": (285, 1330), "KNEE_R": (530, 1312),
    "ANKLE_L": (265, 1447), "ANKLE_R": (555, 1432),
    "EYE_L": (353, 130), "EYE_R": (412, 130),
    "MOUTH": (380, 178),
}
for label, (x, y) in joints.items():
    r = 9
    d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 0, 0), width=3)
    d.line([(x - r - 6, y), (x + r + 6, y)], fill=(255, 0, 0), width=2)
    d.line([(x, y - r - 6), (x, y + r + 6)], fill=(255, 0, 0), width=2)
    d.text((x + 12, y - 8), label, fill=(200, 0, 0), font=small)

# piece bounding boxes (body pieces only, labelled)
for name in ["DG_TERICO_FRONT_BODYCOMP", "DG_TERICO_FRONT_HEADCOMP",
             "DG_TERICO_FRONT_ARM_UPPER_L", "DG_TERICO_FRONT_ARM_FORE_L",
             "DG_TERICO_FRONT_ARM_UPPER_R", "DG_TERICO_FRONT_ARM_FORE_R",
             "DG_TERICO_FRONT_THIGH_L", "DG_TERICO_FRONT_THIGH_R",
             "DG_TERICO_FRONT_SHIN_L", "DG_TERICO_FRONT_SHIN_R",
             "DG_TERICO_FRONT_FOOT_L", "DG_TERICO_FRONT_FOOT_R"]:
    x, y, w, h = off(name)
    d.rectangle([x, y, x + w, y + h], outline=(0, 120, 255), width=2)
    d.text((x + 3, y + 3), name.replace("DG_TERICO_FRONT_", ""), fill=(0, 80, 200), font=small)

pink.save(os.path.join(OUT, "terico-front-overlay-v1.png"))

placement = {
    "space": "FULLFIGURE 772x1701 (v1 puppet front, manifest offset_in_full)",
    "draw_order": ORDER,
    "joints": joints,
    "piece_boxes": {n: {"offset": pieces[n]["offset_in_full"], "px": pieces[n]["px"]}
                    for n in ORDER},
    "assembly_diff": {"alpha_overlap": round(float(overlap), 4),
                      "joint_solid_px": int(inter),
                      "mean_rgb_diff": round(float(rgb_diff), 2)},
    "notes": [
        "Beard composited LAST: its mouth window is punched, mouth shows through.",
        "EYE anchors in this space: EYES_OPEN offset (323,109) 119x41; pair centre (382,130).",
        "Grid-measured v3 anchors (cutout-terico.png 772x1899 space) are DIFFERENT coords: eyes (412,422)/(562,422), mouth REST (510,532) — do not mix spaces.",
        "HAND_R is a 161x23 flat strip at (570,912): right hand edge-on at the side in this pose.",
    ],
}
json.dump(placement, open(os.path.join(OUT, "terico-front-placement-v1.json"), "w"), indent=1)
print("WROTE", os.path.join(OUT, "terico-front-assembly-composite-v1.png"))
print("WROTE", os.path.join(OUT, "terico-front-overlay-v1.png"))
print("WROTE", os.path.join(OUT, "terico-front-placement-v1.json"))
