#!/usr/bin/env python3
"""Render lane-b-inputs/glaxnimate-smoke.json with the Glaxnimate engine.

Uses the `glaxnimate` PyPI package — the same rendering library the
Glaxnimate app is built on — in headless mode. Fallback path when the
AppImage binary itself exposes no CLI render flag (we dump --help first).
Outputs: products/glaxnimate-smoke.gif + PNG stills at frames 0/12/24/36/48.
Verifies each still is non-blank (distinct colours + mean RGB printed).
"""
import os
import sys

IN = "lane-b-inputs/glaxnimate-smoke.json"
OUTDIR = "products"
STILLS = [0, 12, 24, 36, 48]

os.makedirs(OUTDIR, exist_ok=True)
import glaxnimate
from PIL import Image

with glaxnimate.environment.Headless():
    doc = glaxnimate.model.Document("")
    with open(IN, "rb") as f:
        glaxnimate.io.registry.from_extension("json").load(doc, f.read())
    start = int(doc.main.animation.first_frame)
    end = int(doc.main.animation.last_frame)
    fps = float(doc.main.fps)
    print(f"lottie: frames {start}..{end} fps={fps} size={doc.main.width}x{doc.main.height}")
    frames = []
    for i in range(start, end + 1):
        img = doc.render_image(i)
        if not isinstance(img, Image.Image):
            img = Image.fromarray(img) if hasattr(img, "__array__") else img
        frames.append(img.convert("RGB"))
        if i in STILLS:
            p = f"{OUTDIR}/glaxnimate-frame{i:04d}.png"
            frames[-1].save(p)
            px = list(frames[-1].getdata())
            mean = tuple(sum(c[j] for c in px) // len(px) for j in range(3))
            print(f"{p}: {frames[-1].size} mean-rgb={mean} distinct={len(set(px))}")
    frames[0].save(
        f"{OUTDIR}/glaxnimate-smoke.gif", format="GIF",
        append_images=frames[1:], save_all=True,
        duration=int(round(1000 / fps)), loop=0,
    )
    print(f"wrote {len(frames)} frames -> products/glaxnimate-smoke.gif + {len(STILLS)} png stills")
