#!/usr/bin/env python3
"""
check_flash.py — Photosensitivity flash check for Dream Girl clips.

Implements WCAG 2.1 Success Criterion 2.3.1 ("Three Flashes or Below
Threshold") as a measurable, repeatable test, plus the Japan broadcast
limits that came out of the 1997 Pokemon incident.

Definitions (WCAG 2.1 Understanding SC 2.3.1, w3c.github.io/wcag21/
understanding/three-flashes-or-below-threshold.html):
- A GENERAL FLASH is a pair of opposing changes in relative luminance of
  10% or more of the maximum relative luminance, where the relative
  luminance of the darker image is below 0.80.
- A RED FLASH is a pair of opposing transitions involving a saturated red,
  where saturated red means R/(R+G+B) >= 0.8 and the change in
  (R-G-B)x320 is > 20 for both transitions (Harding-Binnie definition).
- Content PASSES if, in any one-second period, there are no more than
  three general flashes and/or no more than three red flashes, OR the
  combined area of flashes occurring concurrently occupies no more than
  0.006 steradians (25% of any 10-degree visual field).
- A transition is the change between adjacent peaks and valleys in the
  luminance (or red) signal over time. A flash is two opposing transitions.

Japan broadcast limits (post-Pokemon Shock, 1997):
- Saturated red: no more than 3 flashes per second.
- Any colour: no more than 5 flashes per second.
- No flash sequence longer than 2 seconds.

Method (this script):
- Every frame is downscaled (max dimension 320 px) and reduced to three
  per-frame signals: mean relative luminance L, saturated-red pixel
  fraction, and red magnitude mean(max(0,(R-G-B))*320) over saturated-red
  pixels.
- Peaks/valleys are found in each signal with a 0.02 noise deadband so
  codec noise is not counted as a flash.
- Flashes are counted in every rolling 1-second window (step 1 frame);
  the worst window is reported with timestamps.
- Flash AREA is the fraction of pixels whose per-pixel relative luminance
  changes by >= 0.10 between consecutive frames; the max over the clip is
  reported. WCAG's 25% area allowance is applied to the worst window.
- A "jumpiness" stat (mean per-frame pixel change) is also reported. It
  is NOT a seizure metric; it characterises how choppy the motion reads.
  Do not conflate it with the flash verdict.

Usage:
    python3 check_flash.py <clip.mp4> [--json out.json] [--downscale 320]
    python3 check_flash.py --batch <clip1> <clip2> ... [--json out.json]

Exit code: 0 if the clip passes both WCAG and Japan limits, 1 if it
fails either, 2 on error.
"""

import argparse
import json
import sys

import cv2
import numpy as np

# --- WCAG 2.3.1 constants -------------------------------------------------
LUM_DELTA = 0.10        # general flash: opposing luminance change >= 10%
LUM_DARK_MAX = 0.80     # darker image of the pair must be below 0.80
RED_RATIO = 0.8         # saturated red: R/(R+G+B) >= 0.8
RED_MAG_DELTA = 20.0    # red flash: change in (R-G-B)x320 > 20
WCAG_MAX_FLASHES = 3    # per second, general and red separately
JAPAN_MAX_RED = 3       # per second, saturated red
JAPAN_MAX_ANY = 5       # per second, any colour
JAPAN_MAX_SEQ_S = 2.0   # no flash sequence longer than 2 seconds
AREA_LIMIT = 0.25       # 25% of a 10-degree visual field
NOISE_DEADBAND = 0.02   # ignore luminance reversals smaller than this


