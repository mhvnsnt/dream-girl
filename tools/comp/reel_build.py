#!/usr/bin/env python3
"""LADDER REEL builder — Dream Girl production line V4 (design §6 revised).

Builds the 5-beat ladder reel (444f / 18.50s @ 24fps, 1920x1080):
  L1 V3 talking — Tammy (GP cutout kit, kuchipaku)        72f
  L2 V3+ talking + hair wind — Tammy (kit + nabiki layer) 72f
  L3 V4 point + head tilt — Quezada (douga, Beat A)      144f
  L4 V4 mouth + ooze — Ozzie DB (kit + drip art)          96f
  L5 UNIVERSE-LANGUAGE DIP (Beat B, manga treatment)       60f

Every beat is composited through the SAME Blender template
(tools/comp/v4_comp_template.py) — BG + body + secondary + FX + grade +
glow + FG/BOOK. PIL does kit assembly (piece placement on the kits'
registered shared canvases); Blender does the composite. No interpolation
anywhere: every layer is held stills; the 48fps experiment file is frame
duplication only (see below).

Usage:
  reel_build.py [--only L1|L2|L3|L4|L5] [--skip-blender] [--skip-encode]
  Run from the worktree root. Workdir: ~/workspace/_dg-production-line-v4-20261114/reel/

Outputs (workdir):
  L1..L5/dreamgirl_ep01_ladder_<beat>.mp4   (video-only beat masters)
  dreamgirl_ep01_ladder_reel.mp4            (reel + TEMP BED)
  beat3-48fps.mp4                           (48fps experiment: L3 at 48fps
                                             by frame duplication — a 48fps
                                             CONTAINER, not 48fps drawn
                                             movement; see TIMING-CHART.md)
  frame_map.json  beats.json  REEL-BUILD-REPORT.md
"""
import argparse, json, os, shutil, subprocess, sys, time
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent.parent.parent  # worktree root
sys.path.insert(0, str(HERE / "tools" / "comp"))
from comp_cut import body_card, build_frame_map, stage_layers  # noqa: E402

WORK = Path(os.path.expanduser(
    "~/workspace/_dg-production-line-v4-20261114/reel"))
DG = Path(os.path.expanduser("~/workspace/dream-girl"))
CUT101 = Path(os.path.expanduser(
    "~/workspace/_cut101-v4-20261113/episodes/ep01/cut101-quezada-morning/cut101-v4"))
BLENDER = os.environ.get("DG_BLENDER", os.path.expanduser(
    "~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"))
TEMPLATE = HERE / "tools" / "comp" / "v4_comp_template.py"

BG_ROOM = DG / "episodes/ep01/cut101-quezada-morning/cut101-v2/plates/bg-room-v2.png"
BG_TAMMY = DG / "production/backgrounds/plates/ep01/001R/EP01_001R_BG_v001.png"
FG_BED = DG / "episodes/ep01/cut101-quezada-morning/cut101-v2/plates/fg-bed-v2.png"
FX_SHAFT = DG / "episodes/ep01/cut101-quezada-morning/cut101-v2/plates/mid-shaft-v2.png"
BOOK_101 = DG / "production/backgrounds/plates/ep01/101/EP01_101_BOOK_v001.png"
TAMMY_KIT = DG / "episodes/ep01/cut001r-tammy-puppet/pieces-v2/pieces-kit"
OZZIE_PIECES = DG / "episodes/ep01/ozzie-puppet/pieces"
OOZE_HEM = Path(os.path.expanduser(
    "~/workspace/_dg-production-line-v4-20261114/ooze-hem.png"))
MIX = DG / "episodes/ep01/cut101-quezada-morning/cut101-v2/sfx/mix.wav"

W, H = 1920, 1080


def plate_1920(src, name):
    """Pre-scale a BG plate to exactly 1920x1080 once (cached) so the
    template's per-frame Scale node is skipped (Blender 5.2: the Scale
    node resamples every frame even at 1:1)."""
    out = WORK / "_plates" / f"{name}-1920.png"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        img = Image.open(src).convert("RGB")
        img = img.resize((W, H), Image.LANCZOS)
        img.save(out, compress_level=1)
    return out


def vignette_mask_png():
    """Static vignette mask: white ellipse 1.15x frame, GaussianBlur 120 —
    the same values the template's EllipseMask+Blur nodes use, computed
    ONCE in PIL instead of per frame (the 120px blur costs ~24s/frame
    in Blender 5.2 on this VM)."""
    out = WORK / "_plates" / "vignette-mask.png"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        m = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(m)
        # ellipse semi-axes: 1.15 * 1920/2 = 1104, 1.15 * 1080/2 = 621
        d.ellipse([960 - 1104, 540 - 621, 960 + 1104, 540 + 621], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(120))
        m.save(out, compress_level=1)
    return out


