"""CANONICAL TRACKER — CUT 111 Beat A proof (from Turn 6, QL Run 135 gap 3).
Method (turn 4, frozen from here on — every drawing, same code, same regions):
- Dark-pixel centroid: pixels with max(R,G,B) < 60, band x 300-1700 / y 200-1080.
  Reports centroid x and y of those pixels ("centroid").
- Feet centroid: same dark-pixel rule, band x 300-1700 / y 950-1080 ("feet").
- BG drift MADs vs bg-plate.png (mean abs diff, grayscale):
  wall region x 450-750 / y 150-700 (figure-free for D18-D21); poster region x 1150-1330 / y 100-500.
Usage: python3 measure.py <frame.png> [plate.png]  -> prints centroid / feet / MADs.
"""
import sys
from PIL import Image
import numpy as np

def centroid(arr, x0, x1, y0, y1):
    sub = arr[y0:y1, x0:x1]
    dark = sub.max(axis=2) < 60
    ys, xs = np.where(dark)
    if len(xs) == 0:
        return None, None, 0
    return float(xs.mean() + x0), float(ys.mean() + y0), int(len(xs))

def mad(a, b, x0, x1, y0, y1):
    ga = a[y0:y1, x0:x1].astype(np.float32).mean(axis=2)
    gb = b[y0:y1, x0:x1].astype(np.float32).mean(axis=2)
    return float(np.abs(ga - gb).mean())

frame = Image.open(sys.argv[1]).convert('RGB')
arr = np.asarray(frame)
cx, cy, n = centroid(arr, 300, 1700, 200, 1080)
fx, fy, fn = centroid(arr, 300, 1700, 950, 1080)
print(f"centroid x={cx:.1f} y={cy:.1f} n={n}")
print(f"feet x={fx:.1f} y={fy:.1f} n={fn}")
if len(sys.argv) > 2:
    plate = np.asarray(Image.open(sys.argv[2]).convert('RGB'))
    print(f"wall MAD={mad(arr, plate, 450, 750, 150, 700):.1f}")
    print(f"poster MAD={mad(arr, plate, 1150, 1330, 100, 500):.1f}")
