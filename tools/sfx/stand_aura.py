#!/usr/bin/env python3
"""
stand_aura.py — Dream Girl Stand aura / power effects.

Generates animated power overlays for Dream Girl's anime powers:
  - aura:   Quezada's spectral light-body (blue + red Stand forms)
  - burst:  transformation flash (Ozzie #BEAUWAY -> #DEADBEAU, Stand awakening)
  - rings:  awakening shockwave (Stand forming, power activating)
  - beam:   pointing energy (Quezada's point, Stand reaching)

Adapted from Cape Jones production/pipeline/energy_blast.py (wrist blasters).
The METHOD transfers (procedural cv2/numpy, grow/sustain/fade envelope,
screen-blend composite, deterministic seed). The POWERS are Dream Girl's:
Quezada's blue + red spectral light-bodies, Ozzie's transformation,
Montray's skate energy. No Cape Jones canon, no wrist blasters.

Colors follow Dream Girl canon:
  - Quezada Stand BLUE: bright spectral blue (#2E7FFF-ish, full color on B&W/pink world)
  - Quezada Stand RED:  intense spectral red (#FF2E2E-ish, full color on B&W/pink world)
  - Core: pure white (#FFFFFF)
  - Transformation: pink wash (diary pink #F0C8CB) + white flash

Usage:
    # Stand aura overlay (blue), 2s @ 24fps, standalone
    python3 stand_aura.py --type aura --color blue --duration 2.0 --output aura_blue.mp4

    # Transformation burst, composite onto a video
    python3 stand_aura.py --type burst --duration 1.0 --base input.mp4 --output out.mp4

    # Awakening rings
    python3 stand_aura.py --type rings --duration 1.5 --output rings.mp4
"""

import argparse
import cv2
import numpy as np
import subprocess
import os
import math
import random

# Dream Girl Stand colors (BGR for cv2). Full color per selective-color type (a).
STAND_BLUE = (255, 127, 46)    # bright spectral blue
STAND_RED = (46, 46, 255)      # intense spectral red
STAND_PINK = (203, 200, 240)   # diary pink (BGR of #F0C8CB)
WHITE = (255, 255, 255)


def _aura_body(w, h, t, duration, color_bgr, cx=None, cy=None):
    """Spectral humanoid aura: a glowing body-shaped glow that breathes.

    The aura is drawn as a vertical elongated glow (head + torso + arms suggestion)
    with a bright core and a colored corona, pulsing on a slow breathe.
    It does NOT draw a literal body — it is the light-body's glow field.
    The character art sits on top of this in compositing.
    """
    frame = np.zeros((h, w, 4), dtype=np.uint8)
    cx = cx or w // 2
    cy = cy or h // 2

    # Envelope: fade in, sustain, fade out
    fade_in = min(1.0, t / 0.5)
    fade_out = 1.0 if t < duration - 0.5 else max(0, (duration - t) / 0.5)
    intensity = fade_in * fade_out
    if intensity <= 0:
        return frame

    # Breathe: slow pulse (the Stand breathing)
    breathe = 1.0 + 0.06 * math.sin(t * 2 * math.pi * 0.8)
    # Flicker: fast shimmer
    flicker = 0.9 + 0.1 * math.sin(t * 47) * math.sin(t * 31)

    # Aura body: tall ellipse (head + torso), wider at shoulders
    # Alphas boosted so the Stand reads BRIGHT spectral blue/red, not dark navy,
    # even when previewed on black. (In screen-blend composite onto video it reads brighter still.)
    body_h = int(h * 0.55 * breathe)
    body_w = int(w * 0.22 * breathe)
    # Corona (colored, large, soft)
    cv2.ellipse(frame, (cx, cy), (body_w, body_h),
                0, 0, 360, color_bgr + (int(160 * intensity * flicker),), -1)
    cv2.ellipse(frame, (cx, cy), (int(body_w * 0.7), int(body_h * 0.8)),
                0, 0, 360, color_bgr + (int(210 * intensity * flicker),), -1)
    # Core (white, tighter)
    cv2.ellipse(frame, (cx, cy), (int(body_w * 0.4), int(body_h * 0.6)),
                0, 0, 360, WHITE + (int(235 * intensity * flicker),), -1)
    # Head glow (small bright orb at top of body)
    head_y = cy - int(body_h * 0.75)
    cv2.circle(frame, (cx, head_y), int(body_w * 0.35),
               WHITE + (int(240 * intensity * flicker),), -1)
    cv2.circle(frame, (cx, head_y), int(body_w * 0.55),
               color_bgr + (int(200 * intensity * flicker),), -1)

    # Rising wisps (small sparks drifting up from the aura)
    rng = random.Random(int(t * 24) + 7)
    for _ in range(10):
        wx = cx + rng.randint(-body_w, body_w)
        wy = cy + rng.randint(-body_h, body_h)
        wr = rng.randint(2, 5)
        cv2.circle(frame, (wx, wy), wr,
                   WHITE + (int(180 * intensity),), -1)
    return frame


