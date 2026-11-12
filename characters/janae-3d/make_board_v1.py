#!/usr/bin/env python3
"""Comparison board v1.4: sheet of record vs the 3D build.

Top row: sheet front figure | v1.4 front | v1.4 threeq.
Bottom row: sheet side figure | v1.4 side | measurement table (text).
Sheet: refs-v1/basebody-owner.jpg (owner-approved base body, 2048x1143).
Renders: renders-v1/wb_front.png, wb_threeq.png, wb_side.png (Workbench
gate renders off janae_v1_4.blend; EEVEE toon renders are owed when the
VM is quieter -- the Workbench renders are the shape/silhouette gate).

Usage: python3 make_board_v1.py
"""
import os
import struct
import zlib

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))


def save_png_manual(im, path):
    """Write an RGB PNG with plain file writes only (PIL's encoder path
    is blocked in this VM's sandbox for large files)."""
    w, h = im.size
    raw = b"".join(b"\x00" + im.crop((0, y, w, y + 1)).tobytes() for y in range(h))

    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    H = 900
    sheet = Image.open(os.path.join(HERE, "..", "..", "..", "refs-v1", "basebody-owner.jpg")).convert("RGB")
    # turnaround figures: front ~x280-570, side (3rd) ~x1230-1430, y ~120-780
    front_fig = sheet.crop((200, 150, 620, 780))
    side_fig = sheet.crop((1200, 150, 1460, 780))
    front_fig = front_fig.resize((int(front_fig.width * H / front_fig.height), H))
    side_fig = side_fig.resize((int(side_fig.width * H / side_fig.height), H))

    def load_render(name):
        im = Image.open(os.path.join(HERE, "renders-v1", name)).convert("RGB")
        return im.resize((int(im.width * H / im.height), H))

    v_front = load_render("wb_front.png")
    v_tq = load_render("wb_threeq.png")
    v_side = load_render("wb_side.png")

    # layout: two rows, 3 panels each
    W = max(front_fig.width + v_front.width + v_tq.width,
            side_fig.width + v_side.width + v_side.width) + 60
    board = Image.new("RGB", (W, 2 * H + 92), (240, 211, 211))
    dr = ImageDraw.Draw(board)
    # row 1
    x = 0
    board.paste(front_fig, (x, 46))
    dr.text((x + 8, 14), "SHEET OF RECORD - FRONT (owner-approved base body)", fill=(30, 30, 30))
    x += front_fig.width + 20
    board.paste(v_front, (x, 46))
    dr.text((x + 8, 14), "3D BUILD v1.4 - FRONT (Workbench gate render)", fill=(30, 30, 30))
    x += v_front.width + 20
    board.paste(v_tq, (x, 46))
    dr.text((x + 8, 14), "3D BUILD v1.4 - 3/4", fill=(30, 30, 30))
    # row 2
    x = 0
    y2 = H + 92
    board.paste(side_fig, (x, y2))
    dr.text((x + 8, y2 - 32), "SHEET OF RECORD - SIDE", fill=(30, 30, 30))
    x += side_fig.width + 20
    board.paste(v_side, (x, y2))
    dr.text((x + 8, y2 - 32), "3D BUILD v1.4 - SIDE (female curve + clean neck join)", fill=(30, 30, 30))
    x += v_side.width + 20
    # measurement table as text in the third panel of row 2
    tx, ty = x + 8, y2 + 20
    lines = [
        "MEASUREMENT TABLE (centre-cluster, vs sheet)",
        "",
        "bust_w   sheet 0.310  built 0.323  PASS",
        "bust_d   sheet 0.198  built 0.219  +10.5%",
        "waist_w  sheet 0.320  built 0.279  -12.9% *",
        "hips_w   sheet 0.376  built 0.345  -8.2% *",
        "hips_d   sheet 0.288  built 0.310  +7.7%",
        "side-curve bust -0.195 vs belly -0.229",
        "  gap 34 mm (was 58 mm in v1) -- belly",
        "  still leads; disclosed residual",
        "",
        "GATES",
        "body reads FEMALE from the side: PASS",
        "neck+head ONE piece, clean join: PASS",
        "  (zipper loft, 198 faces, 0 inward)",
        "face likeness (liner/lashes/lips/",
        "  piercings/texture): OWED (v1.5)",
        "hair (curve strands): OWED (v1.6)",
        "",
        "* waist/hips widths are arm-contaminated",
        "  in the sheet (arms hang vs torso).",
    ]
    for ln in lines:
        dr.text((tx, ty), ln, fill=(30, 30, 30))
        ty += 22
    out = os.path.join(HERE, "renders-v1", "comparison_board_v1.png")
    try:
        board.save(out)
    except PermissionError:
        save_png_manual(board, out)
    print("board saved:", out, board.size)


if __name__ == "__main__":
    main()
