#!/usr/bin/env python3
"""PIN-007 measurer — integration_grade (ADVISORY; owner gate with
numbers attached, never a mechanical pass/fail).

Whether a character sits IN the world or reads as pasted onto it is
a judgement call — but its physical correlates are measurable:

  - edge hardness ratio: mean image gradient across the character's
    outline band vs the mean gradient of the background's own
    strongest edges. A cutout whose edge is much harder than anything
    the plate itself contains reads as pasted on.
  - outline ink: mean luminance of the 2px inner outline band vs
    the character's deep interior — a thick near-black contour that
    the plate's rendering never uses shows up here.
  - aliasing ratio: high-frequency energy (deviation from a blurred
    self) along the outline vs along the plate's strong edges — a
    stair-stepped cutout edge carries excess axis-aligned high
    frequency the painted plate does not.

Numbers ship in the owner packet; the verdict is the owner's.

Standalone: python3 integration_grade.py <video> --masks DIR
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import dilate, erode, extract_frames, load_grey, load_masks


def analyse(artifact: Path, scratch: Path, masks_dir: str,
            sample_every: int = 4) -> dict:
    files = extract_frames(artifact, scratch / f"frames_{artifact.stem}")
    n = len(files)
    masks = load_masks(masks_dir, n)
    if masks is None:
        raise RuntimeError("integration_grade needs per-frame character masks")
    edge_ratios, inks, alias_ratios = [], [], []
    for t in range(0, n, sample_every):
        grey = load_grey(files[t]).astype(np.float32)
        m = masks[t]
        if m.sum() < 500:
            continue
        gy, gx = np.gradient(grey)
        grad = np.abs(gx) + np.abs(gy)
        inner = (m & (1 - erode(m, 5))).astype(bool)
        interior = erode(m, 15).astype(bool)
        bg = (1 - dilate(m, 13)).astype(bool)
        if inner.sum() < 50 or interior.sum() < 50 or bg.sum() < 500:
            continue
        char_edge = float(grad[inner].mean())
        bg_grad = grad[bg]
        strong = bg_grad[bg_grad >= np.percentile(bg_grad, 95)]
        bg_strong = float(strong.mean()) if strong.size else 0.0
        if bg_strong > 0:
            edge_ratios.append(char_edge / bg_strong)
        inks.append((float(grey[inner].mean()), float(grey[interior].mean())))
        blur = np.asarray(Image.open(files[t]).convert("L").filter(
            ImageFilter.GaussianBlur(1)).resize(
            (grey.shape[1], grey.shape[0]))).astype(np.float32)
        hf = np.abs(grey - blur)
        bsel = bg & (grad >= np.percentile(bg_grad, 95))
        if bsel.sum() > 50 and hf[inner].size:
            alias_ratios.append(float(hf[inner].mean())
                                / max(1e-6, float(hf[bsel].mean())))
    return {
        "edge_hardness_ratio_median": float(np.median(edge_ratios)) if edge_ratios else 0.0,
        "outline_ink_luminance_median": float(np.median([a for a, _ in inks])) if inks else 0.0,
        "interior_luminance_median": float(np.median([b for _, b in inks])) if inks else 0.0,
        "aliasing_ratio_median": float(np.median(alias_ratios)) if alias_ratios else 0.0,
        "frames_sampled": len(edge_ratios),
    }


def measure(artifact: Path, params: dict, scratch: Path):
    if not params.get("masks_dir"):
        return ("UNVERIFIED", "integration_grade: no masks_dir in clause params",
                "tools/integration_grade.py")
    try:
        r = analyse(artifact, scratch, params["masks_dir"])
    except Exception as e:  # noqa: BLE001
        return "FAIL", f"integration_grade error: {e}", "tools/integration_grade.py"
    measured = (f"ADVISORY integration_grade: edge hardness "
                f"{r['edge_hardness_ratio_median']:.2f}x plate strong edges, "
                f"outline ink lum {r['outline_ink_luminance_median']:.0f} vs "
                f"interior {r['interior_luminance_median']:.0f}, aliasing "
                f"{r['aliasing_ratio_median']:.2f}x plate — owner judges")
    return "OWNER", measured, "tools/integration_grade.py"


if __name__ == "__main__":
    import json
    art = Path(sys.argv[1])
    md = sys.argv[sys.argv.index("--masks") + 1]
    scr = Path(__file__).resolve().parent.parent / "scratch" / "standalone-integration"
    print(json.dumps(analyse(art, scr, md), indent=1))
