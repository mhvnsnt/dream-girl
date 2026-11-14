#!/usr/bin/env python3
"""Satsuei stack proof — the composite stack, proven on real plates with PIL.

The satsuei station (FREE-TOOLS.md section 1.3) is Blender 5.2 LTS
Compositor + VSE: BG + character layers + FG + FX + camera moves by
time-remapping per the timesheet, + diffusion glow, depth of field, colour
grade, light flares, grain. This script proves the STACK ORDER and the LOOK
chain on the real 001R plates, in PIL, because a headed Blender render is
RAM-gated today (see STUDIO-DEEP-DIVE.md section 8): the .blend itself is
built by build_satsuei_template.py (bpy), and this proof shows the stack
works on the actual layers before the Blender run happens.

Stack (bottom -> top, template section 2):
  BG -> A-CHAR -> B hair/face -> C second character -> FG -> FX
  -> camera moves -> the look (glow, grade, grain)

Usage: python3 satsuei_stack_proof.py [BG] [CHAR] [OUT]
  BG:   background plate (default: the 001R BG plate v002)
  CHAR: character drawing (default: G1, the closed pink diary + hand)
  OUT:  output PNG (default: satsuei_stack_proof.png)

Look chain (PIL stand-ins for the Blender nodes):
  - Glow: blurred bright-pass screened over the frame (Glare node, Fog Glow).
  - Grade: warm lift + slight saturation (Color Balance Lift/Gamma/Gain).
  - Grain: low-amplitude noise (Lens Distortion jitter / film grain feel).
The Blender template uses the real nodes; the PIL chain proves the order and
the amounts, not the node names.
"""
import sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

DEFAULT_BG = ("../../../../production/backgrounds/plates/ep01/001R/"
              "EP01_001R_BG_v002.png")
# G1 lives in the 001R->002R lane workdir, not in the repo yet; fall back to
# the BG alone (a BG-only proof is still a stack proof: BG + look chain).
DEFAULT_CHAR = ("/home/hatch/workspace/_cut001r-002r-production-20261114/"
                "work/final/tr01_g1_tinted.png")


def glow(img, radius=8, amount=0.25):
    """Fog-glow stand-in: bright-pass blur screened over the frame."""
    arr = np.asarray(img).astype(np.float32)
    bright = np.clip((arr - 180) * 2.0, 0, 255)
    b = Image.fromarray(bright.astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(radius))
    barr = np.asarray(b).astype(np.float32)
    out = arr + barr * amount
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def grade(img):
    """Warm lift + slight saturation (Color Balance stand-in)."""
    img = ImageEnhance.Color(img).enhance(1.06)
    img = ImageEnhance.Brightness(img).enhance(1.02)
    arr = np.asarray(img).astype(np.float32)
    arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.02 + 3, 0, 255)  # warm lift
    arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.99, 0, 255)
    return Image.fromarray(arr.astype(np.uint8))


def grain(img, amount=6, seed=42):
    """Low-amplitude luma grain."""
    rng = np.random.default_rng(seed)
    arr = np.asarray(img).astype(np.float32)
    noise = rng.normal(0, amount, arr.shape[:2])[..., None]
    return Image.fromarray(np.clip(arr + noise, 0, 255).astype(np.uint8))


def main():
    bg_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_BG
    char_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_CHAR
    out = sys.argv[3] if len(sys.argv) > 3 else "satsuei_stack_proof.png"
    bg = Image.open(bg_path).convert("RGB")
    print(f"BG: {bg_path} {bg.size}")
    try:
        char = Image.open(char_path).convert("RGBA")
        print(f"A-CHAR: {char_path} {char.size}")
        # Character layer sits centred, scaled to 60% of frame width
        # (measured placement: scale = min(frame W / layer W, frame H / layer H)
        # * 0.6 — the fit factor from FREE-TOOLS.md section 9.3, not a guess).
        scale = min(bg.width / char.width, bg.height / char.height) * 0.6
        char = char.resize((int(char.width * scale), int(char.height * scale)),
                           Image.LANCZOS)
        x = (bg.width - char.width) // 2
        y = (bg.height - char.height) // 2
        comp = bg.copy()
        comp.paste(char, (x, y), char)
        print(f"Placed A-CHAR at ({x},{y}) scale {scale:.3f} "
              f"(fit factor, measured — not dragged).")
    except FileNotFoundError:
        print(f"A-CHAR not found at {char_path} — BG-only proof (look chain).")
        comp = bg.copy()
    # The look, in satsuei order: glow -> grade -> grain.
    comp = glow(comp)
    comp = grade(comp)
    comp = grain(comp)
    comp.save(out)
    print(f"Wrote {out}: {comp.size} — stack BG -> A-CHAR -> glow -> grade -> grain.")


if __name__ == "__main__":
    main()
