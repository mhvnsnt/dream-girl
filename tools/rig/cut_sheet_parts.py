#!/usr/bin/env python3
"""Sheet -> FLA/Harmony-style rig parts (shared, repeatable step for every character).

  python3 tools/rig/cut_sheet_parts.py rig/parts/specs/<spec>.json
  python3 tools/rig/cut_sheet_parts.py --import-kit tammy          # file the existing owner kit face pieces

For each view in the spec:
  1. BACKGROUND REMOVAL: the sheet's flat paper colour is measured on the view's
     border; alpha = soft ramp on colour distance (a 2-px matte edge, no AI).
     Sheet lines (floor rule / frame) that span the box are cleared; only the
     figure component (+ attached big pieces) is kept, so labels drop out.
  2. FULL-VIEW CUTOUT  <view>/<CHAR>_<VIEW>_full.png  (orthographic modelling
     reference + projection source for the 3D rig).
  3. PART SPLIT (where the spec lists parts): each part = its region (capsule
     along the limb, box, ellipse, or a colour class like the blue hair) ∩ the
     figure matte, assigned in z order so every pixel belongs to ONE part, then
     OVERLAP PADDING: each part is grown `pad` px into its parent inside the
     figure so joints never open a gap when rotated (classic cut-out practice).
  4. NAMING: <CHAR>_<VIEW>_<part>.png, view codes FR / TQ / SD / BK (house
     standard, rig/CHECKPOINT.md), sides L/R are the CHARACTER's sides.
  5. MANIFEST rig/parts/<char>/<view>/parts.json: per part file, sheet bbox,
     pivot (sheet px + part-local px), parent, z, pad, sha256; plus the source
     sheet path + sha256.  Consumers: tools/rig/build_cutout_rig_2d.py (2D) and
     tools/rig/build_tammy_rig.py / make_ref_planes.py (3D ortho references).
Deps: pillow, numpy, scipy.
"""
import hashlib
import json
import os
import shutil
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def colour_mask(rgb, name):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    if name == "blue":
        return (b > r + 25) & (b > 70) & (b > g + 10)
    raise ValueError(name)


def capsule_mask(shape, x0, y0, x1, y1, r):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    p = np.stack([xx - x0, yy - y0], -1).astype(float)
    d = np.array([x1 - x0, y1 - y0], float)
    t = np.clip((p @ d) / max(d @ d, 1e-6), 0, 1)
    q = p - t[..., None] * d
    return np.hypot(q[..., 0], q[..., 1]) <= r


def matte(view_rgb, tol):
    h, w = view_rgb.shape[:2]
    border = np.concatenate([view_rgb[0], view_rgb[-1], view_rgb[:, 0], view_rgb[:, -1]])
    bg = np.median(border, 0)
    d = np.abs(view_rgb - bg).sum(-1)
    alpha = np.clip((d - tol * 0.5) / tol, 0, 1)
    fg = alpha > 0.5
    # clear sheet rules: THIN lines (<=4 px) spanning >=90% of the box (floor rule, frame)
    rowf, colf = fg.mean(1), fg.mean(0)
    for y in np.where(rowf > 0.9)[0]:
        if rowf[max(0, y - 5)] < 0.5 or rowf[min(h - 1, y + 5)] < 0.5:
            fg[y] = False
            alpha[y] = 0
    for x in np.where(colf > 0.9)[0]:
        if colf[max(0, x - 5)] < 0.5 or colf[min(w - 1, x + 5)] < 0.5:
            fg[:, x] = False
            alpha[:, x] = 0
    lab, n = ndimage.label(fg)
    if n == 0:
        return alpha * 0, bg
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    main = int(np.argmax(sizes)) + 1
    keep = lab == main
    near = ndimage.binary_dilation(keep, iterations=6)
    for i, s in enumerate(sizes):
        if s > 1500 and (near & (lab == i + 1)).any():
            keep |= lab == i + 1
    # interior holes: small ones are paper-coloured paint (filigree, eye whites) -> opaque;
    # big ones are real gaps (between arm and body) -> stay transparent
    holes = ndimage.binary_fill_holes(keep) & ~keep
    hl, hn = ndimage.label(holes)
    if hn:
        hs = ndimage.sum(holes, hl, range(1, hn + 1))
        small = np.isin(hl, np.where(hs < 400)[0] + 1)
        keep |= small
        alpha = np.where(small, 1.0, alpha)
    alpha = np.where(ndimage.binary_erosion(keep, iterations=2), 1.0, alpha)   # solid paint inside; soft matte only on the rim
    soft = ndimage.binary_dilation(keep, iterations=2)
    return np.where(soft, alpha, 0.0), bg


