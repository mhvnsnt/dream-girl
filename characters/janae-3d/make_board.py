#!/usr/bin/env python3
"""Side-by-side comparison board: v0 renders vs her sheet of record.

Left: front figure cropped from designs/janae-basebody-full-sheet-v1.jpg.
Right: renders/front.png (+ threeq). Heights matched — proportions are
judged RELATIVE, never by invented stats.

Usage: python3 make_board.py --sheet <sheet.jpg> --renders renders --out comparison_board.png
"""
import argparse
import struct
import zlib

import numpy as np
from PIL import Image, ImageDraw


def save_png_manual(im, path):
    """Write an RGB PNG with plain file writes only. PIL's encoder path is
    blocked in this VM's sandbox (mmap/write syscalls denied) — this route
    uses zlib in-process + open().write() and works."""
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


def figure_crop(sheet_path):
    im = np.asarray(Image.open(sheet_path).convert("RGB")).astype(int)
    band = im[180:960, 60:560]
    lum = band.mean(axis=2)
    mask = lum < 200
    rows = np.where(mask.any(axis=1))[0]
    cols = np.where(mask.any(axis=0))[0]
    top, bot = rows.min(), rows.max()
    x0, x1 = cols.min(), cols.max()
    crop = Image.fromarray(im[180:960][top:bot + 1, 60 + x0:60 + x1 + 1].astype("uint8"))
    return crop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--renders", default="renders")
    ap.add_argument("--out", default="comparison_board.png")
    args = ap.parse_args()

    H = 1000
    left = figure_crop(args.sheet)
    left = left.resize((int(left.width * H / left.height), H))
    right = Image.open(f"{args.renders}/front.png").convert("RGB")
    right = right.resize((int(right.width * H / right.height), H))
    tq = Image.open(f"{args.renders}/threeq.png").convert("RGB")
    tq = tq.resize((int(tq.width * H / tq.height), H))
    board = Image.new("RGB", (left.width + right.width + tq.width + 40, H + 46), (240, 211, 211))
    board.paste(left, (0, 46))
    board.paste(right, (left.width + 20, 46))
    board.paste(tq, (left.width + right.width + 40, 46))
    dr = ImageDraw.Draw(board)
    dr.text((8, 14), "SHEET OF RECORD (owner-approved)", fill=(30, 30, 30))
    dr.text((left.width + 28, 14), "3D BUILD v0 — FRONT", fill=(30, 30, 30))
    dr.text((left.width + right.width + 48, 14), "3D BUILD v0 — 3/4", fill=(30, 30, 30))
    try:
        board.save(args.out)
    except PermissionError:
        save_png_manual(board, args.out)
    print("board saved:", args.out, board.size)


if __name__ == "__main__":
    main()
