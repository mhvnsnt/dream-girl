#!/usr/bin/env python3
"""CUT 001R v2 asset prep — keeps v1 files untouched.

Fixes:
- Body pieces (torso/legs/boots/arms) composited to ONE plane so chest/hip
  joint depths can't flash a background sliver.
- Every character texture is cropped to its alpha bbox and given a 32 px
  transparent pad so the mesh edge is never the art edge (v1's 940-wide
  planes showed as white vertical lines when the camera was slightly off-axis;
  the tablet and left hand already touched the canvas edge).
- Blink lids: after the v1 ellipse paint, remaining sclera-white pixels in
  each eye box (especially the right eye's lower-inner corner) are filled
  with the cheek skin sample.

Plates and synthesized SFX are re-derived by the v1 preparer into this
folder (same algorithm, not overwritten on v1).
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

REPO = Path(__file__).resolve().parents[2]
PIECES = REPO / "episodes/ep01/cut001r-tammy-puppet/pieces"
V2 = REPO / "episodes/ep01/cut001r-tammy-puppet/cut001r-v2"
DERIVED = V2 / "derived"
PADDED = DERIVED / "padded"
CANVAS = (940, 2282)
PAD = 32

sys.path.insert(0, str(Path(__file__).resolve().parent))
# Reuse plate/sfx code by importing the v1 module after pointing its OUT at v2.
import prepare_cut001r_assets as v1prep  # noqa: E402

v1prep.OUT = V2
v1prep.DERIVED = DERIVED
v1prep.PLATES = V2 / "plates"
v1prep.SFX = V2 / "sfx"


def _pad_crop(im: Image.Image, pad: int = PAD) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Crop to alpha bbox and add a transparent pad. Returns (padded, canvas_bbox)."""
    bbox = im.getbbox()
    if not bbox:
        return im.copy(), (0, 0, im.width, im.height)
    l, t, r, b = bbox
    crop = im.crop((l, t, r, b))
    out = Image.new("RGBA", (crop.width + 2 * pad, crop.height + 2 * pad), (0, 0, 0, 0))
    out.paste(crop, (pad, pad), crop)
    return out, (l, t, r, b)