def srgb_to_linear(c):
    """sRGB 0..1 -> linear light, per the WCAG relative luminance definition."""
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def frame_signals(frame_bgr, size):
    """Per-frame signals from one BGR frame (uint8). Returns
    (mean_rel_lum, red_frac, red_mag, lum_map)."""
    small = cv2.resize(frame_bgr, (size, size), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB).astype(np.float64) / 255.0
    lin = srgb_to_linear(rgb)
    lum = 0.2126 * lin[:, :, 0] + 0.7152 * lin[:, :, 1] + 0.0722 * lin[:, :, 2]
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    total = r + g + b
    with np.errstate(invalid="ignore", divide="ignore"):
        ratio = np.where(total > 0, r / np.where(total > 0, total, 1.0), 0.0)
    sat_red = (ratio >= RED_RATIO) & (r > g) & (r > b)
    red_frac = float(sat_red.mean())
    if red_frac > 0:
        red_mag = float(np.mean(np.maximum(0.0, (r - g - b)[sat_red]) * 320.0))
    else:
        red_mag = 0.0
    return float(lum.mean()), red_frac, red_mag, lum


def find_extrema(series, deadband):
    """Return indices of peaks/valleys in a 1-D series, ignoring reversals
    smaller than deadband (codec noise). First and last frames included."""
    n = len(series)
    if n < 3:
        return list(range(n))
    extrema = [0]
    direction = 0  # +1 rising, -1 falling
    anchor = 0
    for i in range(1, n):
        d = series[i] - series[anchor]
        if direction == 0:
            if d > deadband:
                direction = 1
            elif d < -deadband:
                direction = -1
            else:
                continue
        if direction == 1 and series[i] < series[anchor] - deadband:
            extrema.append(anchor)
            direction = -1
        elif direction == -1 and series[i] > series[anchor] + deadband:
            extrema.append(anchor)
            direction = 1
        if (direction == 1 and series[i] > series[anchor]) or \
           (direction == -1 and series[i] < series[anchor]):
            anchor = i
    extrema.append(n - 1)
    # de-duplicate while preserving order
    out = []
    for e in extrema:
        if not out or out[-1] != e:
            out.append(e)
    return out


def count_flashes(series, extrema, fps, is_red, red_frac=None):
    """Count flashes (pairs of opposing transitions) from an extrema list.
    Returns list of (flash_start_frame, flash_end_frame, magnitude).
    A flash is ONE complete on-off cycle: a pair of opposing transitions
    grouped WITHOUT overlap, so a sustained oscillation at f Hz counts as
    f flashes per second (not 2f). Overlapping pairs would double-count.
    For red flashes, a transition qualifies only if saturated red is present
    in either endpoint state and |delta red_mag| > RED_MAG_DELTA."""
    flashes = []
    # transitions between consecutive extrema: (from_idx, to_idx, delta)
    trans = []
    for a, b in zip(extrema, extrema[1:]):
        delta = series[b] - series[a]
        trans.append((a, b, delta))
    i = 0
    while i + 1 < len(trans):
        (a1, b1, d1), (a2, b2, d2) = trans[i], trans[i + 1]
        if d1 == 0 or d2 == 0 or (d1 > 0) == (d2 > 0):
            i += 1
            continue
        if is_red:
            ok1 = (red_frac is not None and
                   (red_frac[a1] >= 0.01 or red_frac[b1] >= 0.01) and
                   abs(d1) > RED_MAG_DELTA)
            ok2 = (red_frac is not None and
                   (red_frac[a2] >= 0.01 or red_frac[b2] >= 0.01) and
                   abs(d2) > RED_MAG_DELTA)
            if not (ok1 and ok2):
                i += 1
                continue
        else:
            if abs(d1) < LUM_DELTA or abs(d2) < LUM_DELTA:
                i += 1
                continue
            dark1 = min(series[a1], series[b1])
            dark2 = min(series[a2], series[b2])
            if dark1 >= LUM_DARK_MAX or dark2 >= LUM_DARK_MAX:
                i += 1
                continue
        flashes.append((a1, b2, max(abs(d1), abs(d2))))
        i += 2  # consume both transitions: no overlapping pairs
    return flashes


