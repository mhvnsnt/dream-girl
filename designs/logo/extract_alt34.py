"""Extract DREAM GIRL wordmarks from the tops of the cow-print v2 and pinkfur v2
sheets as logo variants alt-3 and alt-4. Method = the alt-2 method (see
designs/logo/LOGO-ALT-2-NOTES.md): crop the measured wordmark zone, classify
background vs ink, speck-filter (ink survives only if >=2 of 8 neighbours are
ink), trim to ink bbox, pad 20px, save transparent PNG. Writes go DIRECTLY to
designs/logo/ (no /tmp intermediate — the disk wall killed the /tmp save last
time). Pure numpy/PIL only (system scipy is broken with numpy 2.5.4)."""
import numpy as np
from PIL import Image
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.join(BASE, "..")

def speck_filter(mask):
    """Keep an ink pixel only if >=2 of its 8 neighbours are ink."""
    m = mask.astype(np.uint8)
    padded = np.pad(m, 1, mode="constant")
    neigh = (
        padded[:-2, :-2] + padded[:-2, 1:-1] + padded[:-2, 2:]
        + padded[1:-1, :-2] + padded[1:-1, 2:]
        + padded[2:, :-2] + padded[2:, 1:-1] + padded[2:, 2:]
    )
    return (m == 1) & (neigh >= 2)

def trim_and_pad(mask, rgb, pad=20):
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    h, w = mask.shape
    y0p, y1p = max(0, y0 - pad), min(h, y1 + 1 + pad)
    x0p, x1p = max(0, x0 - pad), min(w, x1 + 1 + pad)
    out = np.zeros((y1p - y0p, x1p - x0p, 4), dtype=np.uint8)
    crop_mask = mask[y0p:y1p, x0p:x1p]
    crop_rgb = rgb[y0p:y1p, x0p:x1p]
    out[..., :3] = crop_rgb
    out[..., 3] = (crop_mask * 255).astype(np.uint8)
    return out, (x0, y0, x1, y1)

def check_composite(rgba, bg, path):
    img = Image.fromarray(rgba, "RGBA")
    canvas = Image.new("RGBA", img.size, bg + (255,))
    canvas.alpha_composite(img)
    canvas.convert("RGB").save(path)

# --- ALT-3: cow-print v2 wordmark ---
# Measured: ink y 8-143 in the 0-144 band; bbox x 267-1352. Working crop x 240-1380, y 0-144.
# Cow-print letters are BLACK OUTLINES with a fill ~ the bg pink, so the pink rule
# yields hollow outlines. Use distance-from-bg: alpha where dist from (255,212,231) > 20.
cow = np.array(Image.open(os.path.join(DESIGNS, "media-generation-akafuyu-outfit-cowprint-v2.webp")).convert("RGB"))
crop = cow[0:144, 240:1380]
bg_ref = np.array([255.0, 212.0, 231.0])
dist = np.sqrt(((crop.astype(np.float32) - bg_ref) ** 2).sum(axis=2))
ink = dist > 20
ink = speck_filter(ink)
rgba3, bbox3 = trim_and_pad(ink, crop)
out3 = os.path.join(BASE, "logo-alt-3-cowprint-wordmark.png")
Image.fromarray(rgba3, "RGBA").save(out3)
print("alt-3 saved", out3, rgba3.shape, "ink bbox in crop:", bbox3)
check_composite(rgba3, (17, 17, 17), os.path.join(BASE, "logo-alt-3-check-dark.jpg"))
check_composite(rgba3, (255, 214, 232), os.path.join(BASE, "logo-alt-3-check-pink.jpg"))

# --- ALT-4: pinkfur v2 wordmark ---
# Measured: ink y 17-170 in the 0-171 band; bbox x 150-1509. Working crop x 130-1530, y 0-171.
# Pinkfur letters are solid BLACK + saturated pink/red accents — the pink rule works.
pink = np.array(Image.open(os.path.join(DESIGNS, "media-generation-akafuyu-outfit-pinkfur-v2.webp")).convert("RGB"))
crop4 = pink[0:171, 130:1530]
r, g, b = crop4[..., 0].astype(int), crop4[..., 1].astype(int), crop4[..., 2].astype(int)
is_bg = (r > 200) & (g >= 140) & (g <= 235) & (b > 170)
ink4 = ~is_bg
ink4 = speck_filter(ink4)
rgba4, bbox4 = trim_and_pad(ink4, crop4)
out4 = os.path.join(BASE, "logo-alt-4-pinkfur-wordmark.png")
Image.fromarray(rgba4, "RGBA").save(out4)
print("alt-4 saved", out4, rgba4.shape, "ink bbox in crop:", bbox4)
check_composite(rgba4, (17, 17, 17), os.path.join(BASE, "logo-alt-4-check-dark.jpg"))
check_composite(rgba4, (255, 214, 232), os.path.join(BASE, "logo-alt-4-check-pink.jpg"))
print("done")
