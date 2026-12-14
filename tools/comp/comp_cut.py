#!/usr/bin/env python3
"""V4 compositing driver — stages per-frame layer stills, runs the
Blender compositor template (tools/comp/v4_comp_template.py), encodes
the deliverable mp4.

  comp_cut.py --cut-dir DIR --bg PLATE.png --tod morning
              --blender /path/to/blender --template tools/comp/v4_comp_template.py
              [--fx PLATE.png] [--fg PLATE.png] [--audio-bed MIX.wav]
              [--out OUT.mp4] [--work DIR]

The cut dir holds frame_map.json (the single source of truth — see
FRAME-MAP format below) plus a drawings/ tree. The driver:
  1. reads the frame map (layers: body / secondary / fx, each a list of
     {drawing, start, end} spans, 1-based frames at 24fps);
  2. stages 1920x1080 RGBA stills per output frame per layer:
     - body: drawing scaled to a 1080x1080 card centred on a transparent
       canvas, feathered rounded-rect alpha. K keys (16:9) are centre-
       cropped to the same 1080 card so the BG plate stays the one
       continuous background (no full-bleed key pops).
     - secondary: the head/dread zone of the CURRENT body card, cut by a
       soft ellipse mask, presented with its own timing — unity except a
       decaying settle bob after the action (offsets baked per frame).
       TRANSFORM-DRIVEN secondary (not drawn douga); the gate report
       must say so. Settle window + offsets come from the frame map's
       "secondary_settle" block.
     - fx: light-shaft plate, alpha ramped per the frame map's "fx_ramp"
       (list of {frame, alpha} keyframes, linear between).
  3. runs Blender headless (xvfb-run -a env -u PYTHONPATH) with the
     template over the staged sequences;
  4. encodes H.264 + AAC (delivery spec §7) with the audio bed when
     given (TEMP bed — labelled in the gate report, never final audio);
  5. writes frame_map.json + COMP-REPORT.md beside the output.

FRAME-MAP format (frame_map.json):
  {"fps": 24, "frames": 144, "tod": "morning",
   "layers": {"body": [{"drawing": "<path>", "start": 1, "end": 2}, ...],
              "secondary": [...], "fx": [...]},
   "secondary_settle": {"window": [121, 136],
                        "offsets": {"121": 6, "123": 4, ...}},
   "fx_ramp": [{"frame": 1, "alpha": 0.0}, ...],
   "sources": {"body_drawings": "...", "bg_plate": "...", ...}}
Layer "drawing" paths are relative to the cut dir (or absolute).
"""
import argparse, json, math, os, shutil, subprocess, sys
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

W, H = 1920, 1080
CARD = 1080
BLENDER = os.environ.get(
    "DG_BLENDER",
    os.path.expanduser(
        "~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"))


def feathered_card_mask(size=CARD, radius=48, feather=16):
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))


CARD_MASK = feathered_card_mask()


