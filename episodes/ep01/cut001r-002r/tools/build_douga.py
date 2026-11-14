#!/usr/bin/env python3
"""Build all 132 transition drawings (TR-01..TR-132) into the repo prod tree.
Sources: Horde finals (keys + anchors) + PIL composites/blends/zooms/warps.
Every frame is a full-frame 896x512 PNG named TR-NNN_<layer>_<origin>.png.
Origin rule: pure Horde output = _ai; anything PIL-assembled/transformed
(composite, blend, zoom crop, warp, tint) = _ai-drawn (generated base +
hand-directed finish). The T-PHOTO still (approved V4 sheet crop) = _drawn.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

WORK = "/home/hatch/workspace/_cut001r-002r-production-20261114/work"
FINAL = os.path.join(WORK, "final")
REPO = "/home/hatch/workspace/_cut001r-002r-production-20261114/repo-worktree/episodes/ep01/cut001r-002r/prod/transition"
W, H = 896, 512

for L in ["T-BG", "T-HANDS", "T-PHOTO", "T-CHAR", "T-PAGE", "T-FX"]:
    os.makedirs(os.path.join(REPO, L), exist_ok=True)

def load(name):
    return Image.open(os.path.join(FINAL, name)).convert("RGB")

def blend(a, b, t):
    """Cross-dissolve between two frames (a at t=0, b at t=1)."""
    return Image.blend(a, b, t)

def zoom_crop(img, cx, cy, s):
    """Progressive camera zoom: crop a W/s x H/s window centred on (cx,cy),
    resize back to full frame. s=1 is the whole frame."""
    cw, ch = W / s, H / s
    x0 = int(max(0, min(W - cw, cx - cw / 2)))
    y0 = int(max(0, min(H - ch, cy - ch / 2)))
    return img.crop((x0, y0, int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)

def portrait_frame(img, cy_frac=0.30, scale=1.0):
    """Full-bleed landscape frame from a 512x640 portrait: scale to width
    896*scale, crop a 512-tall window centred on the face (cy_frac of height)."""
    w0, h0 = img.size
    nw = int(896 * scale)
    nh = int(h0 * nw / w0)
    big = img.resize((nw, nh), Image.LANCZOS)
    cy = int(nh * cy_frac)
    y0 = int(max(0, min(nh - H, cy - H // 2)))
    return big.crop((int((nw - W) / 2), y0, int((nw - W) / 2) + W, y0 + H))

def find_coeffs(target, source):
    matrix = []
    for p1, p2 in zip(target, source):
        matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.array(matrix, dtype=float)
    b = np.array(source, dtype=float).reshape(8)
    return np.array(np.linalg.solve(A, b)).reshape(8)

# ---------- load sources ----------
G1 = load("tr01_g1_tinted.png")          # diary closed, hand (tinted)
G2 = load("tr13_g2.png")                # diary open + photo (composite)
G3 = load("tr24_g3.png")                # G2 reframed tighter
G4 = load("tr31_g4_fin.png")                # Tammy eyes move (512x640)
G5 = load("tr36_g5_fin.png")                # head turns (512x640)
G7 = load("tr67_g7_fin.png")                # full colour (512x640)
G8 = load("tr79_g8_fin.png")                # at the edge (512x640)
G9 = load("tr93_g9.png")                # mirror room
G10 = load("tr101_g10_fin.png")             # Quezada arm rising
G11 = load("tr132_g11_fin.png")             # land frame
A4 = load("tr16_a4.png")                # open diary + photo, hands settle
V1 = load("tr55_v1.png")
V2 = load("tr60_v2.png")
V3 = load("tr70_v3.png")
V4 = load("tr76_v4.png")
V5 = load("tr82_v5.png")
Q1 = load("tr96_q1_fin.png")
Q2 = load("tr110_q2_fin.png")
Q3 = load("tr120_q3_fin.png")
PHOTO = Image.open(os.path.join(WORK, "refs/tammy-photo.png")).convert("RGB")

# full-bleed portrait frames (photo IS the frame)
F4 = portrait_frame(G4)
F5 = portrait_frame(G5)
F7 = portrait_frame(G7)
F8 = portrait_frame(G8)
FV1 = portrait_frame(V1)
FV2 = portrait_frame(V2)
FV3 = portrait_frame(V3)
FV4 = portrait_frame(V4)
FV5 = portrait_frame(V5)

# ---------- G6: diary frame, page lifting, G5 photo inside ----------
def build_g6():
    base = G2.copy()
    # 1. swap the photo to G5 (same slot + perspective as G2's photo)
    bw = 14
    ph = G5.resize((375, 460), Image.LANCZOS)
    framed = Image.new("RGB", (375 + 2 * bw, 460 + 2 * bw), (250, 250, 246))
    framed.paste(ph, (bw, bw))
    quad = [(85, 175), (292, 132), (318, 442), (92, 458)]
    w, h = framed.size
    coeffs = find_coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)])
    placed = framed.transform(base.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    msrc = Image.new("L", (w, h), 255)
    mask = msrc.transform(base.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    base.paste(placed, (0, 0), mask)
    # 2. lift the right page: warp its quad so the bottom-right corner rises
    # right-page quad in G2 frame coords (measured from the full-size read)
    src_q = [(322, 118), (638, 58), (662, 442), (328, 468)]
    tgt_q = [(322, 118), (638, 58), (585, 335), (330, 442)]
    # shadow where the page lifts off: soft dark polygon under the lifted corner
    sh = Image.new("L", base.size, 0)
    d = ImageDraw.Draw(sh)
    d.polygon([(330, 468), (662, 442), (585, 335), (330, 442)], fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    shadow = Image.new("RGB", base.size, (96, 66, 40))
    base.paste(shadow, (0, 0), sh)
    # warp the page region
    x0, y0, x1, y1 = 310, 45, 675, 480
    region = base.crop((x0, y0, x1, y1))
    rq = [(x - x0, y - y0) for (x, y) in src_q]
    tq = [(x - x0, y - y0) for (x, y) in tgt_q]
    c2 = find_coeffs(tq, rq)
    warped = region.transform(region.size, Image.PERSPECTIVE, c2, Image.BICUBIC)
    m2 = Image.new("L", region.size, 0)
    ImageDraw.Draw(m2).polygon(tq, fill=255)
    base.paste(warped, (x0, y0), m2)
    return base

G6 = build_g6()
G6.save(os.path.join(FINAL, "tr52_g6.png"))
print("G6 built")

# ---------- frame assignment ----------
# (tr_number, image, layer, origin)
frames = {}
def put(n, img, layer, origin):
    frames[n] = (img, layer, origin)

# T1 — diary establish (twos)
put(1, G1, "T-HANDS", "ai-drawn")                    # G1 tinted
for k in range(2, 13):
    put(k, blend(G1, G2, k / 12.0), "T-HANDS", "ai-drawn")   # cover opens (dissolve)
put(13, G2, "T-PHOTO", "ai-drawn")                   # diary open, photo revealed
put(14, blend(G2, A4, 0.5), "T-PHOTO", "ai-drawn")
put(15, blend(G2, A4, 0.85), "T-PHOTO", "ai-drawn")
put(16, A4, "T-PHOTO", "ai")
for k in range(17, 24):
    put(k, blend(A4, G3, (k - 16) / 7.0), "T-PHOTO", "ai-drawn")
put(24, G3, "T-PHOTO", "ai-drawn")                   # last still beat

# T2 — zoom begins (ones). Photo centre in G3 frame ~ (150, 280).
for k in range(25, 31):
    s = 1.0 + (k - 24) * 0.16                        # 1.16 -> 1.96
    put(k, zoom_crop(G3, 150, 280, s), "T-PHOTO", "ai-drawn")
put(31, F4, "T-CHAR", "ai")                          # G4 full-bleed: eyes move
for k in range(32, 36):
    put(k, blend(F4, F5, (k - 31) / 4.0), "T-CHAR", "ai-drawn")
put(36, F5, "T-CHAR", "ai")                          # G5 full-bleed: head turns
for k in range(37, 49):
    s = 1.0 + (k - 36) * 0.055                       # 1.05 -> 1.66 into the face
    put(k, zoom_crop(F5, 448, 300, s), "T-CHAR", "ai-drawn")

# T3 — coming alive (1,1,2 at 48fps)
for k in range(49, 52):
    put(k, blend(F5, FV1, (k - 48) / 3.0), "T-CHAR", "ai-drawn")
put(52, G6, "T-PAGE", "ai-drawn")                    # page begins to lift
put(53, blend(G6, FV1, 0.55), "T-CHAR", "ai-drawn")  # push back into the photo
put(54, blend(G6, FV1, 0.85), "T-CHAR", "ai-drawn")
put(55, FV1, "T-CHAR", "ai")                         # breathes
for k in range(56, 60):
    put(k, blend(FV1, FV2, (k - 55) / 4.0), "T-CHAR", "ai-drawn")
put(60, FV2, "T-CHAR", "ai")
for k in range(61, 67):
    put(k, blend(FV2, F7, (k - 60) / 6.0), "T-CHAR", "ai-drawn")
put(67, F7, "T-CHAR", "ai")                          # full colour, tier V4
for k in range(68, 70):
    put(k, blend(F7, FV3, (k - 67) / 2.0), "T-CHAR", "ai-drawn")
put(70, FV3, "T-CHAR", "ai")
for k in range(71, 76):
    put(k, blend(FV3, FV4, (k - 70) / 5.0), "T-CHAR", "ai-drawn")
put(76, FV4, "T-CHAR", "ai")
for k in range(77, 79):
    put(k, blend(FV4, F8, (k - 76) / 2.0), "T-CHAR", "ai-drawn")
put(79, F8, "T-CHAR", "ai")                          # at the edge of the photograph
for k in range(80, 82):
    put(k, blend(F8, FV5, (k - 79) / 2.0), "T-CHAR", "ai-drawn")
put(82, FV5, "T-CHAR", "ai")
put(83, blend(FV5, G9, 0.35), "T-PAGE", "ai-drawn")  # page turn begins
put(84, blend(FV5, G9, 0.7), "T-PAGE", "ai-drawn")

# T4 — page turn + land (ones at 48fps)
for k in range(85, 93):
    # diagonal wipe: outgoing frame scales up + slides off as the room comes in
    t = (k - 84) / 8.0
    out = zoom_crop(FV5, 448, 300, 1.0 + t * 0.5)
    put(k, blend(out, G9, t), "T-PAGE", "ai-drawn")
put(93, G9, "T-BG", "ai")                            # page gone, mirror room
for k in range(94, 101):
    put(k, blend(G9, G10, (k - 93) / 7.0), "T-BG", "ai-drawn")
put(101, G10, "T-CHAR", "ai")                        # Quezada at the mirror
for k in range(102, 110):
    put(k, blend(G10, Q1, (k - 101) / 8.0), "T-CHAR", "ai-drawn")
put(110, Q1, "T-CHAR", "ai")
for k in range(111, 120):
    put(k, blend(Q1, Q2, (k - 110) / 9.0), "T-CHAR", "ai-drawn")
put(120, Q2, "T-CHAR", "ai")
for k in range(121, 128):
    put(k, blend(Q2, Q3, (k - 120) / 7.0), "T-CHAR", "ai-drawn")
put(128, Q3, "T-CHAR", "ai")
for k in range(129, 132):
    put(k, blend(Q3, G11, (k - 128) / 3.0), "T-CHAR", "ai-drawn")
put(132, G11, "T-CHAR", "ai")                        # land frame

assert len(frames) == 132, f"frame count {len(frames)}"
assert sorted(frames) == list(range(1, 133)), "frame numbers not 1..132"

for n in range(1, 133):
    img, layer, origin = frames[n]
    name = f"TR-{n:03d}_{layer}_{origin}.png"
    img.save(os.path.join(REPO, layer, name))

# plates (held, not counted in the 132)
Image.open(os.path.join(FINAL, "tr01_g1_tinted.png")).convert("RGB").save(
    os.path.join(REPO, "T-BG", "T-BG_diary-desk-plate_ai-drawn.png"))
PHOTO.save(os.path.join(REPO, "T-PHOTO", "T-PHOTO_tammy-001R-end-pose_still_drawn.png"))
print("132 frames written to", REPO)
from collections import Counter
print(Counter(layer for _, layer, _ in frames.values()))
print(Counter(origin for _, _, origin in frames.values()))
