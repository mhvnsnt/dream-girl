#!/usr/bin/env python3
"""Cut Harmony puppet pieces from FreakyT sheets (flat-pink bg -> real alpha).
v2: inner-panel crop (excludes frame), speckle-killed bbox via MinFilter,
per-sheet key threshold, fractions MEASURED from grid overlays (own-eyes).
"""
import json, math, os
from PIL import Image, ImageFilter

BG = (253, 221, 228)
PANEL_FRONT = (38, 148, 488, 1252)  # inside the frame lines

def key_alpha(im, thr):
    px = im.load(); w, h = im.size
    a = Image.new("L", (w, h), 0); ap = a.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            d = math.sqrt((r - BG[0]) ** 2 + (g - BG[1]) ** 2 + (b - BG[2]) ** 2)
            ap[x, y] = 0 if d < thr else 255
    return a

def fig_bbox(mask):
    # erode 2px to kill speckles / frame remnants, then bbox, pad 4px
    er = mask.filter(ImageFilter.MinFilter(5))
    bb = er.getbbox()
    x0, y0, x1, y1 = bb
    return (max(0, x0 - 4), max(0, y0 - 4), min(mask.size[0], x1 + 4), min(mask.size[1], y1 + 4))

def cut(rgba, fbox, spec, outdir):
    name, (fx0, fy0, fx1, fy1) = spec
    x0, y0, x1, y1 = fbox
    px0 = int(x0 + fx0 * (x1 - x0)); py0 = int(y0 + fy0 * (y1 - y0))
    px1 = int(x0 + fx1 * (x1 - x0)); py1 = int(y0 + fy1 * (y1 - y0))
    piece = rgba.crop((px0, py0, px1, py1))
    path = f"{outdir}/{name}.png"
    piece.save(path)
    hist = piece.split()[3].histogram()
    n0, n255 = hist[0], hist[255]
    n_mid = sum(hist[1:255]); tot = piece.size[0] * piece.size[1]
    print(f"{name}: {piece.size}px alpha0={n0} ({100*n0/tot:.0f}%) "
          f"alpha255={n255} ({100*n255/tot:.0f}%) mid={n_mid} mode={piece.mode}")
    return {"file": path, "size": list(piece.size), "alpha0": n0, "alpha255": n255,
            "alpha_mid": n_mid, "box_frac": [fx0, fy0, fx1, fy1], "box_px": [px0, py0, px1, py1]}

# fractions measured from grid overlays (panel-relative == figure-relative)
SPECS = {
 "everyday": [
   ("hair_front",   (0.16, 0.00, 0.84, 0.40)),
   ("head_face",    (0.28, 0.02, 0.72, 0.23)),
   ("torso_polo",   (0.19, 0.22, 0.81, 0.47)),
   ("arm_upper_L",  (0.00, 0.24, 0.23, 0.42)),
   ("forearm_L",    (0.00, 0.40, 0.22, 0.51)),
   ("hand_L",       (0.00, 0.48, 0.20, 0.57)),
   ("arm_upper_R",  (0.77, 0.24, 1.00, 0.42)),
   ("forearm_R",    (0.78, 0.40, 1.00, 0.51)),
   ("hand_R",       (0.80, 0.48, 1.00, 0.57)),
   ("belt_buckle",  (0.15, 0.42, 0.85, 0.50)),
   ("leg_L_jeans",  (0.16, 0.46, 0.50, 0.85)),
   ("leg_R_jeans",  (0.50, 0.46, 0.84, 0.85)),
   ("boot_L",       (0.16, 0.81, 0.50, 0.97)),
   ("boot_R",       (0.50, 0.81, 0.84, 0.97)),
 ],
 "relaxed": [
   ("tee_oversized", (0.16, 0.22, 0.84, 0.54)),
   ("shorts_sweat",  (0.15, 0.50, 0.85, 0.69)),
   ("leg_skin_L",    (0.20, 0.67, 0.42, 0.82)),
   ("leg_skin_R",    (0.58, 0.67, 0.80, 0.82)),
   ("sock_L",        (0.16, 0.79, 0.36, 0.96)),
   ("sock_R",        (0.62, 0.79, 0.84, 0.96)),
 ],
}
THR = {"everyday": 22.0, "relaxed": 16.0}

def run(sheet, group, outdir):
    im = Image.open(sheet).convert("RGB")
    panel = im.crop(PANEL_FRONT)
    mask = key_alpha(panel, THR[group])
    # bg-residual diagnostic: top-left corner 40x40 should be ~all bg
    corner = mask.crop((0, 0, 40, 40)).histogram()
    print(f"{group}: bg-corner opaque px = {corner[255]} / 1600")
    fb = fig_bbox(mask)
    print(f"{group}: panel {panel.size}, figure bbox px {fb}")
    rgba = panel.convert("RGBA")
    rgba.putalpha(mask.filter(ImageFilter.GaussianBlur(1)))
    res = [cut(rgba, fb, s, outdir) for s in SPECS[group]]
    return res

if __name__ == "__main__":
    os.makedirs("pieces/everyday", exist_ok=True)
    os.makedirs("pieces/relaxed", exist_ok=True)
    manifest = {}
    manifest["everyday"] = run("sheets/freakyt-sheet-v1-turnaround.webp", "everyday", "pieces/everyday")
    manifest["relaxed"] = run("sheets/freakyt-outfit-relaxed-home-v1.webp", "relaxed", "pieces/relaxed")
    json.dump(manifest, open("pieces/cut-report.json", "w"), indent=1)
    print("wrote pieces/cut-report.json")