def body_card(src_path):
    """One drawing -> 1920x1080 RGBA card (1080 square, centred)."""
    im = Image.open(src_path).convert("RGB")
    w, h = im.size
    if w == h:
        card = im.resize((CARD, CARD), Image.LANCZOS)
    else:  # 16:9 key: centre-crop to square, then scale
        side = min(w, h)
        left = (w - side) // 2
        top = (h - side) // 2
        card = im.crop((left, top, left + side, top + side)).resize(
            (CARD, CARD), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    card_rgba = card.convert("RGBA")
    card_rgba.putalpha(CARD_MASK)
    out.paste(card_rgba, ((W - CARD) // 2, 0), card_rgba)
    return out


# Head/dread zone in screen coords (from the 1080 card: head sits
# centre-top of the card; dreads fall to the shoulders). Ellipse mask.
HEAD_CX, HEAD_CY, HEAD_RX, HEAD_RY = 960, 330, 300, 330


def head_zone_mask():
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    d.ellipse([HEAD_CX - HEAD_RX, HEAD_CY - HEAD_RY,
               HEAD_CX + HEAD_RX, HEAD_CY + HEAD_RY], fill=255)
    return m.filter(ImageFilter.GaussianBlur(28))


HEAD_MASK = head_zone_mask()


def build_frame_map(cut_dir):
    """Beat A frame map, derived from CUT101 v4 assemble.py MAP (f001-144)."""
    draw = Path(cut_dir) / "drawings"
    cells = draw / "douga" / "cells"

    def k(n):
        return str(draw / n)

    def c(g, cell):
        return str(cells / g / f"{cell}.png")

    spans = []

    def add(src, dur):
        start = spans[-1]["end"] + 1 if spans else 1
        spans.append({"drawing": src, "start": start, "end": start + dur - 1})

    add(k("K1-f001-wake.png"), 2)
    for i in range(1, 13):
        add(c("a1r2", f"c{i:02d}"), 2)
    for i in range(1, 10):
        add(c("a2", f"c{i:02d}"), 2)
    add(c("a3a", "c01"), 2)
    add(c("a3a", "c02"), 2)
    add(k("K2-f048-arm-rising.png"), 2)
    for i in range(4, 13):
        add(c("a3b", f"c{i:02d}"), 2)
    add(c("a3r2", "c12"), 2)
    for g, cell in [("a3r2", "c04"), ("a3r2", "c05"), ("a3", "c03"),
                    ("a3", "c04"), ("a3", "c05"), ("a3r2", "c07"),
                    ("a3r2", "c08"), ("a3", "c07"), ("a3", "c12"),
                    ("a3", "c11"), ("a3", "c08"), ("a3r2", "c11")]:
        add(c(g, cell), 2)
    add(k("K3-f096-mid-arc.png"), 2)
    for i in range(1, 13):
        add(c("a5", f"c{i:02d}"), 2)
    for i in range(1, 12):
        add(c("a4", f"c{i:02d}"), 2)
    add(k("K4-f144-point-end.png"), 2)
    assert spans[-1]["end"] == 144, spans[-1]
    assert len({s["drawing"] for s in spans}) == 72, \
        len({s["drawing"] for s in spans})
    return spans


def drawing_for_frame(spans, frame):
    for s in spans:
        if s["start"] <= frame <= s["end"]:
            return s["drawing"]
    return None


def stage_layers(fmap, work, bg_src, fx_src):
    n = fmap["frames"]
    body_dir = work / "layers" / "body"
    sec_dir = work / "layers" / "secondary"
    fx_dir = work / "layers" / "fx"
    for d in (body_dir, sec_dir, fx_dir):
        d.mkdir(parents=True, exist_ok=True)
    body_spans = fmap["layers"]["body"]
    settle = fmap.get("secondary_settle", {})
    win = settle.get("window", [0, 0])
    offsets = {int(k): v for k, v in settle.get("offsets", {}).items()}
    ramp = fmap.get("fx_ramp", [{"frame": 1, "alpha": 0.0}])

    def save_png(img, path):
        # compress_level=1: staging is the bottleneck (default level 6
        # costs ~8s per 1920x1080 RGBA still on this box); level 1 is
        # lossless PNG, just larger files. Blender reads either fine.
        img.save(path, compress_level=1)

    def ramp_alpha(frame):
        a = ramp[0]["alpha"]
        for i, kf in enumerate(ramp):
            if frame >= kf["frame"]:
                a = kf["alpha"]
                nxt = ramp[i + 1] if i + 1 < len(ramp) else None
                if nxt and frame < nxt["frame"]:
                    t = (frame - kf["frame"]) / (nxt["frame"] - kf["frame"])
                    a = kf["alpha"] + t * (nxt["alpha"] - kf["alpha"])
        return a

    fx_base = None
    if fx_src:
        fx_base = Image.open(fx_src).convert("RGBA").resize(
            (W, H), Image.LANCZOS)
    sec_states = set()
    body_cache = {}   # src path -> staged card (PIL image)
    sec_cache = {}    # (src, dy) -> staged zone image
    fx_cache = {}     # rounded alpha -> staged fx image
    prev_body = prev_sec = prev_fx = None
    for f in range(1, n + 1):
        src = drawing_for_frame(body_spans, f)
        # --- body: reuse identical consecutive frames by file copy ---
        body_path = body_dir / f"frame_{f:04d}.png"
        if src == prev_body:
            shutil.copyfile(body_dir / f"frame_{f - 1:04d}.png", body_path)
            card = body_cache[src]
        else:
            if src not in body_cache:
                body_cache[src] = body_card(src)
            card = body_cache[src]
            save_png(card, body_path)
        prev_body = src
        # --- secondary: head zone of the current card, settle bob ---
        dy = offsets.get(f, 0) if win[0] <= f <= win[1] else 0
        sec_path = sec_dir / f"frame_{f:04d}.png"
        key = (src, dy)
        if key == prev_sec:
            shutil.copyfile(sec_dir / f"frame_{f - 1:04d}.png", sec_path)
        else:
            if key not in sec_cache:
                shifted = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                shifted.paste(card, (0, dy), card)  # card's own alpha
                a = ImageChops.multiply(shifted.split()[3], HEAD_MASK)
                shifted.putalpha(a)
                sec_cache[key] = shifted
            save_png(sec_cache[key], sec_path)
        prev_sec = key
        sec_states.add((f if dy else 0, dy))
        # --- fx: shaft plate, alpha ramped ---
        if fx_base is not None:
            a = round(ramp_alpha(f), 3)
            fx_path = fx_dir / f"frame_{f:04d}.png"
            if a == prev_fx:
                shutil.copyfile(fx_dir / f"frame_{f - 1:04d}.png", fx_path)
            else:
                if a not in fx_cache:
                    fx = fx_base.copy()
                    alpha = fx.split()[3].point(lambda p: int(p * a))
                    fx.putalpha(alpha)
                    fx_cache[a] = fx
                save_png(fx_cache[a], fx_path)
            prev_fx = a
    return {"body_frames": n, "secondary_states": len(sec_states),
            "secondary_settle_window": win,
            "secondary_offsets": offsets}


def run_blender(template, args, work):
    cmd = ["xvfb-run", "-a", "env", "-u", "PYTHONPATH", BLENDER, "-b",
           "--python", str(template), "--",
           "--bg", args.bg,
           "--body-seq", str(work / "layers" / "body"),
           "--secondary-seq", str(work / "layers" / "secondary"),
           "--fx-seq", str(work / "layers" / "fx") if args.fx else "",
           "--fg", args.fg or "",
           "--tod", args.tod,
           "--start", "1", "--end", str(args.frames),
           "--out-dir", str(work / "comp_frames")]
    print("RUN:", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    (work / "blender.log").write_text(r.stdout + "\n--- STDERR ---\n" + r.stderr)
    print(r.stdout[-2000:])
    if r.returncode != 0:
        print(r.stderr[-2000:], file=sys.stderr)
    return r.returncode


def encode(work, out_mp4, audio_bed, duration_s):
    frames = sorted((work / "comp_frames").glob("comp_*.png"))
    if not frames:
        raise RuntimeError("no composited frames rendered")
    print(f"encode: {len(frames)} composited frames")
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", "24",
           "-i", str(work / "comp_frames" / "comp_%04d.png")]
    if audio_bed:
        cmd += ["-i", str(audio_bed), "-t", str(duration_s)]
    cmd += ["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
            "-r", "24"]
    if audio_bed:
        cmd += ["-c:a", "aac", "-b:a", "160k", "-shortest"]
    cmd += [str(out_mp4)]
    subprocess.run(cmd, check=True)
    return out_mp4


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut-dir", required=True)
    ap.add_argument("--bg", required=True)
    ap.add_argument("--fx", default="")
    ap.add_argument("--fg", default="")
    ap.add_argument("--tod", default="morning",
                    choices=["morning", "dusk", "night"])
    ap.add_argument("--blender", default=BLENDER)
    ap.add_argument("--template", required=True)
    ap.add_argument("--audio-bed", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--frames", type=int, default=144)
    args = ap.parse_args()

    cut_dir = Path(args.cut_dir)
    work = Path(args.work)
    work.mkdir(parents=True, exist_ok=True)
    out_mp4 = Path(args.out)

    body_spans = build_frame_map(cut_dir)
    fmap = {
        "fps": 24, "frames": args.frames, "tod": args.tod,
        "cut": "CUT101 Beat A — point-extend (f001–f144)",
        "layers": {
            "body": body_spans,
            # secondary: unity state f1-120 + f137-144, settle states
            # f121-136 (5 distinct magnitudes, 2f each). kind
            # "transform-states": NOT newly drawn secondary douga.
            "secondary": {"kind": "transform-states", "spans": [
                {"drawing": "sec-unity", "start": 1, "end": 120},
                {"drawing": "sec-settle+6", "start": 121, "end": 124},
                {"drawing": "sec-settle+4", "start": 125, "end": 128},
                {"drawing": "sec-settle+3", "start": 129, "end": 132},
                {"drawing": "sec-settle+2", "start": 133, "end": 134},
                {"drawing": "sec-settle+1", "start": 135, "end": 136},
                {"drawing": "sec-unity", "start": 137, "end": args.frames},
            ]},
            # fx: one light-shaft plate, alpha-ramped. kind
            # "composite-plate": 0 new drawings.
            "fx": {"kind": "composite-plate", "spans": [
                {"drawing": "mid-shaft-v2 (alpha ramp f45-72 in, "
                            "f120-144 out)",
                 "start": 1, "end": args.frames}]},
        },
        "secondary_settle": {
            "window": [121, 136],
            "offsets": {"121": 6, "123": 6, "125": 4, "127": 4, "129": 3,
                        "131": 3, "133": 2, "135": 1},
            "method": "transform-driven: head/dread zone of the body card, "
                      "soft ellipse mask, decaying Y settle after the arm "
                      "goes vertical. NOT newly drawn secondary douga.",
        },
        "fx_ramp": [{"frame": 1, "alpha": 0.0}, {"frame": 45, "alpha": 0.0},
                    {"frame": 72, "alpha": 1.0}, {"frame": 120, "alpha": 1.0},
                    {"frame": 144, "alpha": 0.5}],
        "sources": {
            "body_drawings": "CUT101 v4 douga (assemble.py MAP f001-144), "
                             "~/workspace/_cut101-v4-20261113/.../cut101-v4/",
            "bg_plate": args.bg,
            "fx_plate": args.fx or None,
            "fg_plate": args.fg or None,
            "audio_bed": args.audio_bed or None,
        },
    }
    (work / "frame_map.json").write_text(json.dumps(fmap, indent=2) + "\n")
    stats = stage_layers(fmap, work, args.bg, args.fx)
    print("staged:", stats)
    rc = run_blender(args.template, args, work)
    if rc != 0:
        print("BLENDER COMP FAILED — see blender.log", file=sys.stderr)
        return rc
    encode(work, out_mp4, args.audio_bed, args.frames / 24.0)
    size = out_mp4.stat().st_size
    print(f"DELIVERABLE: {out_mp4}  {size} bytes  {args.frames}f / "
          f"{args.frames / 24.0:.2f}s")
    (work / "COMP-REPORT.md").write_text(
        f"# COMP REPORT — CUT101 Beat A (V4 proof)\n\n"
        f"- Rendered: {datetime.now().astimezone().isoformat(timespec='seconds')}\n"
        f"- Template: tools/comp/v4_comp_template.py (Blender 5.2.4, xvfb headless)\n"
        f"- TOD grade: {args.tod}; BG multiplane push-in 1.00 → 1.035\n"
        f"- Body: 72 unique drawings / 144f = 12.0 dps (twos), 1080 cards "
        f"centred over bg-room-v2 plate (K keys centre-cropped to the same "
        f"card — no full-bleed key pops; plate is the one continuous BG)\n"
        f"- Secondary: {stats['secondary_states']} states; settle window "
        f"f121–136, offsets {stats['secondary_offsets']} — TRANSFORM-DRIVEN, "
        f"not drawn douga (see frame_map.json)\n"
        f"- FX: mid-shaft-v2 light shaft, alpha ramp f45→f72 in, hold, "
        f"f120→f144 out to 0.5; Glare fog-glow 0.35 in template\n"
        f"- FG: {args.fg or 'none'}; BOOK overlays: none in this cut\n"
        f"- Audio bed: {args.audio_bed or 'none'} (TEMP — CUT101 V2 mix, "
        f"first 6s; no voice exists)\n"
        f"- Output: {out_mp4} ({size} bytes)\n"
        f"- Blender log: blender.log in this workdir\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
