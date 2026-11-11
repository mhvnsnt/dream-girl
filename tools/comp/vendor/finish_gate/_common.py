#!/usr/bin/env python3
"""Shared helpers for the finish-gate pin measurers (PIN-004..007).

numpy + PIL only — the verifier runs under the system python (same
interpreter as the built-in bg_presence measurer), which has no cv2.
Frames are pulled with ffmpeg, exactly like bg_presence does.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def extract_frames(artifact: Path, dest: Path) -> list[Path]:
    """Extract every frame of `artifact` as PNG into dest (cached).

    The cache is only trusted when a `.complete` marker exists:
    a run killed mid-extraction otherwise leaves a partial frame
    set that later runs silently reuse — that exact failure halved
    a bg_life calibration measurement on 2026-10-28 (an aborted
    experiment's truncated cache read as a quieter background).
    Marker absent = wipe and re-extract."""
    dest.mkdir(parents=True, exist_ok=True)
    marker = dest / ".complete"
    existing = sorted(dest.glob("f*.png"))
    if existing and marker.exists():
        return existing
    for p in existing:
        p.unlink()
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(artifact),
           str(dest / "f%04d.png")]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"ffmpeg frame extract failed: {p.stderr[-300:]}")
    marker.write_text("ok\n")
    return sorted(dest.glob("f*.png"))


def load_grey(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("L")).astype(np.int16)


def load_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB")).astype(np.int16)


def load_masks(masks_dir: str | None, n: int) -> list[np.ndarray] | None:
    """Per-frame character masks (uint8 0/1), motion-gates convention:
    PNGs sorted by name, alpha channel (or channel 0) > 10 = character."""
    if not masks_dir:
        return None
    files = sorted(Path(masks_dir).glob("*.png"))
    if not files:
        return None
    out = []
    for p in files[:n]:
        m = np.asarray(Image.open(p))
        if m.ndim == 3:
            m = m[..., 3] if m.shape[2] == 4 else m[..., 0]
        out.append((m > 10).astype(np.uint8))
    return out


def dilate(mask: np.ndarray, size: int = 13) -> np.ndarray:
    im = Image.fromarray((mask * 255).astype(np.uint8)).filter(
        ImageFilter.MaxFilter(size))
    return (np.asarray(im) > 0).astype(np.uint8)


def erode(mask: np.ndarray, size: int = 3) -> np.ndarray:
    im = Image.fromarray((mask * 255).astype(np.uint8)).filter(
        ImageFilter.MinFilter(size))
    return (np.asarray(im) > 0).astype(np.uint8)


def mask_bbox(mask: np.ndarray) -> tuple[int, int, int, int] | None:
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def thresholds(section: str) -> dict:
    """Read a section of gates/thresholds.json (calibration of record)."""
    import json
    here = Path(__file__).resolve().parent.parent
    data = json.loads((here / "gates" / "thresholds.json").read_text())
    return data.get(section, {})


def label_components(mask: np.ndarray) -> list[dict]:
    """Connected components (4-connectivity) of a boolean mask.
    Returns [{area, x0, y0, x1, y1, cx, cy}] sorted by area desc."""
    h, w = mask.shape
    lab = np.zeros((h, w), np.int32)
    parent = [0]

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    cur = 0
    for y in range(h):
        for x in np.nonzero(mask[y])[0]:
            left = lab[y, x - 1] if x > 0 else 0
            up = lab[y - 1, x] if y > 0 else 0
            if left == 0 and up == 0:
                cur += 1
                parent.append(cur)
                lab[y, x] = cur
            elif up == 0:
                lab[y, x] = find(left)
            elif left == 0:
                lab[y, x] = find(up)
            else:
                a, b = find(left), find(up)
                if a == b:
                    lab[y, x] = a
                else:
                    parent[max(a, b)] = min(a, b)
                    lab[y, x] = min(a, b)
    if cur == 0:
        return []
    roots = np.array([find(i) for i in range(cur + 1)])
    flat = roots[lab]
    out = []
    for r in np.unique(flat):
        if r == 0:
            continue
        ys, xs = np.nonzero(flat == r)
        out.append({"area": int(len(xs)), "x0": int(xs.min()),
                    "y0": int(ys.min()), "x1": int(xs.max()) + 1,
                    "y1": int(ys.max()) + 1,
                    "cx": float(xs.mean()), "cy": float(ys.mean())})
    out.sort(key=lambda c: -c["area"])
    return out
