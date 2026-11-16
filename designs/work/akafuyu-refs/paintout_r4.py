#!/usr/bin/env python3
"""Paint out the round-4 butterfly / dot defects in the bare-body views.

FRONT r4:  blue/black butterfly at the pelvis (where the vulva should be).
            Paint it with skin -> a stage-2 (round 6) draws the vulva.
3-4 r4:    purple butterfly on the face (nose) + dark beaded chain on the
            right hip. Paint both with skin.
SIDE r4:    white butterflies all over the torso/hip/thigh (pure white on
            skin). Paint them with skin (y < 400, above the white warmers).
BACK r2:    red dots on the buttocks. Paint them with skin.
Skin color is sampled per image from a nearby known-skin region.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

D = Path(__file__).resolve().parent / "barebody-pinkhair-slimmer"


def skin_median(a, box):
    """Median warm-skin color inside box (x0,y0,x1,y1), skin-like pixels only."""
    x0, y0, x1, y1 = box
    reg = a[y0:y1, x0:x1, :].reshape(-1, 3)
    # skin-like: warm pink, R high, R>G>B, not too dark.
    m = (reg[:, 0] > 180) & (reg[:, 0] > reg[:, 1]) & (reg[:, 1] > reg[:, 2]) & (reg[:, 0] - reg[:, 2] > 20)
    px = reg[m]
    if len(px) == 0:
        return np.array([252, 223, 220])
    return np.median(px, axis=0)


def paint_front():
    img = Image.open(D / "front-r4.png").convert("RGB")
    a = np.asarray(img).astype(int)
    # Skin sampled from the belly (above the pelvis, clear skin).
    skin = skin_median(a, (150, 350, 250, 450))
    print("FRONT skin sample:", skin.astype(int))
    # Pelvis band y467-599, x111-279: paint BLUE (butterfly wings) and
    # very-dark (butterfly body) pixels with skin.
    band = a[467:600, 111:280, :]
    blue = (band[:, :, 2] > band[:, :, 0] + 30) & (band[:, :, 2] > 80)
    dark = (band[:, :, 0] < 70) & (band[:, :, 1] < 70) & (band[:, :, 2] < 70)
    mask = blue | dark
    n = int(mask.sum())
    # Paint, but keep a 2px margin from the band edges (don't touch the
    # outer silhouette).
    out = np.asarray(img).astype(int)
    sub = out[467:600, 111:280, :]
    sub[mask] = skin
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(D / "front-r4-clean.png")
    print("FRONT painted px:", n, "-> front-r4-clean.png")


def paint_34():
    img = Image.open(D / "3-4-r4.png").convert("RGB")
    a = np.asarray(img).astype(int)
    # Skin sampled from the chest (clear skin, y200-300).
    skin = skin_median(a, (150, 200, 250, 300))
    print("3-4 skin sample:", skin.astype(int))
    out = np.asarray(img).astype(int)
    # Face band y80-179, x150-279: paint PURPLE (butterfly) with skin.
    band = a[80:180, 150:280, :]
    purple = (band[:, :, 0] > 100) & (band[:, :, 2] > 100) & (band[:, :, 1] < 110)
    n1 = int(purple.sum())
    sub = out[80:180, 150:280, :]
    sub[purple] = skin
    # Beaded chain on the right hip: dark beads in a vertical run.
    # Hip band y300-420, x250-340: paint very-dark pixels with skin.
    band2 = a[300:420, 250:340, :]
    dark2 = (band2[:, :, 0] < 70) & (band2[:, :, 1] < 70) & (band2[:, :, 2] < 70)
    n2 = int(dark2.sum())
    sub2 = out[300:420, 250:340, :]
    sub2[dark2] = skin
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(D / "3-4-r4-clean.png")
    print("3-4 painted px: face purple", n1, "+ hip dark", n2, "-> 3-4-r4-clean.png")


def paint_side():
    img = Image.open(D / "side-r4.png").convert("RGB")
    a = np.asarray(img).astype(int)
    # Skin sampled from the thigh (clear skin, y300-380).
    skin = skin_median(a, (100, 300, 250, 380))
    print("SIDE skin sample:", skin.astype(int))
    out = np.asarray(img).astype(int)
    # Above the warmers (y<400): paint pure-white (butterfly) pixels with skin.
    band = a[0:400, :, :]
    white = (band[:, :, 0] > 245) & (band[:, :, 1] > 245) & (band[:, :, 2] > 245)
    n = int(white.sum())
    sub = out[0:400, :, :]
    sub[white] = skin
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(D / "side-r4-clean.png")
    print("SIDE painted px:", n, "-> side-r4-clean.png")


def paint_back():
    img = Image.open(D / "back-r2.png").convert("RGB")
    a = np.asarray(img).astype(int)
    # Skin sampled from the buttock (clear skin near the dots).
    skin = skin_median(a, (150, 500, 250, 600))
    print("BACK skin sample:", skin.astype(int))
    out = np.asarray(img).astype(int)
    band = a[432:483, 148:195, :]
    red = (band[:, :, 0] > 180) & (band[:, :, 1] < 120) & (band[:, :, 2] < 120)
    n = int(red.sum())
    sub = out[432:483, 148:195, :]
    sub[red] = skin
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(D / "back-r2-clean.png")
    print("BACK painted px:", n, "-> back-r2-clean.png")


if __name__ == "__main__":
    paint_front()
    paint_34()
    paint_side()
    paint_back()
