"""3D LUT (.cube) read / apply / write + the Dream Girl per-TOD baked LUTs.

.cube (Adobe/Resolve) layout: LUT_3D_SIZE N, then N^3 lines "R G B", red index fastest.
apply(): trilinear interpolation (scipy.ndimage.map_coordinates, order=1) - same result as
ffmpeg `lut3d=interp=trilinear`, Resolve, AE.
"""
import json, os
import numpy as np
from bgcommon import ROOT
LIB = os.path.join(ROOT, "production/backgrounds/library")
PIN = os.path.join(ROOT, "tools/bg/library.json")

def read_cube(path):
    n = None; rows = []; dmin = [0, 0, 0]; dmax = [1, 1, 1]
    for line in open(path):
        t = line.strip()
        if not t or t.startswith("#"): continue
        k = t.split()
        if k[0] == "LUT_3D_SIZE": n = int(k[1]); continue
        if k[0] == "DOMAIN_MIN": dmin = list(map(float, k[1:4])); continue
        if k[0] == "DOMAIN_MAX": dmax = list(map(float, k[1:4])); continue
        if k[0].isalpha() or k[0] in ("TITLE", "LUT_1D_SIZE"): continue
        rows.append([float(x) for x in k[:3]])
    a = np.array(rows, np.float32).reshape(n, n, n, 3)   # [b][g][r]
    return a, np.array(dmin, np.float32), np.array(dmax, np.float32)

def write_cube(path, table, title):
    n = table.shape[0]
    with open(path, "w") as f:
        f.write(f'TITLE "{title}"\n# DREAM GIRL baked LUT - tools/bg/lut.py\nLUT_3D_SIZE {n}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    v = table[b, g, r]; f.write(f"{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")

def apply(img, path_or_table, mix=1.0):
    from scipy.ndimage import map_coordinates
    if isinstance(path_or_table, str):
        t, dmin, dmax = read_cube(path_or_table)
    else:
        t, dmin, dmax = path_or_table, np.zeros(3, np.float32), np.ones(3, np.float32)
    n = t.shape[0]; x = np.clip((img - dmin) / (dmax - dmin), 0, 1) * (n - 1)
    flat = x.reshape(-1, 3).T   # r, g, b coords
    coords = np.stack([flat[2], flat[1], flat[0]])   # table indexed [b, g, r]
    out = np.stack([map_coordinates(t[..., c], coords, order=1, mode="nearest") for c in range(3)], -1).reshape(img.shape)
    return img * (1 - mix) + out * mix if mix < 1 else out

def identity(n=33):
    v = np.linspace(0, 1, n, dtype=np.float32)
    b, g, r = np.meshgrid(v, v, v, indexing="ij")
    return np.stack([r, g, b], -1)

def base_for(tod):
    pin = json.load(open(PIN))["luts"]
    for k, m in pin.items():
        if not k.startswith("_") and tod in m["tods"]:
            return os.path.join(LIB, "luts", f"{k}.cube"), m["mix"], k
    return None, 0.0, None

def dg_path(tod):
    return os.path.join(LIB, "dg", f"DG_{tod}.cube")

def bake_dg(tod):
    """Dream Girl layer: our 撮影 grade (post.grade with the TOD's shadow hue) followed by the owner-approved
    base LUT at the pinned mix, baked into one 33^3 .cube."""
    import post
    grid = identity(33)
    g = post.grade_paint(grid.reshape(33*33, 33, 3), tod).reshape(33, 33, 33, 3)
    base, mix, name = base_for(tod)
    if base and os.path.exists(base):
        g = apply(g.reshape(-1, 1, 3), base, mix).reshape(33, 33, 33, 3)
    os.makedirs(os.path.join(LIB, "dg"), exist_ok=True)
    p = dg_path(tod); write_cube(p, np.clip(g, 0, 1), f"DG_{tod} (grade + {name} @ {mix})"); return p