def worst_windows(flashes, n_frames, fps):
    """Max flashes in any rolling 1-second window. Returns
    (max_count, worst_start_s, worst_end_s, longest_flash_run_s)."""
    if not flashes:
        return 0, None, None, 0.0
    win = max(1, int(round(fps)))
    mids = [(s + e) // 2 for s, e, _ in flashes]
    best = 0
    best_start = None
    for start in range(0, max(1, n_frames - win + 1)):
        c = sum(1 for m in mids if start <= m < start + win)
        if c > best:
            best = c
            best_start = start
    if best_start is None:
        best_start = 0
    worst_start_s = best_start / fps
    worst_end_s = (best_start + win) / fps
    # Longest continuous flash SEQUENCE: maximal run of >= 3 flashes whose
    # consecutive midpoints are < 1 second apart. Length is last flash end
    # minus first flash start. The Japan rule bans flashing passages longer
    # than 2 seconds; a sequence needs repetition to be a passage, so one
    # or two slow luminance swells do not count (a single 2.7-second swell
    # is not a strobe). A run at 1-3 flashes/sec that goes on for > 2 s
    # fails here even though it passes the rate test — that is the point
    # of the sequence rule.
    longest_s = 0.0
    if len(flashes) >= 3:
        seq_start, seq_end = flashes[0][0], flashes[0][1]
        seq_count = 1
        prev_mid = (flashes[0][0] + flashes[0][1]) / 2.0
        for s, e, _ in flashes[1:]:
            mid = (s + e) / 2.0
            if (mid - prev_mid) / fps < 1.0:
                seq_end = e
                seq_count += 1
            else:
                if seq_count >= 3:
                    longest_s = max(longest_s, (seq_end - seq_start) / fps)
                seq_start, seq_end, seq_count = s, e, 1
            prev_mid = mid
        if seq_count >= 3:
            longest_s = max(longest_s, (seq_end - seq_start) / fps)
    return best, worst_start_s, worst_end_s, longest_s


def analyse(path, downscale=320):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        raise RuntimeError(f"cannot open {path}")
    fps = cap.get(cv2.CAP_PROP_FPS)
    if not fps or fps <= 0:
        fps = 24.0
    n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    lum_series, red_frac_series, red_mag_series = [], [], []
    prev_lum = None
    max_area = 0.0
    max_area_frame = 0
    frame_deltas = []
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        lum_mean, red_frac, red_mag, lum = frame_signals(frame, downscale)
        lum_series.append(lum_mean)
        red_frac_series.append(red_frac)
        red_mag_series.append(red_mag)
        if prev_lum is not None:
            changed = (np.abs(lum - prev_lum) >= LUM_DELTA)
            area = float(changed.mean())
            if area > max_area:
                max_area = area
                max_area_frame = idx
            frame_deltas.append(float(np.mean(np.abs(lum - prev_lum))))
        prev_lum = lum
        idx += 1
    cap.release()
    n = len(lum_series)
    if n == 0:
        raise RuntimeError(f"no frames decoded from {path}")

    lum = np.array(lum_series)
    red_mag = np.array(red_mag_series)
    red_frac = np.array(red_frac_series)

    lum_extrema = find_extrema(lum, NOISE_DEADBAND)
    red_extrema = find_extrema(red_mag, 5.0)  # red-mag deadband (units of (R-G-B)x320)
    gen_flashes = count_flashes(lum, lum_extrema, fps, is_red=False)
    red_flashes = count_flashes(red_mag, red_extrema, fps, is_red=True,
                                red_frac=red_frac)

    gen_max, gen_ws, gen_we, gen_run = worst_windows(gen_flashes, n, fps)
    red_max, red_ws, red_we, red_run = worst_windows(red_flashes, n, fps)

    lum_swing = float(lum.max() - lum.min())
    # worst 1-second luminance swing
    win = max(1, int(round(fps)))
    worst_swing = 0.0
    worst_swing_t = 0.0
    for s in range(0, max(1, n - win + 1)):
        sw = float(lum[s:s + win].max() - lum[s:s + win].min())
        if sw > worst_swing:
            worst_swing = sw
            worst_swing_t = s / fps

    # peak red saturation: max fraction of frame that is saturated red
    peak_red_frac = float(red_frac.max())
    peak_red_frame = int(red_frac.argmax())

    wcag_fail = (gen_max > WCAG_MAX_FLASHES or red_max > WCAG_MAX_FLASHES) \
        and max_area > AREA_LIMIT
    wcag_fail_counts = (gen_max > WCAG_MAX_FLASHES or
                        red_max > WCAG_MAX_FLASHES)
    japan_fail = (red_max > JAPAN_MAX_RED or
                  max(gen_max, red_max) > JAPAN_MAX_ANY or
                  max(gen_run, red_run) > JAPAN_MAX_SEQ_S)

    return {
        "file": path,
        "fps": fps,
        "frames": n,
        "duration_s": round(n / fps, 3),
        "mean_luminance": round(float(lum.mean()), 4),
        "peak_luminance_swing": round(lum_swing, 4),
        "worst_1s_luminance_swing": round(worst_swing, 4),
        "worst_1s_swing_at_s": round(worst_swing_t, 3),
        "general_flashes_total": len(gen_flashes),
        "general_flashes_max_per_s": gen_max,
        "general_worst_window_s": [gen_ws, gen_we] if gen_ws is not None else None,
        "general_longest_run_s": round(gen_run, 3),
        "red_flashes_total": len(red_flashes),
        "red_flashes_max_per_s": red_max,
        "red_worst_window_s": [red_ws, red_we] if red_ws is not None else None,
        "red_longest_run_s": round(red_run, 3),
        "peak_saturated_red_fraction": round(peak_red_frac, 4),
        "peak_red_at_frame": peak_red_frame,
        "peak_red_at_s": round(peak_red_frame / fps, 3),
        "max_flash_area_fraction": round(max_area, 4),
        "max_flash_area_note": ("per-frame change area: fraction of pixels "
            "whose per-pixel relative luminance changes >= 0.10 between "
            "consecutive frames. This is a CONSERVATIVE UPPER BOUND on the "
            "WCAG flash area (pixels that actually undergo opposing "
            "reversals), not the WCAG area itself. A high value here means "
            "most of the frame is redrawing every frame; it does not by "
            "itself mean the frame is flashing."),
        "max_flash_area_at_frame": max_area_frame,
        "mean_frame_to_frame_delta": round(float(np.mean(frame_deltas)) if frame_deltas else 0.0, 4),
        "wcag_2_3_1": ("FAIL" if wcag_fail else
                       ("FAIL-COUNTS-BUT-SMALL-AREA" if wcag_fail_counts else "PASS")),
        "japan_broadcast": "FAIL" if japan_fail else "PASS",
        "verdict": ("FAIL" if (wcag_fail or japan_fail) else "PASS"),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("clips", nargs="+", help="video files to check")
    ap.add_argument("--batch", action="store_true",
                    help="check several clips, print a table")
    ap.add_argument("--json", default=None, help="write JSON results here")
    ap.add_argument("--downscale", type=int, default=320)
    args = ap.parse_args()

    results = []
    for path in args.clips:
        try:
            r = analyse(path, downscale=args.downscale)
        except Exception as e:
            print(f"ERROR {path}: {e}", file=sys.stderr)
            results.append({"file": path, "error": str(e)})
            continue
        results.append(r)
        if not args.batch:
            print(json.dumps(r, indent=2))

    if args.batch:
        hdr = (f"{'clip':38} {'fps':>4} {'dur':>6} {'gen/s':>5} {'red/s':>5} "
               f"{'lumSwing':>8} {'peakRed%':>8} {'area%':>6} {'WCAG':>22} {'JP':>4}")
        print(hdr)
        for r in results:
            if "error" in r:
                print(f"{r['file'][:38]:38} ERROR {r['error']}")
                continue
            print(f"{r['file'].split('/')[-1][:38]:38} {r['fps']:4.0f} "
                  f"{r['duration_s']:6.2f} {r['general_flashes_max_per_s']:5d} "
                  f"{r['red_flashes_max_per_s']:5d} {r['peak_luminance_swing']:8.3f} "
                  f"{r['peak_saturated_red_fraction']*100:8.1f} "
                  f"{r['max_flash_area_fraction']*100:6.1f} "
                  f"{r['wcag_2_3_1']:>22} {r['japan_broadcast']:>4}")

    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f, indent=2)

    failed = any(r.get("verdict") == "FAIL" for r in results)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
