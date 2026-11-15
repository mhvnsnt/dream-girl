#!/usr/bin/env python3
"""CUT 108 full-cut frame-diff check (same method as the A+B lane gate).
Compares consecutive rendered stills in /tmp/cut108_full_frames:
- intra pairs (same drawing, twos hold: f001-f002, f003-f004, ...): must be ~0.
- boundary pairs (drawing change: f002-f003, f004-f005, ...): real motion;
  the A+B gate's bar is 2% — every boundary pair must clear it.
Reports intra max, boundary min/mean/p5, and the count below 2%.
Usage: python3 diff108-full.py
"""
import os
import numpy as np
from PIL import Image

FRAMES = "/tmp/cut108_full_frames"

def load(n):
    return np.asarray(
        Image.open(os.path.join(FRAMES, f"f{n:04d}.jpg")).convert("L"),
        dtype=np.float32)

def diff_pct(a, b):
    return float((np.abs(a - b) > 12).mean() * 100)

def main():
    files = sorted(f for f in os.listdir(FRAMES) if f.endswith(".jpg"))
    assert len(files) == 480, f"{len(files)} frames != 480"
    prev = load(1)
    intra, boundary = [], []
    for n in range(2, 481):
        cur = load(n)
        d = diff_pct(prev, cur)
        # pair (n-1, n) is intra when n is even (2nd frame of a twos hold)
        (intra if n % 2 == 0 else boundary).append(d)
        prev = cur
    intra = np.array(intra); boundary = np.array(boundary)
    print(f"frames: 480 | intra pairs: {len(intra)} | boundary pairs: {len(boundary)}")
    print(f"intra (same drawing hold): max {intra.max():.4f}% mean {intra.mean():.4f}%")
    print(f"boundary (drawing change): min {boundary.min():.2f}% "
          f"mean {boundary.mean():.2f}% p5 {np.percentile(boundary, 5):.2f}%")
    below = (boundary < 2.0).sum()
    print(f"boundary pairs below 2% bar: {below}/{len(boundary)}")
    if below:
        idx = np.where(boundary < 2.0)[0]
        print("below-bar boundary pairs (frame n-1 -> n):",
              [int(2 * i + 2) for i in idx][:20])

if __name__ == "__main__":
    main()
