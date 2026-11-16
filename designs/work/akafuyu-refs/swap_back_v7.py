"""Swap the standalone corrected back view into the pinkfur v6 sheet, saving v7.
- Erases the old v6 back figure (coat too short, bare ass shows below the hem)
  and pastes the standalone back view (coat long + closed, covering her ass).
- Scale matches the other turnaround figures: the standalone figure's aspect
  (0.30) matches FRONT/3/4/SIDE (0.28-0.30), so scaling to the slot height
  keeps it at the right scale. Paste uses a non-bg mask, not a rectangle,
  so there is no pink-rectangle seam.
- The v6 file stays untouched; the result is pinkfur-v7.webp.
Pure numpy/PIL only (system scipy is broken)."""
import numpy as np
from PIL import Image

DESIGNS = "/home/hatch/workspace/dream-girl-fresh/designs"

v6 = np.array(Image.open(f"{DESIGNS}/media-generation-akafuyu-outfit-pinkfur-v6.webp").convert("RGB"))
H, W, _ = v6.shape
BG = np.array([255.0, 210.0, 230.0])
diff = np.abs(v6.astype(float) - BG).max(axis=2)
mask = diff > 30

# bottom bar top edge: first row below y=1100 where ink spans most of the width
bar_top = None
for y in range(1100, H):
    if mask[y].sum() > 1500:
        bar_top = y
        break
print("bottom bar top edge y =", bar_top)

# FRONT figure boot bottom (max ink y in its column, above the bar)
front = mask[200:bar_top, 500:820]
fy, _ = np.where(front)
boot_bottom = fy.max() + 200
print("FRONT boot bottom y =", boot_bottom)

# BACK figure bbox (column x 1500-1919, above the bar)
back = mask[200:bar_top, 1500:1920]
by, bx = np.where(back)
bx0, bx1 = bx.min() + 1500, bx.max() + 1500
by0, by1 = by.min() + 200, by.max() + 200
print("OLD back figure bbox: x", bx0, "-", bx1, " y", by0, "-", by1)
slot_cx = (bx0 + bx1) // 2
slot_h = boot_bottom - by0
print("slot center x =", slot_cx, " slot height =", slot_h)

# standalone back view: trim to its figure bbox
nv = np.array(Image.open(f"{DESIGNS}/work/akafuyu-refs/media-generation-akafuyu-pinkfur-backview-new-0-06e523f2-9c08-4ead-ad0c-15245d9a797b.webp").convert("RGB"))
bg2 = np.array([255.0, 209.0, 232.0])
diff2 = np.abs(nv.astype(float) - bg2).max(axis=2)
mask2 = diff2 > 30
ny, nx = np.where(mask2)
nx0, nx1, ny0, ny1 = nx.min(), nx.max(), ny.min(), ny.max()
print("NEW figure bbox in its image: x", nx0, "-", nx1, " y", ny0, "-", ny1)
fig = nv[ny0:ny1 + 1, nx0:nx1 + 1]
fig_mask = mask2[ny0:ny1 + 1, nx0:nx1 + 1]
fh, fw = fig.shape[:2]
scale = slot_h / fh
new_w = int(round(fw * scale))
new_h = slot_h
print("scale", round(scale, 3), "-> new size", new_w, "x", new_h)
fig_img = Image.fromarray(fig).resize((new_w, new_h), Image.LANCZOS)
fig_r = np.array(fig_img)
fig_m = np.array(Image.fromarray((fig_mask * 255).astype(np.uint8)).resize((new_w, new_h), Image.LANCZOS)) > 128

# erase the old back figure (fill with sheet pink), keeping the bottom bar
out = v6.copy()
out[by0 - 5:bar_top, bx0 - 5:1920] = (255, 210, 230)
# paste the new figure, bottom-aligned to boot_bottom, centered on slot_cx
px0 = slot_cx - new_w // 2
py0 = boot_bottom - new_h
print("paste at x", px0, " y", py0)
region = out[py0:py0 + new_h, px0:px0 + new_w]
region[fig_m] = fig_r[fig_m]
out[py0:py0 + new_h, px0:px0 + new_w] = region

Image.fromarray(out).save(f"{DESIGNS}/media-generation-akafuyu-outfit-pinkfur-v7.webp")
print("saved v7")
