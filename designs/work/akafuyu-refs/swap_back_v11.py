"""Swap the MID-THIGH-mini-dress standalone back view (v11 attempt 1) into the
pinkfur v10 sheet, saving v11. Same method as swap_back_v10.py, plus a measured
skin-tint step: the standalone's bare thighs are drawn near-white, while the
sheet's other figures have warm skin, so near-white thigh pixels are tinted
toward the skin tone measured from the v10 FRONT figure's thigh (source: the
sheet itself, not invented). Pure numpy/PIL only (system scipy is broken)."""
import numpy as np
from PIL import Image

DESIGNS = "/home/hatch/workspace/dream-girl-fresh/designs"
NEW = f"{DESIGNS}/work/akafuyu-refs/media-generation-akafuyu-pinkfur-backview-v11-0-97c5e166-c8e1-434d-83e9-73412e51808e.webp"

v10 = np.array(Image.open(f"{DESIGNS}/media-generation-akafuyu-outfit-pinkfur-v10.webp").convert("RGB"))
H, W, _ = v10.shape
BG = np.array([255.0, 210.0, 230.0])
diff = np.abs(v10.astype(float) - BG).max(axis=2)
mask = diff > 30

bar_top = None
for y in range(1100, H):
    if mask[y].sum() > 1500:
        bar_top = y
        break
print("bottom bar top edge y =", bar_top)

front = mask[200:bar_top, 500:820]
fy, _ = np.where(front)
boot_bottom = fy.max() + 200
print("FRONT boot bottom y =", boot_bottom)

back = mask[200:bar_top, 1500:1920]
by, bx = np.where(back)
bx0, bx1 = bx.min() + 1500, bx.max() + 1500
by0, by1 = by.min() + 200, by.max() + 200
print("OLD back figure bbox: x", bx0, "-", bx1, " y", by0, "-", by1)
slot_cx = (bx0 + bx1) // 2
slot_h = boot_bottom - by0
print("slot center x =", slot_cx, " slot height =", slot_h)

# skin tone from the v10 FRONT figure's bare thigh (box on the thigh, skin-like px)
skin_box = v10[720:900, 620:790].reshape(-1, 3).astype(int)
skin_px = skin_box[(skin_box[:, 0] > 170) & (skin_box[:, 0] - skin_box[:, 1] > 5) & (skin_box[:, 0] - skin_box[:, 1] < 70) & (skin_box[:, 1] - skin_box[:, 2] > -10) & (skin_box[:, 1] - skin_box[:, 2] < 50)]
print("FRONT thigh skin px:", len(skin_px))
skin = skin_px.mean(axis=0) if len(skin_px) else np.array([235.0, 205.0, 185.0])
print("skin mean RGB:", tuple(np.round(skin).astype(int)))

# standalone back view v11 attempt 1: trim to its figure bbox
nv = np.array(Image.open(NEW).convert("RGB"))
bg2 = np.array([255.0, 209.0, 232.0])
diff2 = np.abs(nv.astype(float) - bg2).max(axis=2)
mask2 = diff2 > 30
ny, nx = np.where(mask2)
nx0, nx1, ny0, ny1 = nx.min(), nx.max(), ny.min(), ny.max()
print("NEW figure bbox in its image: x", nx0, "-", nx1, " y", ny0, "-", ny1)
fig = nv[ny0:ny1 + 1, nx0:nx1 + 1].copy()
fig_mask = mask2[ny0:ny1 + 1, nx0:nx1 + 1]
fh, fw = fig.shape[:2]
print("figure aspect:", round(fw / fh, 3), " slot aspect:", round((bx1 - bx0) / slot_h, 3))

cx0, cx1 = fw // 3, 2 * fw // 3
central = fig[:, cx0:cx1]
black = (central.astype(int).max(axis=2) < 100)
# dress hem: last row with a SOLID black dress band in the central band,
# scanning only the top 60% of the figure (the black boots live in the
# bottom 15%). The dress is solid black across most of the band; leg
# hatching is only a few px per row, so require >30% of the band black.
hem_rel = None
band_w = cx1 - cx0
for y in range(int(fh * 0.6) - 1, -1, -1):
    if black[y].sum() > 0.3 * band_w:
        hem_rel = y
        break
print("dress hem row in figure:", hem_rel)
# leg warmer top: first row below the hem where the dark fraction stays
# above 0.10 for 150 consecutive rows. The ribbed warmers sustain it; the
# buttock fold under the hem is only ~40 rows wide and the skin below it
# drops to ~0.02 for hundreds of rows, so a 150-row sustained test does not
# trip on the fold. (A 50-row rolling mean trips on the fold; a 3-row test
# trips on it too; the boot-based estimate trips on the figure's partial
# bottom-edge rows.)
darkfrac = (central.astype(int).max(axis=2) < 150).mean(axis=1)
warm_top = None
for y in range(hem_rel + 20, fh - 150):
    if (darkfrac[y:y + 150] > 0.10).all():
        warm_top = y
        break
print("leg warmer top row in figure:", warm_top)

# tint near-white thigh pixels (hem..warmer top) toward the measured skin tone,
# preserving shading via luminance
if warm_top is not None and warm_top > hem_rel:
    band = fig[hem_rel:warm_top]
    band_mask = fig_mask[hem_rel:warm_top]
    lum = band.astype(float).mean(axis=2, keepdims=True)
    near_white = (band.min(axis=2) > 180) & band_mask
    tinted = (skin.reshape(1, 1, 3) * (lum / 255.0)).clip(0, 255)
    band[near_white] = tinted[near_white]
    fig[hem_rel:warm_top] = band
    print("tinted thigh px:", int(near_white.sum()))

# measure the new figure's dominant coat + hair colors (for the notes)
up = fig[:fh // 2].reshape(-1, 3).astype(int)
tan = up[(up[:, 0] > 150) & (up[:, 0] - up[:, 1] > 20) & (up[:, 0] - up[:, 1] < 80) & (up[:, 1] - up[:, 2] > 20)]
if len(tan):
    print("NEW coat tan mean RGB:", tuple(np.round(tan.mean(axis=0)).astype(int)), " px:", len(tan))
pink = up[(up[:, 0] > 180) & (up[:, 1] < 120) & (up[:, 2] < 160) & (up[:, 0] - up[:, 1] > 80)]
if len(pink):
    print("NEW hair pink mean RGB:", tuple(np.round(pink.mean(axis=0)).astype(int)), " px:", len(pink))

scale = slot_h / fh
new_w = int(round(fw * scale))
new_h = slot_h
print("scale", round(scale, 3), "-> new size", new_w, "x", new_h)

fig_img = Image.fromarray(fig).resize((new_w, new_h), Image.LANCZOS)
fig_r = np.array(fig_img)
fig_m = np.array(Image.fromarray((fig_mask * 255).astype(np.uint8)).resize((new_w, new_h), Image.LANCZOS)) > 128

out = v10.copy()
out[by0 - 5:bar_top, bx0 - 5:1920] = (255, 210, 230)
px0 = slot_cx - new_w // 2
py0 = boot_bottom - new_h
print("paste at x", px0, " y", py0)
region = out[py0:py0 + new_h, px0:px0 + new_w]
region[fig_m] = fig_r[fig_m]
out[py0:py0 + new_h, px0:px0 + new_w] = region

Image.fromarray(out).save(f"{DESIGNS}/media-generation-akafuyu-outfit-pinkfur-v11.webp")
print("saved v11")
