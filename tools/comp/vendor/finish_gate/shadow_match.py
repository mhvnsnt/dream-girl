#!/usr/bin/env python3
"""PIN-006 measurer — shadow_match (ADVISORY; the clause is an owner
gate with numbers attached, never a mechanical pass/fail).

The no-baked-shadows rule puts shadows in the composite stage, where
they must match the scene's light and ground and respond to the
character's height. What is mechanical here, measured per clip:

  - shadow area and darkness (ground-reference-relative) per frame
    in the ground band under the character;
  - edge softness: mean image gradient along the shadow's boundary
    (a hard ellipse has a steep boundary; a plate-matched shadow is
    soft);
  - colour: the shadow's mean (R-B) vs the plate's own darkest
    background regions (a neutral-black blob on a warm plate shows
    up as a warmth mismatch);
  - height response: Pearson correlation between the character's
    height above its grounded baseline and (a) shadow area,
    (b) shadow darkness. A constant sticker shadow scores ~0 on
    both; a responsive shadow shrinks and lightens as the character
    rises.

The numbers ship in the owner packet; the verdict is the owner's.

Standalone: python3 shadow_match.py <video> --masks DIR
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import extract_frames, load_grey, load_rgb, load_masks, mask_bbox


def _corr(a: np.ndarray, b: np.ndarray) -> float:
    if a.std() < 1e-9 or b.std() < 1e-9:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def analyse(artifact: Path, scratch: Path, masks_dir: str) -> dict:
    files = extract_frames(artifact, scratch / f"frames_{artifact.stem}")
    n = len(files)
    masks = load_masks(masks_dir, n)
    if masks is None:
        raise RuntimeError("shadow_match needs per-frame character masks")
    bboxes = [mask_bbox(m) for m in masks]
    baseline = max(b[3] for b in bboxes if b)
    med_h = float(np.median([b[3] - b[1] for b in bboxes if b]))
    areas, darks, gaps, softs, warm_s, warm_p = [], [], [], [], [], []
    for t in range(n):
        grey = load_grey(files[t])
        h, w = grey.shape
        bb = bboxes[t]
        if bb is None:
            continue
        y0 = max(0, baseline - 6)
        y1 = min(h, baseline + 72)
        pad = int(0.15 * (bb[2] - bb[0]))
        x0 = max(0, bb[0] - pad)
        x1 = min(w, bb[2] + pad)
        band = grey[y0:y1, :].astype(np.float32)
        ground_ref = float(np.median(band))
        sub = grey[y0:y1, x0:x1].astype(np.float32)
        cmask = masks[t][y0:y1, x0:x1]
        shadow = (sub < ground_ref - 35) & (cmask == 0)
        colcount = shadow.sum(axis=0)
        shadow &= colcount[np.newaxis, :] >= 3
        area = int(shadow.sum())
        areas.append(area)
        gaps.append(baseline - bb[3])
        if area >= 30:
            darks.append(ground_ref - float(sub[shadow].mean()))
            if t % 2 == 0:
                gy, gx = np.gradient(sub)
                grad = np.abs(gx) + np.abs(gy)
                er = shadow.copy()
                er[1:, :] &= shadow[:-1, :]
                er[:-1, :] &= shadow[1:, :]
                er[:, 1:] &= shadow[:, :-1]
                er[:, :-1] &= shadow[:, 1:]
                bnd = shadow & ~er
                if bnd.sum() > 10:
                    softs.append(float(grad[bnd].mean()))
                rgb = load_rgb(files[t])[y0:y1, x0:x1].astype(np.float32)
                warm_s.append(float(rgb[..., 0][shadow].mean()
                                    - rgb[..., 2][shadow].mean()))
                full = load_rgb(files[t]).astype(np.float32)
                bg = full[masks[t] == 0]
                lum = bg.sum(axis=1)
                dark_bg = bg[lum <= np.percentile(lum, 5)]
                if len(dark_bg) > 50:
                    warm_p.append(float(dark_bg[:, 0].mean()
                                        - dark_bg[:, 2].mean()))
        else:
            darks.append(0.0)
    areas_a = np.array(areas, dtype=np.float32)
    darks_a = np.array(darks, dtype=np.float32)
    gaps_a = np.array(gaps, dtype=np.float32)
    return {
        "baseline_ground_y": baseline,
        "median_shadow_area_px": float(np.median(areas_a)),
        "median_darkness_below_ground": float(np.median(darks_a)),
        "edge_gradient_mean": float(np.mean(softs)) if softs else 0.0,
        "shadow_warmth_RminusB": float(np.mean(warm_s)) if warm_s else 0.0,
        "plate_dark_warmth_RminusB": float(np.mean(warm_p)) if warm_p else 0.0,
        "corr_gap_area": _corr(gaps_a, areas_a),
        "corr_gap_darkness": _corr(gaps_a, darks_a),
        "char_median_height_px": med_h,
    }


def measure(artifact: Path, params: dict, scratch: Path):
    if not params.get("masks_dir"):
        return ("UNVERIFIED", "shadow_match: no masks_dir in clause params",
                "tools/shadow_match.py")
    try:
        r = analyse(artifact, scratch, params["masks_dir"])
    except Exception as e:  # noqa: BLE001
        return "FAIL", f"shadow_match error: {e}", "tools/shadow_match.py"
    measured = (f"ADVISORY shadow_match: area {r['median_shadow_area_px']:.0f}px, "
                f"darkness {r['median_darkness_below_ground']:.1f} below ground, "
                f"edge gradient {r['edge_gradient_mean']:.1f} (lower=softer), "
                f"warmth shadow {r['shadow_warmth_RminusB']:+.1f} vs plate-dark "
                f"{r['plate_dark_warmth_RminusB']:+.1f}, height response "
                f"corr(area) {r['corr_gap_area']:+.2f} / corr(darkness) "
                f"{r['corr_gap_darkness']:+.2f} — owner judges")
    return "OWNER", measured, "tools/shadow_match.py"


if __name__ == "__main__":
    import json
    art = Path(sys.argv[1])
    md = sys.argv[sys.argv.index("--masks") + 1]
    scr = Path(__file__).resolve().parent.parent / "scratch" / "standalone-shadow"
    print(json.dumps(analyse(art, scr, md), indent=1))