def save_png(img, path):
    img.save(path, compress_level=1)


def feathered_mask(size=1080, radius=48, feather=16):
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))


CARD_MASK = feathered_mask()


def card_from_canvas(canvas, crop):
    """Crop a head region from a kit canvas, scale to a 1080 card centred
    on a transparent 1920x1080 canvas, feathered alpha. crop = (x0,y0,x1,y1)."""
    region = canvas.crop(crop)
    s = 1080 / max(region.width, region.height)
    nw, nh = int(region.width * s), int(region.height * s)
    region = region.resize((nw, nh), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    card = Image.new("RGBA", (1080, 1080), (0, 0, 0, 0))
    card.alpha_composite(region, ((1080 - nw) // 2, (1080 - nh) // 2))
    card.putalpha(ImageChops.multiply(card.split()[3], CARD_MASK))
    out.alpha_composite(card, ((W - 1080) // 2, 0))
    return out


def kit_composite(pieces, crop):
    """pieces: ordered list of RGBA images on the SAME shared canvas.
    Returns the 1920x1080 card."""
    canvas = Image.new("RGBA", pieces[0].size, (0, 0, 0, 0))
    for p in pieces:
        canvas.alpha_composite(p)
    return card_from_canvas(canvas, crop)


def load_rgba(p):
    return Image.open(p).convert("RGBA")


# ---------------------------------------------------------------- L1 / L2
TAMMY_CROP = (170, 0, 670, 600)  # head + hair region of the 940x2282 canvas
MOUTH_CYCLE = ["Closed", "E", "O", "E"]  # kuchipaku, middle biased to open


def tammy_state(mouth, eyes="open", brows="NEUTRAL", hair_front=True):
    kit = TAMMY_KIT
    parts = [load_rgba(kit / "DG_TAMMY_KIT_FRONT_HAIRBACK_COBALT.png"),
             load_rgba(kit / "DG_TAMMY_KIT_FRONT_HEADBASE.png"),
             load_rgba(kit / f"DG_TAMMY_KIT_FRONT_EYES_{eyes.upper()}.png"),
             load_rgba(kit / f"DG_TAMMY_KIT_FRONT_BROWS_{brows}.png")]
    if hair_front:
        parts.append(load_rgba(
            kit / "DG_TAMMY_KIT_FRONT_HAIRFRONT_COBALT.png"))
    parts.append(load_rgba(kit / f"DG_TAMMY_KIT_FRONT_MOUTH_{mouth.upper()}.png"))
    return parts


def stage_tammy(beat_dir, wind=False):
    """L1 (wind=False) / L2 (wind=True). Returns (body_spans, sec_spans)."""
    n = 72
    body_dir = beat_dir / "layers" / "body"
    sec_dir = beat_dir / "layers" / "secondary"
    body_dir.mkdir(parents=True, exist_ok=True)
    if wind:
        sec_dir.mkdir(parents=True, exist_ok=True)
    sway = [0, 3, 8, 5, 0, -3, -8, -5]  # card px, 8-frame nabiki cycle
    body_cache, sec_cache = {}, {}
    body_spans, sec_spans = [], []
    cur_body = cur_sec = None
    prev_body_key = prev_sec_key = None

    def span_close(spans, drawing, start, end):
        if spans and spans[-1]["drawing"] == drawing:
            spans[-1]["end"] = end
        else:
            spans.append({"drawing": drawing, "start": start, "end": end})

    for f in range(1, n + 1):
        mouth = MOUTH_CYCLE[((f - 1) // 2) % 4]
        eyes = "blink" if f in (47, 48) else "open"
        key = (mouth, eyes)
        body_id = f"tammy-mouth-{mouth}+eyes-{eyes}"
        if key == prev_body_key:
            shutil.copyfile(body_dir / f"frame_{f - 1:04d}.png",
                            body_dir / f"frame_{f:04d}.png")
        else:
            if key not in body_cache:
                body_cache[key] = kit_composite(
                    tammy_state(mouth, eyes, hair_front=not wind), TAMMY_CROP)
            save_png(body_cache[key], body_dir / f"frame_{f:04d}.png")
        prev_body_key = key
        span_close(body_spans, body_id, f, f)
        if wind:
            dx = sway[(f - 1) % 8]
            # hair-front alone, offset by the sway (lag built into the cycle)
            if dx == prev_sec_key:
                shutil.copyfile(sec_dir / f"frame_{f - 1:04d}.png",
                                sec_dir / f"frame_{f:04d}.png")
            else:
                if dx not in sec_cache:
                    hair = load_rgba(TAMMY_KIT /
                                     "DG_TAMMY_KIT_FRONT_HAIRFRONT_COBALT.png")
                    canvas = Image.new("RGBA", hair.size, (0, 0, 0, 0))
                    canvas.alpha_composite(hair)
                    sec_cache[dx] = card_from_canvas(canvas, TAMMY_CROP)
                zone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                zone.alpha_composite(sec_cache[dx], (dx, 0))
                save_png(zone, sec_dir / f"frame_{f:04d}.png")
            prev_sec_key = dx
            span_close(sec_spans, f"tammy-hairfront-sway{dx:+d}", f, f)
    return body_spans, sec_spans


# ---------------------------------------------------------------- L4
OZZIE_CROP = (200, 40, 630, 480)  # head region of the 831x1989 DB canvas
OOZE_TOP_Y = 700   # screen y where the ooze starts (just below the mouth)
OOZE_X = 835       # screen x of the drip strip's left edge
OOZE_W = 250


def ozzie_state(eyes="open", brows="NEUTRAL", mouth="REST"):
    p = OZZIE_PIECES
    return [load_rgba(p / "DG_OZZIE_DB_HEADBASE.png"),
            load_rgba(p / f"DG_OZZIE_DB_EYES_{eyes.upper()}.png"),
            load_rgba(p / f"DG_OZZIE_DB_BROWS_{brows.upper()}.png"),
            load_rgba(p / f"DG_OZZIE_DB_MOUTH_{mouth}.png")]


def ooze_strip():
    """Authentic DEADBEAU black-drip art, stretched 3x vertical into drip
    strands. Returns an RGBA image (250 x 210)."""
    drip = load_rgba(OOZE_HEM)  # 250x70, black drips, alpha from dark px
    return drip.resize((OOZE_W, 210), Image.LANCZOS)


def stage_ozzie(beat_dir):
    n = 96
    body_dir = beat_dir / "layers" / "body"
    fx_dir = beat_dir / "layers" / "fx"
    body_dir.mkdir(parents=True, exist_ok=True)
    fx_dir.mkdir(parents=True, exist_ok=True)
    strip = ooze_strip()
    cache = {}
    prev_key = None
    body_spans = []
    fx_spans = []

    def span_close(spans, drawing, start, end):
        if spans and spans[-1]["drawing"] == drawing:
            spans[-1]["end"] = end
        else:
            spans.append({"drawing": drawing, "start": start, "end": end})

    for f in range(1, n + 1):
        if f <= 24:
            eyes, brows, mouth = "open", "NEUTRAL", "REST"
        elif f <= 26:
            eyes, brows, mouth = "blink", "RAISED", "O"
        elif f <= 72:
            eyes, brows, mouth = "open", "RAISED", "O"
        elif f <= 74:
            eyes, brows, mouth = "blink", "NEUTRAL", "REST"
        else:
            eyes, brows, mouth = "open", "NEUTRAL", "REST"
        key = (eyes, brows, mouth)
        body_id = f"ozzie-db-eyes-{eyes}+brows-{brows}+mouth-{mouth}"
        if key == prev_key:
            shutil.copyfile(body_dir / f"frame_{f - 1:04d}.png",
                            body_dir / f"frame_{f:04d}.png")
        else:
            if key not in cache:
                cache[key] = kit_composite(ozzie_state(*key), OZZIE_CROP)
            save_png(cache[key], body_dir / f"frame_{f:04d}.png")
        prev_key = key
        span_close(body_spans, body_id, f, f)
        # ooze reveal: 0 until f25, 0->1 over f25-48, hold to f72,
        # 1->0 over f73-84, 0 after.
        if f < 25 or f > 84:
            r = 0.0
        elif f <= 48:
            r = (f - 24) / 24.0
        elif f <= 72:
            r = 1.0
        else:
            r = 1.0 - (f - 72) / 12.0
        fx = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if r > 0:
            vis_h = max(1, int(210 * r))
            part = strip.crop((0, 0, OOZE_W, vis_h))
            fx.alpha_composite(part, (OOZE_X, OOZE_TOP_Y))
        save_png(fx, fx_dir / f"frame_{f:04d}.png")
        span_close(fx_spans, "ooze-drip-reveal" if r > 0 else "ooze-off", f, f)
    return body_spans, fx_spans


# ---------------------------------------------------------------- L3 / L5
def stage_beatA(beat_dir):
    """L3: full Beat A f001-144 via the comp_cut path."""
    spans = build_frame_map(CUT101)
    fmap = {
        "fps": 24, "frames": 144, "tod": "morning",
        "layers": {"body": spans,
                   "secondary": {"kind": "transform-states", "spans": [
                       {"drawing": "sec-unity", "start": 1, "end": 120},
                       {"drawing": "sec-settle+6", "start": 121, "end": 124},
                       {"drawing": "sec-settle+4", "start": 125, "end": 128},
                       {"drawing": "sec-settle+3", "start": 129, "end": 132},
                       {"drawing": "sec-settle+2", "start": 133, "end": 134},
                       {"drawing": "sec-settle+1", "start": 135, "end": 136},
                       {"drawing": "sec-unity", "start": 137, "end": 144}]},
                   "fx": {"kind": "composite-plate", "spans": [
                       {"drawing": "mid-shaft-v2 (alpha ramp f45-72 in, "
                                   "f120-144 out)", "start": 1, "end": 144}]}},
        "secondary_settle": {
            "window": [121, 136],
            "offsets": {"121": 6, "123": 6, "125": 4, "127": 4, "129": 3,
                        "131": 3, "133": 2, "135": 1},
            "method": "transform-driven: head/dread zone of the body card, "
                      "soft ellipse mask, decaying Y settle after the arm "
                      "goes vertical. NOT newly drawn secondary douga."},
        "fx_ramp": [{"frame": 1, "alpha": 0.0}, {"frame": 45, "alpha": 0.0},
                    {"frame": 72, "alpha": 1.0}, {"frame": 120, "alpha": 1.0},
                    {"frame": 144, "alpha": 0.5}],
    }
    stage_layers(fmap, beat_dir, str(BG_ROOM), str(FX_SHAFT))
    return fmap


def stage_break(beat_dir):
    """L5 — FOURTH-WALL BREAK (§0.6, form (b); the dip form (a) stays
    documented in TIMING-CHART.md as the alternate). Tammy, 60f.
    The frame is a manga page: B&W manga grade + BOOK diary overlay
    (bottom-left strip, 4% opaque) over her held head (the page shows her,
    mouth Closed, brows neutral). From f25 she steps OUT of the page:
    her full-colour head (mouth O, brows RAISED — gasp/effort) rises out
    of the diary book as the OVER-FRAME layer, growing 0.45x -> 1.15x
    and rising from the book (centre ~(465,1010)) to (465,430) over
    f25-48 (smoothstep eased), holding out of the frame f49-60.
    The over-frame head bypasses the manga grade (template order: it is
    composited AFTER the manga grade), so she is in colour while the page
    world stays B&W. Movement is transform-driven (scale + translate
    states, recorded as such) — the break is gated on its own rung:
    it must READ as a deliberate step out of the page, not as a hold.
    Returns (body_spans, over_spans)."""
    n = 60
    body_dir = beat_dir / "layers" / "body"
    book_dir = beat_dir / "layers" / "book"
    over_dir = beat_dir / "layers" / "over-frame"
    body_dir.mkdir(parents=True, exist_ok=True)
    book_dir.mkdir(parents=True, exist_ok=True)
    over_dir.mkdir(parents=True, exist_ok=True)
    # In-page head: mouth Closed, brows neutral (the page's still image).
    page_head = kit_composite(tammy_state("Closed", "open", "NEUTRAL"), TAMMY_CROP)
    # Out-of-page head: mouth O, brows raised, full colour.
    out_head_card = kit_composite(tammy_state("O", "open", "RAISED"), TAMMY_CROP)
    # The card is 1080x1080 centred on a 1920x1080 canvas; extract the
    # card itself so it can be rescaled around its own centre.
    out_card = out_head_card.crop((420, 0, 1500, 1080))
    book = load_rgba(BOOK_101).resize((W, H), Image.LANCZOS)
    transparent = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    save_png(page_head, body_dir / "frame_0001.png")
    save_png(book, book_dir / "frame_0001.png")
    save_png(transparent, over_dir / "frame_0001.png")
    for f in range(2, n + 1):
        shutil.copyfile(body_dir / "frame_0001.png",
                        body_dir / f"frame_{f:04d}.png")
        shutil.copyfile(book_dir / "frame_0001.png",
                        book_dir / f"frame_{f:04d}.png")
        if f <= 24:
            # over-frame is OFF until f25 — the transparent frame must exist
            # for every frame (Blender holds the nearest frame on gaps, but
            # an explicit still per frame is the honest staging).
            shutil.copyfile(over_dir / "frame_0001.png",
                            over_dir / f"frame_{f:04d}.png")
    body_spans = [{"drawing": "tammy-head-page (mouth Closed, brows "
                              "NEUTRAL, held)", "start": 1, "end": 60}]
    over_spans = [{"drawing": "over-frame OFF (page only)", "start": 1,
                   "end": 24}]
    for f in range(25, n + 1):
        t = (f - 25) / 23.0 if f <= 48 else 1.0
        # smoothstep ease on the push
        te = t * t * (3 - 2 * t)
        s = 0.45 + 0.70 * te            # 0.45 -> 1.15
        cx, cy = 465, 1010 - 580 * te   # rise out of the book
        size = int(1080 * s)
        card = out_card.resize((size, size), Image.LANCZOS)
        frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        frame.alpha_composite(card, (int(cx - size / 2), int(cy - size / 2)))
        save_png(frame, over_dir / f"frame_{f:04d}.png")
        state = (f"over-frame push s={s:.2f} y={int(cy)}" if f <= 48
                 else "over-frame HOLD s=1.15 y=430")
        if over_spans and over_spans[-1]["drawing"] == state:
            over_spans[-1]["end"] = f
        else:
            over_spans.append({"drawing": state, "start": f, "end": f})
    return body_spans, over_spans


# ---------------------------------------------------------------- Blender
VIGNETTE_MASK = None  # set in main() after WORK exists


def run_blender(beat, bg, body_dir, sec_dir, fx_dir, fg, book_dir, tod,
                manga, push_in, n, work, over_frame_dir=None, glare=True):
    out_dir = work / "comp_frames"
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = ["xvfb-run", "-a", "env", "-u", "PYTHONPATH", BLENDER, "-b",
           "--python", str(TEMPLATE), "--",
           "--bg", str(bg),
           "--body-seq", str(body_dir),
           "--secondary-seq", str(sec_dir) if sec_dir else "",
           "--fx-seq", str(fx_dir) if fx_dir else "",
           "--fg", str(fg) if fg else "",
           "--book-seq", str(book_dir) if book_dir else "",
           "--over-frame-seq", str(over_frame_dir) if over_frame_dir else "",
           "--tod", tod, "--start", "1", "--end", str(n),
           "--out-dir", str(out_dir), "--push-in", str(push_in),
           "--vignette-mask", str(VIGNETTE_MASK)]
    if manga:
        cmd.append("--manga")
    if not glare:
        # Render-time choice (recorded in REEL-BUILD-REPORT): the Fog Glow
        # node costs ~+8s CPU/frame at 1920x1080 on this VM; it runs only
        # on L3 (the hero beat, window light). The template keeps the node.
        cmd.append("--no-glare")
    print(f"[{beat}] RUN: {' '.join(cmd)}", flush=True)
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    (work / "blender.log").write_text(
        r.stdout + "\n--- STDERR ---\n" + r.stderr)
    dt = time.time() - t0
    n_rendered = len(list(out_dir.glob("comp_*.png")))
    print(f"[{beat}] blender rc={r.returncode} in {dt:.1f}s "
          f"({dt / max(n, 1):.2f}s/frame), {n_rendered}/{n} frames rendered",
          flush=True)
    if r.returncode != 0 or n_rendered == 0:
        print(r.stdout[-1500:], flush=True)
        print(r.stderr[-1500:], file=sys.stderr, flush=True)
        return 1, dt
    return 0, dt


def encode_frames(work, out_mp4, fps=24):
    frames = sorted((work / "comp_frames").glob("comp_*.png"))
    if not frames:
        raise RuntimeError(f"no composited frames in {work}")
    print(f"encode: {len(frames)} frames -> {out_mp4}", flush=True)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-framerate", str(fps),
         "-i", str(work / "comp_frames" / "comp_%04d.png"),
         "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
         "-r", str(fps), str(out_mp4)], check=True)
    return out_mp4


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", choices=["", "L1", "L2", "L3", "L4", "L5"])
    ap.add_argument("--skip-blender", action="store_true")
    ap.add_argument("--skip-encode", action="store_true")
    args = ap.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    global VIGNETTE_MASK
    VIGNETTE_MASK = vignette_mask_png()
    bg_tammy_1920 = plate_1920(BG_TAMMY, "001R_BG_v001")
    bg_room_1920 = plate_1920(BG_ROOM, "bg-room-v2")
    report = [f"# REEL BUILD REPORT — LADDER REEL",
              f"Built: {datetime.now().astimezone().isoformat(timespec='seconds')}",
              f"Template: tools/comp/v4_comp_template.py (Blender 5.2.4, xvfb headless)",
              ""]
    beat_mp4s = []
    reel_layers = {"body": [], "secondary": [], "fx": []}
    offset = 0  # reel-relative frame offset

    def shift(spans, off):
        out = []
        for s in spans:
            d = dict(s)
            d["start"] += off
            d["end"] += off
            out.append(d)
        return out

    # --- L1 ---
    if not args.only or args.only == "L1":
        bd = WORK / "L1"
        spans, _ = stage_tammy(bd, wind=False)
        reel_layers["body"] += shift(spans, offset)
        if not args.skip_blender:
            rc, dt = run_blender("L1", bg_tammy_1920, bd / "layers" / "body", None,
                                 None, None, None, "morning", False, 1.0, 72, bd,
                                 glare=False)
            report.append(f"- L1: blender rc={rc} {dt:.1f}s; body 4 unique "
                          f"combos (3 mouths + blink); no secondary/FX.")
            if rc == 0 and not args.skip_encode:
                encode_frames(bd, WORK / "L1" / "dreamgirl_ep01_ladder_L1.mp4")
                beat_mp4s.append(WORK / "L1" / "dreamgirl_ep01_ladder_L1.mp4")
        if args.skip_blender and not args.skip_encode:
            # --skip-blender still encodes from existing comp frames
            # (previously the encode lived inside the render guard,
            # so --skip-blender silently produced no mp4).
            mp4_L1 = WORK / "L1" / "dreamgirl_ep01_ladder_L1.mp4"
            nframes_L1 = len(list((bd / "comp_frames").glob("comp_*.png")))
            if nframes_L1:
                encode_frames(bd, mp4_L1)
                beat_mp4s.append(mp4_L1)
                report.append(f"- L1: encoded from {nframes_L1} existing "
                              f"frames (no re-render, --skip-blender).")

        offset += 72
    # --- L2 ---
    if not args.only or args.only == "L2":
        bd = WORK / "L2"
        spans, sec = stage_tammy(bd, wind=True)
        reel_layers["body"] += shift(spans, offset)
        reel_layers["secondary"] += shift(
            [{"drawing": s["drawing"], "start": s["start"], "end": s["end"]}
             for s in sec], offset)
        if not args.skip_blender:
            rc, dt = run_blender("L2", bg_tammy_1920, bd / "layers" / "body",
                                 bd / "layers" / "secondary", None, None, None,
                                 "morning", False, 1.0, 72, bd, glare=False)
            report.append(f"- L2: blender rc={rc} {dt:.1f}s; secondary = "
                          f"hair-front nabiki sway, 8 states, transform-driven.")
            if rc == 0 and not args.skip_encode:
                encode_frames(bd, WORK / "L2" / "dreamgirl_ep01_ladder_L2.mp4")
                beat_mp4s.append(WORK / "L2" / "dreamgirl_ep01_ladder_L2.mp4")
        if args.skip_blender and not args.skip_encode:
            # --skip-blender still encodes from existing comp frames
            # (previously the encode lived inside the render guard,
            # so --skip-blender silently produced no mp4).
            mp4_L2 = WORK / "L2" / "dreamgirl_ep01_ladder_L2.mp4"
            nframes_L2 = len(list((bd / "comp_frames").glob("comp_*.png")))
            if nframes_L2:
                encode_frames(bd, mp4_L2)
                beat_mp4s.append(mp4_L2)
                report.append(f"- L2: encoded from {nframes_L2} existing "
                              f"frames (no re-render, --skip-blender).")

        offset += 72
    # --- L3 ---
    if not args.only or args.only == "L3":
        bd = WORK / "L3"
        fmap = stage_beatA(bd)
        reel_layers["body"] += shift(fmap["layers"]["body"], offset)
        if not args.skip_blender:
            rc, dt = run_blender("L3", bg_room_1920, bd / "layers" / "body",
                                 bd / "layers" / "secondary",
                                 bd / "layers" / "fx", FG_BED, None,
                                 "morning", False, 1.035, 144, bd)
            report.append(f"- L3: blender rc={rc} {dt:.1f}s; body 72 unique "
                          f"/ 144f = 12.0 dps (twos — ones owed, see chart); "
                          f"secondary settle f121-136 transform-driven; "
                          f"FX mid-shaft ramp.")
            if rc == 0 and not args.skip_encode:
                encode_frames(bd, WORK / "L3" / "dreamgirl_ep01_ladder_L3.mp4")
                beat_mp4s.append(WORK / "L3" / "dreamgirl_ep01_ladder_L3.mp4")
        if args.skip_blender and not args.skip_encode:
            # --skip-blender still encodes from existing comp frames
            # (previously the encode lived inside the render guard,
            # so --skip-blender silently produced no mp4).
            mp4_L3 = WORK / "L3" / "dreamgirl_ep01_ladder_L3.mp4"
            nframes_L3 = len(list((bd / "comp_frames").glob("comp_*.png")))
            if nframes_L3:
                encode_frames(bd, mp4_L3)
                beat_mp4s.append(mp4_L3)
                report.append(f"- L3: encoded from {nframes_L3} existing "
                              f"frames (no re-render, --skip-blender).")

        offset += 144
    # --- L4 ---
    if not args.only or args.only == "L4":
        bd = WORK / "L4"
        spans, fx = stage_ozzie(bd)
        reel_layers["body"] += shift(spans, offset)
        reel_layers["fx"] += shift(fx, offset)
        if not args.skip_blender:
            rc, dt = run_blender("L4", bg_room_1920, bd / "layers" / "body", None,
                                 bd / "layers" / "fx", None, None,
                                 "night", False, 1.0, 96, bd, glare=False)
            report.append(f"- L4: blender rc={rc} {dt:.1f}s; body 5 unique "
                          f"combos (REST/O + blink + brows); FX = ooze drip "
                          f"art reveal (transform, not drawn ooze).")
            if rc == 0 and not args.skip_encode:
                encode_frames(bd, WORK / "L4" / "dreamgirl_ep01_ladder_L4.mp4")
                beat_mp4s.append(WORK / "L4" / "dreamgirl_ep01_ladder_L4.mp4")
        if args.skip_blender and not args.skip_encode:
            # --skip-blender still encodes from existing comp frames
            # (previously the encode lived inside the render guard,
            # so --skip-blender silently produced no mp4).
            mp4_L4 = WORK / "L4" / "dreamgirl_ep01_ladder_L4.mp4"
            nframes_L4 = len(list((bd / "comp_frames").glob("comp_*.png")))
            if nframes_L4:
                encode_frames(bd, mp4_L4)
                beat_mp4s.append(mp4_L4)
                report.append(f"- L4: encoded from {nframes_L4} existing "
                              f"frames (no re-render, --skip-blender).")

        offset += 96
    # --- L5 ---
    if not args.only or args.only == "L5":
        bd = WORK / "L5"
        spans, over = stage_break(bd)
        reel_layers["body"] += shift(spans, offset)
        reel_layers.setdefault("over-frame", []).extend(shift(over, offset))
        if not args.skip_blender:
            rc, dt = run_blender("L5", bg_tammy_1920, bd / "layers" / "body",
                                 None, None, None, bd / "layers" / "book",
                                 "morning", True, 1.0, 60, bd,
                                 over_frame_dir=bd / "layers" / "over-frame",
                                 glare=False)
            report.append(f"- L5: blender rc={rc} {dt:.1f}s; FOURTH-WALL "
                          f"BREAK (form b): page = 1 held Tammy head under "
                          f"manga grade + BOOK diary overlay; over-frame = "
                          f"colour head (mouth O, brows raised) rising out "
                          f"of the book, 0.45x->1.15x, f25-48, hold f49-60.")
            if rc == 0 and not args.skip_encode:
                encode_frames(bd, WORK / "L5" / "dreamgirl_ep01_ladder_L5.mp4")
                beat_mp4s.append(WORK / "L5" / "dreamgirl_ep01_ladder_L5.mp4")
        if args.skip_blender and not args.skip_encode:
            # --skip-blender still encodes from existing comp frames
            # (previously the encode lived inside the render guard,
            # so --skip-blender silently produced no mp4).
            mp4_L5 = WORK / "L5" / "dreamgirl_ep01_ladder_L5.mp4"
            nframes_L5 = len(list((bd / "comp_frames").glob("comp_*.png")))
            if nframes_L5:
                encode_frames(bd, mp4_L5)
                beat_mp4s.append(mp4_L5)
                report.append(f"- L5: encoded from {nframes_L5} existing "
                              f"frames (no re-render, --skip-blender).")

        offset += 60

    # --- reel frame map + beats (only when all beats staged) ---
    if not args.only:
        fmap = {"fps": 24, "frames": offset, "tod": "mixed (see beats)",
                "cut": "LADDER-REEL L1-L5",
                "layers": {
                    "body": reel_layers["body"],
                    "secondary": {"kind": "transform-states",
                                  "spans": reel_layers["secondary"]},
                    "fx": {"kind": "composite-plate",
                           "spans": reel_layers["fx"]},
                    "over-frame": {"kind": "transform-states",
                                   "spans": reel_layers.get("over-frame", []),
                                   "note": "L5 fourth-wall break: colour head "
                                           "rising out of the diary book, "
                                           "composited AFTER the manga grade"}},
                "sources": {
                    "L1-L2": "Tammy kit pieces-v2 (approved cutout kit)",
                    "L3": "CUT101 v4 douga (assemble.py MAP f001-144)",
                    "L4": "Ozzie DB kit pieces + ooze-hem drip art (f253)",
                    "L5": "Tammy kit head (page: mouth Closed; break: mouth "
                          "O, brows raised) + BOOK EP01_101_BOOK_v001",
                    "bg": "001R_BG_v001 (L1-L2, L5), bg-room-v2 (L3-L4)",
                    "audio_bed": "CUT101 V2 mix.wav, first 18.5s (TEMP)"}}
        (WORK / "frame_map.json").write_text(json.dumps(fmap, indent=2) + "\n")
        beats = [
            {"name": "L1-V3-talking", "start": 1, "end": 72, "rung": "V3",
             "mark": "ladder-rung",
             "reason": "Ladder demonstration: talking only, no other movement"},
            {"name": "L2-V3plus-talking-wind", "start": 73, "end": 144,
             "rung": "V3+",
             "mark": "ladder-rung",
             "reason": "Ladder demonstration: talking + hair in wind"},
            {"name": "L3-V4-point-tilt", "start": 145, "end": 288, "rung": "V4",
             "mark": None, "reason": None},
            {"name": "L4-V4-mouth-ooze", "start": 289, "end": 384, "rung": "V4",
             "mark": None, "reason": None},
            {"name": "L5-fourth-wall-break", "start": 385, "end": 444,
             "rung": "UNIVERSE-LANGUAGE (fourth-wall break, V4+ quality)",
             "mark": "universe-language",
             "reason": "Fourth-wall break (§0.6 form b): Tammy steps out of "
                       "the manga page — the page (B&W manga grade + BOOK "
                       "diary overlay) holds her still image while her "
                       "full-colour head pushes up out of the diary book at "
                       "bottom-left, growing 0.45x->1.15x over f25-48 and "
                       "holding out of the frame. Deliberate universe-"
                       "language moment at V4+ quality, gated on its own rung."}]
        (WORK / "beats.json").write_text(json.dumps(beats, indent=2) + "\n")
        report.append(f"- Reel frame map: {offset}f / {offset / 24:.2f}s; "
                      f"beats.json written for the §0.6 checker.")
        # --- assemble reel (only when all 5 beat mp4s exist) ---
        if len(beat_mp4s) == 5 and not args.skip_encode:
            concat_list = WORK / "concat.txt"
            concat_list.write_text("".join(
                f"file '{p}'\n" for p in beat_mp4s))
            reel_video = WORK / "dreamgirl_ep01_ladder_reel_video.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat",
                            "-safe", "0", "-i", str(concat_list),
                            "-c:v", "libx264", "-crf", "18", "-pix_fmt",
                            "yuv420p", "-r", "24", str(reel_video)], check=True)
            bed = WORK / "temp-bed-18s5.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MIX),
                            "-t", "18.5", str(bed)], check=True)
            reel = WORK / "dreamgirl_ep01_ladder_reel.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(reel_video),
                            "-i", str(bed), "-c:v", "copy", "-c:a", "aac",
                            "-b:a", "160k", "-shortest", str(reel)], check=True)
            print(f"REEL: {reel}  {reel.stat().st_size} bytes", flush=True)
            report.append(f"- REEL: {reel} ({reel.stat().st_size} bytes, "
                          f"TEMP BED first 18.5s of CUT101 V2 mix).")
            # --- 48fps experiment: L3 at 48fps, frame duplication only ---
            b3 = WORK / "L3" / "dreamgirl_ep01_ladder_L3.mp4"
            exp48 = WORK / "beat3-48fps.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(b3),
                            "-vf", "fps=48", "-c:v", "libx264", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-r", "48", str(exp48)],
                           check=True)
            print(f"48FPS EXPERIMENT: {exp48}  {exp48.stat().st_size} bytes",
                  flush=True)
            report.append(f"- 48fps experiment: {exp48} "
                          f"({exp48.stat().st_size} bytes) — frame duplication "
                          f"ONLY, no interpolation; same 12 unique drawings/sec.")
    (WORK / "REEL-BUILD-REPORT.md").write_text("\n".join(report) + "\n")
    print("\n".join(report), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
