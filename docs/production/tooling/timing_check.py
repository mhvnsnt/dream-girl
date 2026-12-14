#!/usr/bin/env python3
"""Dream Girl timing checker — TIMING-STANDARD §11, production line V4.

Measures a clip's timing profile from BOTH sources the standard names:
  1. PIXEL SPANS — consecutive-frame mean|diff| at a fixed threshold,
     decoded at reduced resolution (480px wide) for speed. A span is one
     drawing's run of frames. Effective new drawings/sec = spans/duration.
  2. FRAME MAP (authoritative per-layer counts) — a JSON frame map with
     per-layer spans: {"fps": 24, "layers": {"body": [{"drawing": "id",
     "start": 1, "end": 2}, ...], ...}}. Unique dps is counted PER LAYER
     (dual-count rule, PRODUCTION-LINE-V4 §0); layer-summed dps is the
     sum across layers in the same second.

Outputs (per §11): hold-length distribution + span list, effective new
drawings/sec (headline), longest hold, longest INTERNAL hold (touching
neither edge — the mid-action freeze detector), accent candidates
(isolated 1-frame spans), sub-threshold drift pairs, below-bar flags
(interpolation profile, uniform unmodulated rate), pacing (longest
near-static run + where it starts, change events per 10 s, minimum
change events in any rolling 10 s window).

Classes (headline, per §11): at or below ~3 dps = FAILED class;
interpolation signature = FAILED class; below the declared register's
floor (scene 12/sec, credits 8/sec) = BELOW BAR. The checker REPORTS
only — it never passes or fails a clip; reviewers and the owner grade.

Usage:
  timing_check.py <clip.mp4> [--frame-map map.json]
                  [--register scene|hold|credits] [--fps 24]
                  [--threshold 1.5] [--json-out result.json]
                  [--frames-dir DIR]   # scratch for decoded frames
"""
import argparse, hashlib, json, math, os, subprocess, sys
from collections import Counter
from datetime import datetime
from pathlib import Path

REGISTER_FLOORS = {"scene": 24.0, "hold": 12.0, "credits": 8.0}  # owner Dec 14 2026: scenes on ones; 12 only for study-backed holds
FAILED_CLASS_RATE = 3.0
VERSION = "timing_check.py v1-v4 (2026-11-14, TIMING-STANDARD §11)"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate,nb_frames",
         "-show_entries", "format=duration",
         "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    st = d["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    return {"width": int(st["width"]), "height": int(st["height"]),
            "fps": fps, "duration": float(d["format"]["duration"]),
            "nb_frames": int(st.get("nb_frames") or 0)}


def decode_gray_frames(video, frames_dir, fps):
    """Decode to small grayscale PNGs, one per frame. Returns sorted paths."""
    frames_dir.mkdir(parents=True, exist_ok=True)
    for old in frames_dir.glob("f*.png"):
        old.unlink()
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(video),
         "-vf", f"fps={fps},scale=480:-1,format=gray",
         str(frames_dir / "f%06d.png")],
        check=True)
    return sorted(frames_dir.glob("f*.png"))


def frame_mean_abs_diff(prev, cur):
    """Mean absolute per-pixel difference between two gray PNGs (PIL)."""
    from PIL import Image
    import numpy as np
    a = np.asarray(Image.open(prev), dtype=np.int16)
    b = np.asarray(Image.open(cur), dtype=np.int16)
    return float(np.abs(a - b).mean())


def pixel_spans(paths, threshold):
    """Return (spans, drift_pairs, diffs): spans = [(start_idx, length)]."""
    diffs = []
    for i in range(1, len(paths)):
        diffs.append(frame_mean_abs_diff(paths[i - 1], paths[i]))
    spans = []
    start = 0
    for i, d in enumerate(diffs):
        if d > threshold:  # frame i+1 starts a new span
            spans.append((start, i + 1 - start))
            start = i + 1
    spans.append((start, len(paths) - start))
    drift = sum(1 for d in diffs if 0 < d <= threshold)
    return spans, drift, diffs