def paint_blink_heads_v2() -> dict[str, Path]:
    """v1 lids plus a sclera-fill pass so leftover eye-white is covered."""
    # Run the v1 painter first (writes into v2 DERIVED because we rebound OUT).
    paths = v1prep.paint_blink_heads()
    open_im = Image.open(paths["open"]).convert("RGBA")
    # Cheek skin (same patch the v1 painter uses).
    patch = [open_im.getpixel((x, y)) for y in range(310, 330) for x in range(360, 390)]
    patch = [c for c in patch if c[3] > 200]
    patch.sort(key=lambda c: c[0] + c[1] + c[2])
    skin = patch[len(patch) // 2]
    color = (skin[0], skin[1], skin[2], 255)

    # Search boxes slightly larger than the eyeballs, including the right
    # eye's lower-inner sclera (the v1 extra ellipse still left a sliver).
    regions = [
        (314, 214, 404, 258),  # screen-left
        (430, 220, 524, 276),  # screen-right, extended down-left
    ]

    def is_ink_or_hair(px):
        r, g, b, a = px
        if a < 180:
            return True
        if r < 40 and g < 40 and b < 40:
            return True
        if b > r + 15 and b > g + 5 and b > 60:
            return True
        return False

    def cover_aperture(im: Image.Image, amount: float) -> Image.Image:
        """For closed, cover every non-ink pixel in the eyeball almonds
        (including mid-grey anti-aliased sclera the bright-only pass missed).
        For half, only the upper portion of each almond."""
        im = im.copy()
        px = im.load()
        # Almonds (tight on the eyeballs) + an extra for the right inner corner.
        almonds = [
            (318, 216, 400, 254),
            (438, 222, 520, 266),
        ]
        extra = [(448, 250, 468, 264)] if amount >= 0.95 else []
        mask = Image.new("L", im.size, 0)
        md = ImageDraw.Draw(mask)
        for (l, t, r, b) in almonds:
            md.ellipse([l, t, r, b], fill=255)
            if amount < 0.95:
                # keep only the top of the almond
                h = b - t
                lid_bottom = t + int(h * (0.22 + 0.50 * amount))
                gate = Image.new("L", im.size, 0)
                gd = ImageDraw.Draw(gate)
                gd.rectangle([0, 0, im.size[0], lid_bottom + h // 5], fill=255)
                mask = ImageChops.multiply(mask, gate)
        for (l, t, r, b) in extra:
            md = ImageDraw.Draw(mask)
            md.ellipse([l, t, r, b], fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(0.6))
        # paint skin through the mask, skipping ink/hair
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        op = ov.load()
        m = mask.load()
        for y in range(im.size[1]):
            # tight loop only where mask may be on
            if y < 200 or y > 290:
                continue
            for x in range(300, 540):
                if m[x, y] < 40:
                    continue
                if is_ink_or_hair(px[x, y]):
                    continue
                a = int(color[3] * (m[x, y] / 255))
                op[x, y] = (color[0], color[1], color[2], a)
        return Image.alpha_composite(im, ov)

    for key, name, amt in (("half", "head_eyes_half.png", 0.45), ("closed", "head_eyes_closed.png", 1.0)):
        src = DERIVED / name
        filled = cover_aperture(Image.open(src).convert("RGBA"), amt)
        filled.save(src)
        paths[key] = src
        print(f"v2 aperture-cover {name}")
    return paths


def write_body_and_padded(heads: dict[str, Path]) -> Path:
    DERIVED.mkdir(parents=True, exist_ok=True)
    PADDED.mkdir(parents=True, exist_ok=True)

    body_order = [
        "tammy-boots_L.png",
        "tammy-boots_R.png",
        "tammy-legs_L.png",
        "tammy-legs_R.png",
        "tammy-torso.png",
        "tammy-armL.png",
        "tammy-armR_tablet.png",
    ]
    body = Image.new("RGBA", CANVAS, (0, 0, 0, 0))
    for name in body_order:
        layer = Image.open(PIECES / name).convert("RGBA")
        body = Image.alpha_composite(body, layer)
    body_path = DERIVED / "body_composite.png"
    body.save(body_path)

    manifest = {"canvas": list(CANVAS), "pad": PAD, "layers": {}}

    def add(key, im: Image.Image):
        padded, bbox = _pad_crop(im, PAD)
        out = PADDED / f"{key}.png"
        padded.save(out)
        manifest["layers"][key] = {
            "file": str(out.relative_to(V2)),
            "bbox": list(bbox),  # on the original 940x2282 canvas
            "padded_size": list(padded.size),
        }

    add("BODY", body)
    add("HAIR_BACK", Image.open(PIECES / "tammy-hair_back.png").convert("RGBA"))
    add("HAIR_FRONT", Image.open(PIECES / "tammy-hair_front.png").convert("RGBA"))
    add("HEAD_OPEN", Image.open(heads["open"]).convert("RGBA"))
    add("HEAD_HALF", Image.open(heads["half"]).convert("RGBA"))
    add("HEAD_CLOSED", Image.open(heads["closed"]).convert("RGBA"))

    man = DERIVED / "plane_manifest.json"
    man.write_text(json.dumps(manifest, indent=2))
    print("wrote", body_path, man)
    return man


def main():
    V2.mkdir(parents=True, exist_ok=True)
    v1prep._ensure()
    heads = paint_blink_heads_v2()
    write_body_and_padded(heads)
    plates = v1prep.paint_bg_plates()
    sfx = v1prep.write_sfx()
    print("v2 heads:", {k: str(v) for k, v in heads.items()})
    print("v2 plates:", {k: str(v) for k, v in plates.items()})
    print("v2 sfx:", {k: str(v) for k, v in sfx.items()})


if __name__ == "__main__":
    main()
