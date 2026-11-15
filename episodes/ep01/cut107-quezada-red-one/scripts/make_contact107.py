#!/usr/bin/env python3
"""Contact sheets of TRUE (cropped) cells, per beat, for re-gating (CUT 106 method).
Reads drawings/douga/cells + keys next to this script; writes gate/*.png."""
import os
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
KEYS = os.path.join(BASE, "keys")
GATE = os.path.join(BASE, "gate")
os.makedirs(GATE, exist_ok=True)

def C(grid, cell):
    return os.path.join(CELLS, grid, f"c{cell:02d}.jpg")

def K(name):
    return os.path.join(KEYS, name)

# slotted-so-far lists (beat order)
BEAT_A = ([C("a1", i) for i in range(1, 9)] + [K("media-generation-k1-f001-point-start-0-fa52faac-35fe-4516-969a-1cedb600d699.jpg")]
    + [C("a3", i) for i in range(1, 13)]
    + [C("a4", i) for i in [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12]]
    + [C("a5", i) for i in range(1, 13)] + [C("a6", i) for i in range(1, 13)]
    + [C("a7", i) for i in range(1, 5)])
BEAT_B3 = ([C("b1", i) for i in range(1, 13)] + [C("b2", i) for i in range(1, 9)]
    + [C("b3", i) for i in range(1, 13)]
    + [C("b4", i) for i in [1, 2, 3, 4, 9, 10, 11, 12]])
BEAT_B2 = ([C("b5", i) for i in range(1, 13)] + [C("b6", i) for i in [1, 2]]
    + [C("b6r2", i) for i in range(1, 13)]
    + [C("b7r2", i) for i in [1, 2, 3, 4, 5, 6, 7, 9, 10, 11]]
    + [C("b8r2", i) for i in [1, 5, 7, 9, 10]])

def sheet(paths, out, cols=6, tw=320):
    thumbs = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        w, h = im.size
        th = int(tw * h / w)
        thumbs.append(im.resize((tw, th), Image.LANCZOS))
    th = thumbs[0].height
    rows = (len(thumbs) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * tw, rows * th), "white")
    for i, t in enumerate(thumbs):
        canvas.paste(t, ((i % cols) * tw, (i // cols) * th))
    canvas.save(out)
    print(f"{out}: {len(thumbs)} cells, {cols}x{rows}")

sheet(BEAT_A, os.path.join(GATE, "contact-beat-a.png"))
sheet(BEAT_B3, os.path.join(GATE, "contact-beat-b-threes.png"))
sheet(BEAT_B2, os.path.join(GATE, "contact-beat-b-twos.png"))

BEAT_C1 = ([K("media-generation-k3-f361-flare-start-0-48919e19-18d4-4ad2-962b-2b034b2530aa.jpg")]
    + [C("c3", i) for i in [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]]
    + [C("c5", i) for i in range(1, 9)]
    + [C("c5r2", i) for i in [1, 2, 3, 4]]
    + [C("c4r2", i) for i in range(1, 13)]
    + [C("c6", i) for i in range(1, 12)]
    + [C("c3", 7), C("c3", 12)])
BEAT_C2 = ([C("c7", i) for i in [4, 6, 10, 11, 12]]
    + [C("c8", i) for i in [1, 2, 3, 4]]
    + [C("c9", i) for i in [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]]
    + [C("c7r2", i) for i in [1, 2, 3, 4, 6, 7, 10, 11]]
    + [C("c6", 12), C("c4", 4), C("c4", 11), C("c7", 5), C("c7", 7)])
BEAT_D = ([K("media-generation-k4-f481-hands-start-0-07112b01-7896-46be-8518-f3d2e540fab2.jpg")]
    + [C("d1", i) for i in range(2, 13)] + [C("d1", 1)]
    + [C("d1r2", i) for i in [1, 3, 4, 5]]
    + [C("d2", i) for i in [1, 9, 10]]
    + [C("d1r2", i) for i in [6, 7, 9, 12]])
sheet(BEAT_C1, os.path.join(GATE, "contact-beat-c-ones.jpg"), cols=6, tw=320)
sheet(BEAT_C2, os.path.join(GATE, "contact-beat-c-twos.jpg"), cols=6, tw=320)
sheet(BEAT_D, os.path.join(GATE, "contact-beat-d.jpg"), cols=6, tw=320)
print("beat C/D contact sheets done")