def analyse_spans(spans, n_frames, fps, duration):
    lengths = [L for (_, L) in spans]
    dist = dict(sorted(Counter(lengths).items()))
    longest = max(lengths)
    longest_start = spans[lengths.index(longest)][0]
    internal = [(s, L) for (s, L) in spans if s > 0 and s + L < n_frames]
    longest_internal = max((L for (_, L) in internal), default=0)
    longest_internal_start = next(
        (s for (s, L) in internal if L == longest_internal), None)
    accents = sum(1 for L in lengths if L == 1)
    modal_len, modal_count = Counter(lengths).most_common(1)[0]
    return {
        "n_spans": len(spans),
        "hold_length_distribution_frames": {str(k): v for k, v in dist.items()},
        "span_list": [[s + 1, L] for (s, L) in spans],
        "longest_hold_frames": longest,
        "longest_hold_seconds": round(longest / fps, 3),
        "longest_hold_start_frame": longest_start + 1,
        "longest_internal_hold_frames": longest_internal,
        "longest_internal_hold_start_frame":
            (longest_internal_start + 1
             if longest_internal_start is not None else None),
        "accent_candidates_1f_spans": accents,
        "modal_hold_length_frames": modal_len,
        "modal_hold_share_of_spans": round(modal_count / len(spans), 4),
    }


def pacing(spans, n_frames, fps, duration):
    """Change events per 10 s; minimum in any rolling 10 s window."""
    changes = [0] * n_frames
    for (s, L) in spans[1:]:
        changes[s] = 1
    win = int(10 * fps)
    total = sum(changes)
    per_10s = round(total / max(duration / 10.0, 1e-9), 2)
    if n_frames <= win:
        min_window = total
    else:
        run = sum(changes[:win])
        min_window = run
        for i in range(win, n_frames):
            run += changes[i] - changes[i - win]
            min_window = min(min_window, run)
    return {"change_events_per_10s": per_10s,
            "min_change_events_in_any_rolling_10s": min_window,
            "rolling_window_seconds": 10}


def flags(spans, n_frames, fps, duration, diffs, threshold):
    n_pairs = len(diffs)
    changed = sum(1 for d in diffs if d > threshold)
    near_identical = n_pairs - changed
    one_f = sum(1 for (_, L) in spans if L == 1)
    interp = (n_pairs > 0 and changed / n_pairs >= 0.95
              and near_identical <= max(2, 0.02 * n_pairs)
              and one_f / max(len(spans), 1) >= 0.9)
    modal_len, modal_count = Counter(L for (_, L) in spans).most_common(1)[0]
    uniform = (duration >= 4.0 and len(spans) > 0
               and modal_count / len(spans) >= 0.95 and one_f == 0)
    return {
        "interpolation_profile": bool(interp),
        "interpolation_detail": {
            "changed_pairs": changed, "total_pairs": n_pairs,
            "near_identical_pairs": near_identical,
            "one_frame_spans": one_f, "total_spans": len(spans)},
        "uniform_unmodulated_rate": bool(uniform),
        "uniform_detail": {
            "modal_hold_length_frames": modal_len,
            "modal_share_of_spans": round(modal_count / len(spans), 4)
            if spans else 0, "one_frame_spans": one_f,
            "exempt_short_clip_under_4s": duration < 4.0},
    }


