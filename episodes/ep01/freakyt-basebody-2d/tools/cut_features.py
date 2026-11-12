#!/usr/bin/env python3
"""Cut feature swap pieces v2 -- DETECTION-based boxes (v1 fractions missed:
eyes too high, brows = pure hair, O/U/grillz/F mouths caught the nose).
- Eyes: dark-pixel clusters (pupil/liner/lashes) in neutral panel.
- Nose: dark mark in central band of neutral panel.
- Mouths: lip-color mask (R-G>45, R-B>35) per lip-sync panel, largest cluster.
Brows dropped: in this style brows are thin strokes under the bangs; the eye
pieces include the brow line. Marked UNUSED in the manifest."""
import json, math, os
from PIL import Image, ImageFilter, ImageDraw

BG = (253, 221, 228)

def load_panel(sheet, crop):
    return Image.open(sheet).convert("RGB").crop(crop)

def key_mask(im, thr=22.0):
    px = im.load(); w, h = im.size
    a = Image.new("L", (w, h), 0); ap = a.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            d = math.sqrt((r - BG[0]) ** 2 + (g - BG[1]) ** 2 + (b - BG[2]) ** 2)
            ap[x, y] = 0 if d < thr else 255
    return a

def bbox_of(mask, pad, W, H):
    bb = mask.getbbox()
    if not bb:
        return None
    x0, y0, x1, y1 = bb
    return (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))

def save_piece(rgba, box, name, outdir):
    piece = rgba.crop(box)
    path = f"{outdir}/{name}.png"
    piece.save(path)
    hist = piece.split()[3].histogram()
    print(f"{name}: box={box} size={piece.size} alpha255={hist[255]} ({100*hist[255]/ (piece.size[0]*piece.size[1]):.0f}%)")
    return {"file": path, "size": list(piece.size), "alpha255": hist[255], "box_px": list(box)}

if __name__ == "__main__":
    os.makedirs("pieces/features", exist_ok=True)
    for f in os.listdir("pieces/features"):
        os.remove(os.path.join("pieces/features", f))
    out = {}
    # --- neutral face panel (expression sheet top-middle) ---
    panel = load_panel("sheets/freakyt-expression-sheet-v1.webp", (668, 152, 1252, 568))
    W, H = panel.size
    px = panel.load()
    # dark mask: pupils/liner/lashes
    dark = Image.new("L", (W, H), 0); dp = dark.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            dp[x, y] = 255 if (r + g + b) < 260 and y > int(H * 0.22) and y < int(H * 0.62) else 0
    # split left/right at panel mid-x
    left = dark.crop((0, 0, W // 2, H)); right = dark.crop((W // 2, 0, W, H))
    lb = bbox_of(left, 12, W // 2, H); rb = bbox_of(right, 12, W // 2, H)
    mask = key_mask(panel)
    rgba = panel.convert("RGBA"); rgba.putalpha(mask.filter(ImageFilter.GaussianBlur(1)))
    print("eye_L dark bbox:", lb, "eye_R dark bbox:", rb)
    out["eye_L"] = save_piece(rgba, lb, "eye_L", "pieces/features")
    rb2 = (rb[0] + W // 2, rb[1], rb[2] + W // 2, rb[3])
    out["eye_R"] = save_piece(rgba, rb2, "eye_R", "pieces/features")
    # nose: dark mark, TIGHT central band (v1 band caught the lash line)
    nose_m = Image.new("L", (W, H), 0); np_ = nose_m.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            in_band = int(W * 0.44) < x < int(W * 0.56) and int(H * 0.48) < y < int(H * 0.62)
            np_[x, y] = 255 if (r + g + b) < 300 and in_band else 0
    nb = bbox_of(nose_m, 14, W, H)
    print("nose dark bbox:", nb)
    out["nose"] = save_piece(rgba, nb, "nose", "pieces/features")
    # --- mouths: lip-color mask per panel ---
    cols = [(38, 482), (508, 952), (978, 1422), (1448, 1882)]
    rows = [(148, 568), (622, 1042)]
    mouths = [("mouth_closed", 0, 0), ("mouth_A", 1, 0), ("mouth_E", 2, 0), ("mouth_I", 3, 0),
              ("mouth_O", 0, 1), ("mouth_U", 1, 1), ("mouth_grillz", 2, 1), ("mouth_F", 3, 1)]
    for name, c, r in mouths:
        x0, x1 = cols[c]; y0, y1 = rows[r]
        p = load_panel("sheets/freakyt-lipsync-sheet-v1.webp", (x0 + 8, y0 + 8, x1 - 8, y1 - 8))
        W2, H2 = p.size; pp = p.load()
        lm = Image.new("L", (W2, H2), 0); lp = lm.load()
        for y in range(H2):
            for x in range(W2):
                rr, gg, bb = pp[x, y]
                # lips are pink/red: G-B near 0 or negative. Skin is warm tan:
                # G-B ~ +30, so it is EXCLUDED (v1 rule matched skin too).
                # Pink HAIR also matches the lip rule, so restrict to the
                # central face band (hair frames the panel edges).
                lip = (rr - gg > 50 and (gg - bb) < 12 and rr > 100
                       and y > int(H2 * 0.45)
                       and int(W2 * 0.25) < x < int(W2 * 0.75))
                lp[x, y] = 255 if lip else 0
        mb = bbox_of(lm, 12, W2, H2)
        m2 = key_mask(p)
        r2 = p.convert("RGBA"); r2.putalpha(m2.filter(ImageFilter.GaussianBlur(1)))
        print(name, "lip bbox:", mb)
        out[name] = save_piece(r2, mb, name, "pieces/features")
    json.dump(out, open("pieces/features-report.json", "w"), indent=1)
    # contact sheet
    names = list(out.keys())
    cell = 220; cols_n = 5
    rows_n = (len(names) + cols_n - 1) // cols_n
    sheet = Image.new("RGB", (cols_n * cell, rows_n * (cell + 24)), (253, 221, 228))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names):
        p = Image.open(out[n]["file"]); p.thumbnail((cell - 10, cell - 10))
        x = (i % cols_n) * cell + (cell - p.size[0]) // 2
        y = (i // cols_n) * (cell + 24) + (cell - p.size[1]) // 2
        sheet.paste(p, (x, y), p)
        d.text(((i % cols_n) * cell + 8, (i // cols_n) * (cell + 24) + cell), n, fill=(120, 20, 40))
    sheet.save("pieces/features-contact-sheet.png")
    print("saved pieces/features-contact-sheet.png", sheet.size)
