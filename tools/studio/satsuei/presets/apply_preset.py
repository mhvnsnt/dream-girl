#!/usr/bin/env python3
"""Apply a satsuei preset to a test still (PIL proof chain, no Blender).

Usage:
  python3 apply_preset.py <preset.json> <BG.png> [KEY.png] [OUT.png]

  BG:  the background, DRAWN for the key's own angle (one-camera rule).
  KEY: a 2D key with alpha (optional — BG-only still proves the look chain).
  OUT: default <preset-id>_proof.png next to the preset.

Chain (same order as the Blender template, same order as every preset's
stack_order): BG -> contact shadow (if KEY) -> key 1:1 -> glow -> grade
-> grain. Values come from the preset's `pil_chain` block.

Glow: bright-pass blur screened over the frame (Glare node, Fog Glow).
Grade: saturation + brightness + contrast + warm/cool lift (Color Balance).
Grain: low-amplitude gaussian noise (Lens Distortion jitter / film grain).

This is the v2 proof's chain (satsuei_stack_proof_v2.py), parameterised.
It proves the LOOK of a preset on a test still. It never composites an
episode cut, and it never touches the 3D room.
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter


def load_preset(path):
    with open(path) as f:
        return json.load(f)


def glow(img, radius, amount, threshold):
    """Fog-glow stand-in: bright-pass blur screened over the frame."""
    arr = np.asarray(img).astype(np.float32)
    bright = np.clip((arr - threshold) * 2.0, 0, 255)
    b = Image.fromarray(bright.astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(radius))
    barr = np.asarray(b).astype(np.float32)
    out = arr + barr * amount
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def grade(img, chain):
    """Warm/cool lift + saturation + brightness + contrast."""
    img = ImageEnhance.Color(img).enhance(chain["saturation"])
    img = ImageEnhance.Brightness(img).enhance(chain["brightness"])
    img = ImageEnhance.Contrast(img).enhance(chain["contrast"])
    arr = np.asarray(img).astype(np.float32)
    lift = chain.get("warm_lift", [0, 0, 0])
    for c in range(3):
        arr[:, :, c] = np.clip(arr[:, :, c] + lift[c], 0, 255)
    return Image.fromarray(arr.astype(np.uint8))


def grain(img, amount, seed=7):
    """Low-amplitude gaussian noise. amount is stddev / 255."""
    if amount <= 0:
        return img
    rng = np.random.default_rng(seed)
    arr = np.asarray(img).astype(np.float32)
    noise = rng.normal(0, amount * 255, arr.shape[:2])[..., None]
    out = arr + noise
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def contact_shadow(bg, key_alpha, blur=6, strength=0.45):
    """Soft shadow under the key, darkest at contact. The key sits ON the BG."""
    shadow = Image.fromarray(
        (255 - key_alpha).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(blur))
    sarr = np.asarray(shadow).astype(np.float32) / 255.0
    barr = np.asarray(bg).astype(np.float32)
    # Darken where the key sits, most where the alpha is solid (contact).
    k = (key_alpha.astype(np.float32) / 255.0) * strength
    out = barr * (1 - k[..., None] * 0.6)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    preset_path, bg_path = sys.argv[1], sys.argv[2]
    key_path = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None
    out_path = sys.argv[4] if len(sys.argv) > 4 else None

    preset = load_preset(preset_path)
    chain = preset["pil_chain"]
    if out_path is None:
        out_path = f"{preset['id']}_proof.png"

    bg = Image.open(bg_path).convert("RGB")
    img = bg
    if key_path:
        key = Image.open(key_path).convert("RGBA")
        if key.size != bg.size:
            key = key.resize(bg.size, Image.LANCZOS)
        alpha = np.asarray(key.split()[3])
        img = contact_shadow(img, alpha)
        img.paste(key, (0, 0), key)

    img = glow(img, chain["glow_radius"], chain["glow_amount"],
               chain["glow_threshold"])
    img = grade(img, chain)
    img = grain(img, chain["grain_amount"])
    img.save(out_path)
    print(f"Wrote {out_path}: preset {preset['id']} ({preset['studio']}) "
          f"on {os.path.basename(bg_path)}"
          + (f" + {os.path.basename(key_path)}" if key_path else " (BG only)"))


if __name__ == "__main__":
    main()
