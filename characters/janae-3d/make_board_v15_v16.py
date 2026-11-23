#!/usr/bin/env python3
"""Comparison board v1.5/v1.6: likeness anchors vs the 3D build.

Row 1: d45 portrait (forefront likeness) | EEVEE facetight (v1.6, colour)
       | Workbench front (v1.6, shape).
Row 2: Workbench threeq | Workbench back | gate summary (text).
Renders: renders-v1_6/ (Workbench wb_* + EEVEE ee_facetight).
Anchors: refs-v1/portrait-d45.webp, face-aw0qP-v6.webp.

Usage: python3 make_board_v15_v16.py
"""
import os
import struct
import zlib

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.abspath(os.path.join(HERE, "..", "..", "..", "refs-v1"))
REND = os.path.join(HERE, "renders-v1_6")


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


def fit(im, h):
    return im.resize((int(im.width * h / im.height), h))


def main():
    H = 900
    d45 = Image.open(os.path.join(REFS, "portrait-d45.webp")).convert("RGB")
    d45 = fit(d45, H)
    ee_ft = fit(Image.open(os.path.join(REND, "ee_facetight.png")).convert("RGB"), H)
    wb_front = fit(Image.open(os.path.join(REND, "wb_front.png")).convert("RGB"), H)
    wb_tq = fit(Image.open(os.path.join(REND, "wb_threeq.png")).convert("RGB"), H)
    wb_back = fit(Image.open(os.path.join(REND, "wb_back.png")).convert("RGB"), H)

    W = max(d45.width + ee_ft.width + wb_front.width,
            wb_tq.width + wb_back.width + wb_back.width) + 60
    board = Image.new("RGB", (W, 2 * H + 92), (240, 211, 211))
    dr = ImageDraw.Draw(board)
    x = 0
    board.paste(d45, (x, 46))
    dr.text((x + 8, 14), "ANCHOR - d45 portrait (forefront likeness)", fill=(30, 30, 30))
    x += d45.width + 20
    board.paste(ee_ft, (x, 46))
    dr.text((x + 8, 14), "3D BUILD v1.6 - FACETIGHT (EEVEE colour gate)", fill=(30, 30, 30))
    x += ee_ft.width + 20
    board.paste(wb_front, (x, 46))
    dr.text((x + 8, 14), "3D BUILD v1.6 - FRONT (Workbench shape gate)", fill=(30, 30, 30))
    y2 = H + 92
    x = 0
    board.paste(wb_tq, (x, y2))
    dr.text((x + 8, y2 - 32), "3D BUILD v1.6 - 3/4", fill=(30, 30, 30))
    x += wb_tq.width + 20
    board.paste(wb_back, (x, y2))
    dr.text((x + 8, y2 - 32), "3D BUILD v1.6 - BACK", fill=(30, 30, 30))
    x += wb_back.width + 20
    tx, ty = x + 8, y2 + 20
    lines = [
        "GATE SUMMARY v1.5 + v1.6 rounds 3-5 (own-eyes, 2026-11-23)",
        "",
        "v1.5 FEATURES",
        "  lips: full, lighter rose, small gloss - PASS",
        "  winged liner + lash spikes - PASS",
        "  septum + nostril + bridge studs - PASS",
        "  arched brows, gold hoops - PASS",
        "  skin: deep warm brown, cel bands - PASS",
        "",
        "v1.6 HAIR (rounds 3-5)",
        "  scalp cap + 22 tubes, strand separation",
        "  raycast sampler: every ring 10 mm off",
        "  the true surface (probe_gap, round 5)",
        "  back strands hug neck/back to mid-back",
        "  front strands frame the face to the chest",
        "  (no backing panel; no Line Art on tubes)",
        "  EEVEE colour gate: facetight + front + back",
        "",
        "OPEN (not this lane's to hide)",
        "  eyes: black slits - GNM lid covers the ball,",
        "    no eye texture applied yet (lid/texture pass)",
        "  hair cap: smooth black dome, needs strand",
        "    detail/highlight (normals verified outward)",
        "  neck: back tear (14-edge) + 23 mm step",
        "  side-curve: bust 34 mm behind belly (mesh)",
        "  stiletto nails: queued",
        "  hairline: straight edge (wisp break-up owed)",
        "",
        "NO owner approval claimed.",
    ]
    for ln in lines:
        dr.text((tx, ty), ln, fill=(30, 30, 30))
        ty += 22
    out = os.path.join(REND, "comparison_board_v15_v16.png")
    try:
        board.save(out)
    except (PermissionError, OSError):
        # PIL's encoder path is blocked in this VM (disk-quota wall on
        # the encoder's temp writes); plain file writes work.
        save_png_manual(board, out)
    print("board saved:", out, board.size)


if __name__ == "__main__":
    main()
