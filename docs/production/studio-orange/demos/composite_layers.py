"""Composite Demo C's raw layers in post (satsuei, PIL version).
Layer stack (bottom -> top):
  L0/L1  stand_layer_L1_base.png   (3D base on the pink plate)
  L2     stand_layer_L2_fx.png     (2D effects, transparent film)
  L3     glow: blurred bright parts, screen-blended (diffusion glow)
  L4     grade: slight warm lift (colour grade)
  L5     grain: noise PNG, overlay at 6% (film grain)
Writes stand_layer_full.png (the composite) and composites every frame in
stand_seq/ into stand_seq_comp/ for the clip.
Run: python3 composite_layers.py
"""
import os
from PIL import Image, ImageFilter, ImageEnhance, ImageChops

OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"


def glow(img, radius=9, strength=0.55):
    """Diffusion glow: blur the image, keep only the bright parts, screen it back."""
    blurred = img.filter(ImageFilter.GaussianBlur(radius))
    # bright-parts mask: luminance above ~0.55
    lum = img.convert("L")
    mask = lum.point(lambda v: 255 if v > 140 else 0)
    glow_part = Image.composite(blurred, Image.new("RGB", img.size, (0, 0, 0)), mask)
    base = ImageChops.screen(img, glow_part)
    return Image.blend(img, base, strength)


def grade(img):
    """Slight warm lift + a touch more saturation (the colour grade)."""
    img = ImageEnhance.Color(img).enhance(1.06)
    r, g, b = img.split()
    r = r.point(lambda v: min(255, int(v * 1.02 + 3)))
    b = b.point(lambda v: int(v * 0.98))
    return Image.merge("RGB", (r, g, b))


def grain(img, path, strength=0.06):
    noise = Image.open(path).convert("L").resize(img.size)
    # overlay blend at low strength
    overlay = Image.merge("RGB", (noise, noise, noise))
    return Image.blend(img, ImageChops.overlay(img, overlay), strength)


def composite(base_path, fx_path, out_path):
    base = Image.open(base_path).convert("RGB")
    fx = Image.open(fx_path).convert("RGBA")
    comp = base.copy()
    comp.paste(fx, (0, 0), fx)  # L2 over L1
    comp = glow(comp)
    comp = grade(comp)
    comp = grain(comp, os.path.join(OUT, "grain_noise.png"))
    comp.save(out_path)
    print("COMPOSITE:", out_path, comp.size)
    return comp


if __name__ == "__main__":
    composite(os.path.join(OUT, "stand_layer_L1_base.png"),
              os.path.join(OUT, "stand_layer_L2_fx.png"),
              os.path.join(OUT, "stand_layer_full.png"))
    # pulse clip frames
    seq = os.path.join(OUT, "stand_seq")
    comp_seq = os.path.join(OUT, "stand_seq_comp")
    os.makedirs(comp_seq, exist_ok=True)
    # the FX layer is static across the pulse (the base pulses), so reuse L2
    for f in sorted(os.listdir(seq)):
        if f.endswith(".png"):
            composite(os.path.join(seq, f),
                      os.path.join(OUT, "stand_layer_L2_fx.png"),
                      os.path.join(comp_seq, f))
    print("CLIP FRAMES COMPOSITED:", len(os.listdir(comp_seq)))
