#!/usr/bin/env python3
"""Boochie v3 puppet PIL reassembly — assembly-check artifacts for this lane.
Reads the v3 manifest (offsets/sizes/sha256), verifies every piece hash,
reassembles FRONT / BACK / TQ (STD eyes + REST mouth only) onto the
manifest fig_size canvas in an explicit draw order, writes PNGs.
Usage: python3 reassemble_v3.py
"""
import hashlib, json, os
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl/episodes/ep01/boochie-puppet"
OUT = "/home/hatch/workspace/_cast-basebodies-20261112/boochie-2d/assembly"
os.makedirs(OUT, exist_ok=True)
man = json.load(open(os.path.join(SRC, "manifest.json")))
pieces = man["pieces"]

# explicit draw order, back -> front (recorded in PIECE-MANIFEST)
ORDER = [
    ("BODYCOMP", 0), ("LEG", 1), ("SHOE", 2), ("ARM", 3), ("HAND", 4),
    ("NECK", 5), ("HEAD_BASE", 6), ("EAR", 7), ("EYES_STD", 8),
    ("BROW", 9), ("MOUTH_01", 10), ("GLASSES", 11), ("JACKET", 12),
    ("CHAINS", 13), ("MOHAWK", 14),
]

def order_key(name):
    for tok, rank in ORDER:
        if tok in name:
            return rank
    return 99

bad_hash = []
for name, meta in pieces.items():
    view = meta["view"]
    path = os.path.join(SRC, "pieces", view, name + ".png")
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    if h != meta["sha256"]:
        bad_hash.append((name, h, meta["sha256"]))
print(f"pieces checked: {len(pieces)}  hash mismatches: {len(bad_hash)}")
for b in bad_hash:
    print("  MISMATCH", b)

for view, fig in man["views"].items():
    w, h = fig["fig_size"]
    canvas = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    names = [n for n, m in pieces.items() if m["view"] == view]
    # only STD eyes + REST mouth (variant pieces are swaps, not layers)
    names = [n for n in names if ("EYES_" in n and "EYES_STD" not in n) is False]
    names = [n for n in names if ("MOUTH_" in n and "MOUTH_01" not in n) is False]
    names.sort(key=order_key)
    for n in names:
        meta = pieces[n]
        im = Image.open(os.path.join(SRC, "pieces", view, n + ".png"))
        assert im.size == tuple(meta["size"]), (n, im.size, meta["size"])
        canvas.alpha_composite(im, tuple(meta["offset"]))
    out = os.path.join(OUT, f"boochie-v3-reassembled-{view.lower()}-v1.png")
    # checkerboard-free: white bg for own-eyes viewing
    bg = Image.new("RGBA", canvas.size, (255, 255, 255, 255))
    bg.alpha_composite(canvas)
    bg.convert("RGB").save(out)
    print(f"{view}: {len(names)} pieces -> {out} {bg.size} sha256={hashlib.sha256(open(out,'rb').read()).hexdigest()[:16]}")
