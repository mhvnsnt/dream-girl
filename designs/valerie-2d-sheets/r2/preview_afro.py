#!/usr/bin/env python3
"""Preview: 3/4 hair top region, mirrored union, at candidate scales — visual check before pasting on the back."""
import numpy as np
from PIL import Image

def hair_mask(im):
    a = np.asarray(im.convert("RGB")).astype(int)
    return (a[:,:,0] < 110) & (a[:,:,1] < 110) & (a[:,:,2] < 110)

tq = Image.open("r2/valerie-base-threequarter.png").convert("RGBA")
back = Image.open("r2/valerie-base-back.png").convert("RGBA")
# background colour sampled from back corners
bg = np.asarray(back.convert("RGB"))
print("back corner px:", bg[5,5], bg[5,1270], bg[1270,5], bg[1270,1270])

# 3/4 hair top region y0-450, full width; keep only hair pixels (alpha=0 elsewhere)
arr = np.asarray(tq)
mask = hair_mask(tq)
top = np.zeros((450, 1280, 4), dtype=np.uint8)
top[..., :3] = arr[:450, :, :3]
top[..., 3] = np.where(mask[:450, :], 255, 0).astype(np.uint8)
top_im = Image.fromarray(top, "RGBA")
# mirrored union
mir = top_im.transpose(Image.FLIP_LEFT_RIGHT)
union = Image.new("RGBA", top_im.size, (0,0,0,0))
union = Image.alpha_composite(union, top_im)
union = Image.alpha_composite(union, mir)
union.save("r2/preview-afro-mirrored.png")
print("saved preview-afro-mirrored.png", union.size)

# also save the raw top region for looking
top_im.save("r2/preview-afro-top.png")
print("saved preview-afro-top.png")