def cut(spec_path):
    spec = json.load(open(spec_path))
    char = spec["character"]
    sheet = os.path.join(REPO, spec["sheet"])
    im = np.array(Image.open(sheet).convert("RGB")).astype(np.float32)
    out_root = os.path.join(REPO, "rig", "parts", char)
    summary = {}
    for view, vs in spec["views"].items():
        x0, y0, x1, y1 = vs["box"]
        rgb = im[y0:y1, x0:x1]
        alpha, bg = matte(rgb, spec.get("bg_tolerance", 40))
        odir = os.path.join(out_root, view)
        os.makedirs(odir, exist_ok=True)
        full = np.dstack([rgb, alpha * 255]).astype(np.uint8)
        ys, xs = np.where(alpha > 0.5)
        bb = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
        fpath = os.path.join(odir, "%s_%s_full.png" % (char.upper(), view))
        Image.fromarray(full[bb[1]:bb[3], bb[0]:bb[2]], "RGBA").save(fpath, optimize=True)
        man = {"character": char, "view": view, "source_sheet": spec["sheet"], "source_sha256": sha(sheet),
               "view_box_sheet_px": vs["box"], "paper_rgb": [float(c) for c in bg],
               "full": {"file": os.path.basename(fpath), "bbox_sheet_px": [bb[0] + x0, bb[1] + y0, bb[2] + x0, bb[3] + y0],
                        "sha256": sha(fpath),
                        "figure_height_px": bb[3] - bb[1], "figure_width_px": bb[2] - bb[0]},
               "parts": []}
        fig = alpha > 0.5
        owner = np.full(fig.shape, -1, int)
        masks = {}
        # claim order: colour classes (hair), limbs (capsules), head, then boxes; a part's "claim" overrides; ties -> higher z first
        rank = {"colour": 0, "capsule": 1, "ellipse": 2, "box": 3}
        parts = sorted(vs.get("parts", []), key=lambda p: (p.get("claim", rank[p["kind"]]), -p["z"]))
        claimed = np.zeros(fig.shape, bool)
        order = []
        for p in parts:
            k = p["kind"]
            if k == "capsule":
                c = p["capsule"]
                m = capsule_mask(fig.shape, c[0] - x0, c[1] - y0, c[2] - x0, c[3] - y0, c[4])
            elif k == "box":
                b = p["box"]
                m = np.zeros(fig.shape, bool)
                m[max(0, b[1] - y0):b[3] - y0, max(0, b[0] - x0):b[2] - x0] = True
            elif k == "ellipse":
                cx, cy, rx, ry = p["ellipse"]
                yy, xx = np.mgrid[0:fig.shape[0], 0:fig.shape[1]]
                m = ((xx - (cx - x0)) / rx) ** 2 + ((yy - (cy - y0)) / ry) ** 2 <= 1
            elif k == "colour":
                m = colour_mask(rgb, p["colour"])
                if "within" in p:
                    w_ = p["within"]
                    box = np.zeros(fig.shape, bool)
                    box[w_[1] - y0:w_[3] - y0, w_[0] - x0:w_[2] - x0] = True
                    m &= box
            else:
                raise ValueError(k)
            m = m & fig & ~claimed
            claimed |= m
            masks[p["name"]] = m
            order.append(p)
        # unclaimed figure pixels -> nearest claimed part (no pixel is lost)
        if order:
            left = fig & ~claimed
            if left.any():
                lab = np.zeros(fig.shape, int)
                for i, p in enumerate(order):
                    lab[masks[p["name"]]] = i + 1
                _, (iy, ix) = ndimage.distance_transform_edt(lab == 0, return_indices=True)
                near = lab[iy, ix]
                for i, p in enumerate(order):
                    masks[p["name"]] |= left & (near == i + 1)
        pad = spec.get("overlap_pad_px", 6)
        for p in order:
            m = masks[p["name"]]
            par = p.get("parent")
            if par in masks:     # overlap padding into the parent only, inside the figure
                grow = ndimage.binary_dilation(m, iterations=pad) & masks[par] & fig
                m = m | grow
            if not m.any():
                continue
            ys, xs = np.where(m)
            b = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
            a = np.where(m, alpha, 0)[b[1]:b[3], b[0]:b[2]]
            piece = np.dstack([rgb[b[1]:b[3], b[0]:b[2]], a * 255]).astype(np.uint8)
            fn = "%s_%s_%s.png" % (char.upper(), view, p["name"])
            pp = os.path.join(odir, fn)
            Image.fromarray(piece, "RGBA").save(pp, optimize=True)
            pv = p["pivot"]
            man["parts"].append({"name": p["name"], "file": fn, "parent": p.get("parent"), "z": p["z"], "pad_px": pad if par in masks else 0,
                                 "bbox_sheet_px": [b[0] + x0, b[1] + y0, b[2] + x0, b[3] + y0],
                                 "pivot_sheet_px": pv, "pivot_local_px": [pv[0] - (b[0] + x0), pv[1] - (b[1] + y0)],
                                 "pixels": int(m.sum()), "sha256": sha(pp)})
        man["status"] = "split into %d parts" % len(man["parts"]) if man["parts"] else "FULL-VIEW CUTOUT ONLY (part split for this view not specced yet)"
        json.dump(man, open(os.path.join(odir, "parts.json"), "w"), indent=1)
        summary[view] = man["status"]
        print(view, man["status"], "->", odir)
    return summary


def import_kit(char):
    """file the existing owner rig-kit face pieces (already cut in pieces-v2) under rig/parts/<char>/KIT/"""
    src = os.path.join(REPO, "episodes/ep01/cut001r-tammy-puppet/pieces-v2/kit")
    odir = os.path.join(REPO, "rig/parts", char, "KIT")
    os.makedirs(odir, exist_ok=True)
    man = {"character": char, "view": "KIT", "source_sheet": "designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg",
           "note": "re-used, not re-cut: pieces extracted by episodes/ep01/cut001r-tammy-puppet/pieces-v2/build_kit.py", "parts": []}
    for f in sorted(os.listdir(src)):
        if not f.endswith(".png") or f == "mouths.png":
            continue
        fn = "%s_KIT_%s" % (char.upper(), f)
        shutil.copy(os.path.join(src, f), os.path.join(odir, fn))
        im = Image.open(os.path.join(odir, fn))
        man["parts"].append({"name": f[:-4], "file": fn, "size_px": im.size, "pivot_local_px": [im.width / 2, im.height / 2],
                             "sha256": sha(os.path.join(odir, fn))})
    json.dump(man, open(os.path.join(odir, "parts.json"), "w"), indent=1)
    print("KIT: filed", len(man["parts"]), "owner kit pieces ->", odir)


if __name__ == "__main__":
    if sys.argv[1] == "--import-kit":
        import_kit(sys.argv[2])
    else:
        cut(sys.argv[1])