def _burst_frame(w, h, t, duration, color_bgr, cx=None, cy=None):
    """Transformation flash: radial burst, white core + color mid + pink outer."""
    frame = np.zeros((h, w, 4), dtype=np.uint8)
    cx = cx or w // 2
    cy = cy or h // 2
    progress = t / duration
    max_r = int(min(w, h) * 0.5 * min(1.0, progress * 3))
    alpha = int(255 * (1 - progress))
    if max_r > 0 and alpha > 0:
        cv2.circle(frame, (cx, cy), max_r, WHITE + (alpha,), -1)
        cv2.circle(frame, (cx, cy), int(max_r * 1.3),
                   color_bgr + (alpha // 2,), -1)
        cv2.circle(frame, (cx, cy), int(max_r * 1.6),
                   STAND_PINK + (alpha // 3,), -1)
    n_rays = 12
    for i in range(n_rays):
        ang = (2 * math.pi * i / n_rays) + t * 2
        x2 = int(cx + math.cos(ang) * max_r * 1.8)
        y2 = int(cy + math.sin(ang) * max_r * 1.8)
        cv2.line(frame, (cx, cy), (x2, y2), WHITE + (alpha // 2,), 3)
    return frame


def _rings_frame(w, h, t, duration, color_bgr, cx=None, cy=None):
    """Awakening shockwave: expanding rings."""
    frame = np.zeros((h, w, 4), dtype=np.uint8)
    cx = cx or w // 2
    cy = cy or h // 2
    n_rings = 3
    for i in range(n_rings):
        phase = (t / duration * n_rings - i / n_rings) % 1.0
        radius = int(phase * min(w, h) * 0.4)
        alpha = int(255 * (1 - phase) * 0.9)
        if radius > 2 and alpha > 0:
            cv2.circle(frame, (cx, cy), radius, WHITE + (alpha,), 4)
            cv2.circle(frame, (cx, cy), radius, color_bgr + (alpha // 2,), 10)
    return frame


def _beam_frame(w, h, t, duration, color_bgr, angle_deg=0):
    """Pointing energy: a beam from the pointing hand outward."""
    frame = np.zeros((h, w, 4), dtype=np.uint8)
    grow = min(1.0, t / 0.3)
    fade = 1.0 if t < duration - 0.3 else max(0, (duration - t) / 0.3)
    intensity = grow * fade
    if intensity <= 0:
        return frame
    cx, cy = w // 4, h // 2
    beam_len = int(w * 0.7 * grow)
    flicker = 0.85 + 0.15 * math.sin(t * 50) * math.sin(t * 37)
    core_w = int(12 + 4 * math.sin(t * 40))
    cv2.rectangle(frame, (cx, cy - core_w // 2), (cx + beam_len, cy + core_w // 2),
                  WHITE + (int(200 * intensity * flicker),), -1)
    corona_w = core_w * 3
    cv2.rectangle(frame, (cx, cy - corona_w // 2), (cx + beam_len, cy + corona_w // 2),
                  color_bgr + (int(60 * intensity * flicker),), -1)
    flash_r = int(30 + 15 * math.sin(t * 60))
    cv2.circle(frame, (cx, cy), flash_r, WHITE + (int(255 * intensity),), -1)
    cv2.circle(frame, (cx, cy), flash_r + 15, color_bgr + (int(150 * intensity),), -1)
    if angle_deg != 0:
        M = cv2.getRotationMatrix2D((cx, cy), angle_deg, 1.0)
        frame = cv2.warpAffine(frame, M, (w, h))
    return frame


def composite_onto_base(fx_frame, base_frame, x, y):
    """Composite fx BGRA onto base BGR at position (x, y = fx origin)."""
    bh, bw = fx_frame.shape[:2]
    hh, ww = base_frame.shape[:2]
    ox = x - bw // 2
    oy = y - bh // 2
    x1 = max(0, ox); y1 = max(0, oy)
    x2 = min(ww, ox + bw); y2 = min(hh, oy + bh)
    if x2 <= x1 or y2 <= y1:
        return base_frame
    bx1, by1 = x1 - ox, y1 - oy
    bx2, by2 = bx1 + (x2 - x1), by1 + (y2 - y1)
    fx_roi = fx_frame[by1:by2, bx1:bx2]
    base_roi = base_frame[y1:y2, x1:x2].astype(np.float32)
    alpha = fx_roi[:, :, 3:4].astype(np.float32) / 255.0
    fx_bgr = fx_roi[:, :, :3].astype(np.float32)
    blended = 255 - (255 - base_roi) * (255 - fx_bgr) / 255
    result_roi = blended * alpha + base_roi * (1 - alpha)
    output = base_frame.copy()
    output[y1:y2, x1:x2] = np.clip(result_roi, 0, 255).astype(np.uint8)
    return output


COLORS = {"blue": STAND_BLUE, "red": STAND_RED, "pink": STAND_PINK, "white": WHITE}


def main():
    ap = argparse.ArgumentParser(description="Dream Girl Stand aura / power effects")
    ap.add_argument("--type", default="aura", choices=["aura", "burst", "rings", "beam"])
    ap.add_argument("--color", default="blue", choices=list(COLORS))
    ap.add_argument("--duration", type=float, default=2.0)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=1280)
    ap.add_argument("--output", required=True)
    ap.add_argument("--base", default=None, help="Base video to composite onto")
    ap.add_argument("--x", type=int, default=None)
    ap.add_argument("--y", type=int, default=None)
    ap.add_argument("--angle", type=float, default=0)
    args = ap.parse_args()

    random.seed(42)
    color = COLORS[args.color]
    generators = {
        "aura": lambda w, h, t, d: _aura_body(w, h, t, d, color),
        "burst": lambda w, h, t, d: _burst_frame(w, h, t, d, color),
        "rings": lambda w, h, t, d: _rings_frame(w, h, t, d, color),
        "beam": lambda w, h, t, d: _beam_frame(w, h, t, d, color, args.angle),
    }
    gen = generators[args.type]
    n_frames = int(args.duration * args.fps)

    base_frames = None
    if args.base:
        cap = cv2.VideoCapture(args.base)
        base_frames = []
        while True:
            ret, f = cap.read()
            if not ret:
                break
            base_frames.append(f)
        cap.release()
        while len(base_frames) < n_frames:
            base_frames.extend(base_frames)
        base_frames = base_frames[:n_frames]
        args.width = base_frames[0].shape[1]
        args.height = base_frames[0].shape[0]
        if args.x is None:
            args.x = args.width // 2
        if args.y is None:
            args.y = args.height // 2

    work_dir = os.path.expanduser("~/workspace/tmp/stand_aura_frames")
    os.makedirs(work_dir, exist_ok=True)
    print(f"Rendering {n_frames} {args.type}/{args.color} frames...", flush=True)
    for i in range(n_frames):
        t = i / args.fps
        fx = gen(args.width, args.height, t, args.duration)
        if base_frames is not None:
            frame = composite_onto_base(fx, base_frames[i], args.x, args.y)
        else:
            b, g, r, a = cv2.split(fx)
            alpha = a.astype(np.float32) / 255
            frame = np.zeros((args.height, args.width, 3), dtype=np.uint8)
            for c, ch in enumerate([b, g, r]):
                frame[:, :, c] = (ch.astype(np.float32) * alpha).astype(np.uint8)
        cv2.imwrite(f"{work_dir}/f{i:05d}.png", frame)

    cmd = ["ffmpeg", "-y", "-v", "error",
           "-framerate", str(args.fps), "-i", f"{work_dir}/f%05d.png",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", args.output]
    subprocess.run(cmd, check=True)
    import shutil
    shutil.rmtree(work_dir)
    print(f"Done: {args.output}")


if __name__ == "__main__":
    main()