def frame_map_counts(fmap, fps):
    """Per-layer unique dps + layer-summed dps from a JSON frame map.

    A layer entry is either a span list (kind "drawings") or
    {"kind": "drawings"|"transform-states"|"composite-plate",
     "spans": [...]}. ONLY kind "drawings" counts toward layer-summed
    DRAWINGS/sec (dual-count §0): transform states and composited
    plates are reported separately and never passed off as drawings.
    """
    raw_layers = fmap.get("layers", {})
    layers = {}
    kinds = {}
    for name, val in raw_layers.items():
        if isinstance(val, dict):
            kinds[name] = val.get("kind", "drawings")
            layers[name] = val.get("spans", [])
        else:
            kinds[name] = "drawings"
            layers[name] = val
    per_layer = {}
    total_frames = 0
    for name, spans in layers.items():
        uniq = len({s["drawing"] for s in spans})
        span_frames = sum(s["end"] - s["start"] + 1 for s in spans)
        total_frames = max(total_frames, span_frames)
        per_layer[name] = {
            "kind": kinds[name],
            "unique_drawings_or_states": uniq,
            "span_frames": span_frames,
            "unique_per_second": round(uniq / (span_frames / fps), 3)
            if span_frames else 0.0,
        }
    # layer-summed dps per second: sum over DRAWINGS layers only of new
    # drawings in each 1-second window; state layers reported apart.
    windows = {}
    state_windows = {}
    for name, spans in layers.items():
        seen_in_window = {}
        for s in spans:
            w = int((s["start"] - 1) // fps)
            seen_in_window.setdefault(w, set()).add(s["drawing"])
        target = windows if kinds[name] == "drawings" else state_windows
        for w, ds in seen_in_window.items():
            target[w] = target.get(w, 0) + len(ds)
    vals = list(windows.values())
    svals = list(state_windows.values())
    layer_summed = {
        "per_second_windows_drawings_only": {
            str(k): v for k, v in sorted(windows.items())},
        "mean_layer_summed_drawings_per_second":
            round(sum(vals) / len(vals), 3) if vals else 0.0,
        "max_layer_summed_drawings_per_second": max(vals) if vals else 0,
        "per_second_windows_transform_states": {
            str(k): v for k, v in sorted(state_windows.items())},
        "mean_transform_states_per_second":
            round(sum(svals) / len(svals), 3) if svals else 0.0,
    }
    return per_layer, layer_summed, total_frames


def beat_analysis(beats, spans, fps, fmap_layers=None):
    """Per-beat dps + §0.6 enforcement (PRODUCTION-LINE-V4 §0.6).

    beats: [{"name", "start", "end", "rung", "mark", "reason"}] where
    mark is "universe-language" | "ladder-rung" | null and reason names
    WHY a sub-V4 beat exists. A beat whose body dps is sub-V4 (< 12)
    with no mark is an UNMARKED SUB-V4 BEAT — a gate failure per §0.6,
    not a style choice. V4+ beats need no mark. The dip beat must
    carry mark "universe-language" + reason; ladder beats 1-2 carry
    mark "ladder-rung" + reason.
    Returns (per_beat list, unmarked list).
    """
    out, unmarked = [], []
    for b in beats:
        start, end = b["start"], b["end"]
        dur = (end - start + 1) / fps
        # pixel spans starting inside the beat
        n_spans = sum(1 for (s, _) in spans if start <= s + 1 <= end)
        pix_dps = round(n_spans / dur, 3)
        entry = {"name": b.get("name"), "frames": [start, end],
                 "rung": b.get("rung"), "mark": b.get("mark"),
                 "reason": b.get("reason"),
                 "pixel_span_dps": pix_dps, "body_unique_dps": None}
        if fmap_layers:
            body = fmap_layers.get("body")
            if isinstance(body, dict):
                body = body.get("spans", [])
            if body:
                uniq = {s["drawing"] for s in body
                        if s["start"] <= end and s["end"] >= start}
                entry["body_unique_dps"] = round(len(uniq) / dur, 3)
        # sub-V4 is judged on the frame-map body count where available
        # (authoritative), else on the pixel-span count.
        rate = (entry["body_unique_dps"] if entry["body_unique_dps"] is not None
                else pix_dps)
        entry["sub_v4"] = rate < 12.0
        entry["marked"] = bool(b.get("mark")) and bool(b.get("reason"))
        if entry["sub_v4"] and not entry["marked"]:
            unmarked.append({"beat": b.get("name"),
                             "rate_dps": rate,
                             "violation": "UNMARKED SUB-V4 BEAT (§0.6) — "
                             "a sub-V4 beat with no universe-language or "
                             "ladder-rung mark + reason is a gate failure"})
        out.append(entry)
    return out, unmarked


def main(argv=None):
    ap = argparse.ArgumentParser(description="Dream Girl timing checker (§11)")
    ap.add_argument("video")
    ap.add_argument("--frame-map", default=None)
    ap.add_argument("--beats", default=None,
                    help="JSON beat list for §0.6 enforcement: "
                         "[{name,start,end,rung,mark,reason}]")
    ap.add_argument("--register", default="scene", choices=["scene", "credits"])
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--threshold", type=float, default=1.5,
                    help="mean|diff| above which a frame pair counts as a change")
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--frames-dir", default=None)
    args = ap.parse_args(argv)

    video = Path(args.video).resolve()
    if not video.exists():
        print(f"no such video: {video}", file=sys.stderr)
        return 2
    info = probe(video)
    fps = args.fps or info["fps"]
    duration = info["duration"]
    n_frames = info["nb_frames"] or int(round(duration * fps))

    frames_dir = Path(args.frames_dir) if args.frames_dir else Path(
        os.environ.get("TMPDIR", "/tmp")) / f"timing-check-{video.stem}"
    # /tmp is a 512M tmpfs on this box; keep scratch under the workdir
    # when TMPDIR is unset and /tmp is small — caller may pass --frames-dir.
    paths = decode_gray_frames(video, frames_dir, fps)
    n_frames = len(paths)
    duration = n_frames / fps
    spans, drift, diffs = pixel_spans(paths, args.threshold)
    span_info = analyse_spans(spans, n_frames, fps, duration)
    eff_dps = round(len(spans) / duration, 3)
    fl = flags(spans, n_frames, fps, duration, diffs, args.threshold)
    pace = pacing(spans, n_frames, fps, duration)

    floor = REGISTER_FLOORS[args.register]
    if eff_dps <= FAILED_CLASS_RATE or fl["interpolation_profile"]:
        headline_class = "FAILED class"
    elif eff_dps < floor:
        headline_class = "BELOW BAR"
    else:
        headline_class = "AT OR ABOVE REGISTER FLOOR"

    result = {
        "checker": VERSION,
        "checked_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "clip": str(video),
        "sha256": sha256_of(video),
        "register": args.register,
        "register_floor_dps": floor,
        "width": info["width"], "height": info["height"],
        "fps": fps, "duration_seconds": round(duration, 3),
        "frames_measured": n_frames,
        "change_threshold_mean_abs_diff": args.threshold,
        "timing_profile": {
            "headline": {
                "effective_new_drawings_per_second": eff_dps,
                "class": headline_class,
                "note": "Pixel-span count (spans/duration). Frame-map "
                        "counts, where supplied, are the authoritative "
                        "per-layer counts (dual-count §0).",
            },
            "spans": span_info,
            "sub_threshold_drift_pairs": drift,
            "below_bar_signatures": fl,
            "pacing": pace,
            "longest_near_static_run": {
                "frames": span_info["longest_hold_frames"],
                "seconds": span_info["longest_hold_seconds"],
                "start_frame": span_info["longest_hold_start_frame"],
            },
        },
        "frame_map": None,
        "limits": ("Whole-clip pixel measurement, not per-character or "
                   "per-layer; does not detect smear/tween devices or "
                   "verify the chart tween-bracket gate; accent candidates "
                   "saturate in unheld footage; reports only, never grades."),
    }

    if args.frame_map:
        fmap = json.loads(Path(args.frame_map).read_text())
        per_layer, summed, map_frames = frame_map_counts(fmap, fps)
        result["frame_map"] = {
            "source": str(Path(args.frame_map).resolve()),
            "fps": fmap.get("fps", fps),
            "map_frames": map_frames,
            "per_layer_unique_dps": per_layer,
            "layer_summed_dps": summed,
        }

    if args.beats:
        beats = json.loads(Path(args.beats).read_text())
        fmap_layers = (result["frame_map"] and
                       json.loads(Path(args.frame_map).read_text())
                       .get("layers")) if args.frame_map else None
        per_beat, unmarked = beat_analysis(beats, spans, fps, fmap_layers)
        result["beats"] = {
            "source": str(Path(args.beats).resolve()),
            "per_beat": per_beat,
            "unmarked_sub_v4_beats": unmarked,
            "section_06_enforcement": (
                "FAIL — unmarked sub-V4 beat(s) present" if unmarked else
                "PASS — every sub-V4 beat is marked (universe-language or "
                "ladder-rung) with its reason named"),
        }

    text = [
        f"TIMING CHECK {VERSION}",
        f"clip: {video.name}  {info['width']}x{info['height']}  {fps:g}fps  "
        f"{duration:.3f}s  {n_frames}f  sha256 {result['sha256'][:12]}…",
        f"HEADLINE: {eff_dps} effective new drawings/sec "
        f"({len(spans)} spans / {duration:.3f}s) — {headline_class} "
        f"(register {args.register}, floor {floor}/sec)",
        f"longest hold: {span_info['longest_hold_frames']}f "
        f"({span_info['longest_hold_seconds']}s) from f{span_info['longest_hold_start_frame']}; "
        f"longest internal hold: {span_info['longest_internal_hold_frames']}f; "
        f"1f accents: {span_info['accent_candidates_1f_spans']}",
        f"flags: interpolation_profile={fl['interpolation_profile']}  "
        f"uniform_unmodulated_rate={fl['uniform_unmodulated_rate']}  "
        f"sub-threshold drift pairs={drift}",
        f"pacing: {pace['change_events_per_10s']} change events/10s; "
        f"min in any rolling 10s: {pace['min_change_events_in_any_rolling_10s']}",
    ]
    if result["frame_map"]:
        for name, d in result["frame_map"]["per_layer_unique_dps"].items():
            text.append(f"frame-map layer {name} [{d['kind']}]: "
                        f"{d['unique_drawings_or_states']} unique "
                        f"over {d['span_frames']}f = "
                        f"{d['unique_per_second']}/s")
        ls = result["frame_map"]["layer_summed_dps"]
        text.append(f"frame-map layer-summed DRAWINGS: mean "
                    f"{ls['mean_layer_summed_drawings_per_second']}/s, max "
                    f"{ls['max_layer_summed_drawings_per_second']}/s, "
                    f"windows {ls['per_second_windows_drawings_only']}")
        if ls["per_second_windows_transform_states"]:
            text.append(f"frame-map transform/composite STATES (not drawings): "
                        f"mean {ls['mean_transform_states_per_second']}/s, "
                        f"windows {ls['per_second_windows_transform_states']}")
    if result.get("beats"):
        for b in result["beats"]["per_beat"]:
            text.append(f"beat {b['name']} [{b['rung']}] f{b['frames'][0]}–"
                        f"{b['frames'][1]}: pixel {b['pixel_span_dps']} dps, "
                        f"body {b['body_unique_dps']} dps, "
                        f"sub-V4={b['sub_v4']}, mark={b['mark'] or 'NONE'}")
        text.append(f"§0.6: {result['beats']['section_06_enforcement']}")
        for u in result["beats"]["unmarked_sub_v4_beats"]:
            text.append(f"  VIOLATION: {u['beat']} — {u['violation']}")
    print("\n".join(text))

    out = Path(args.json_out) if args.json_out else Path(str(video) + ".timing.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(f"-> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
