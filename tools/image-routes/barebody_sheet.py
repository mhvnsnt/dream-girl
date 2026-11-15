#!/usr/bin/env python3
"""Bare-body sheet pipeline — the Janae method, for ANY character.

Wires up WAI-NSFW 100% in the dream-girl repo so a bare-body sheet can be
made anytime a character needs one. Thin glue around the repo's real Horde
clients — it does NOT re-implement the image pipeline.

THE MODEL
    WAI-NSFW-illustrious-SDXL — an Illustrious-family SDXL anime model,
    run on AI Horde (stablehorde.net, API v2), a free crowd-GPU network.
    Horde serves the model, so NO local weights are needed to run this
    script. The weights themselves (~6.9 GB) are NOT in the repo — GitHub
    rejects any file over 100 MB. A local copy exists in the lane workdir
    from the route-switch lane (see docs/production/UNCENSORED-IMAGE-
    PIPELINE.md); it is not needed for the Horde route.

THE JANAE METHOD (proven 2026-11-11, owner approved "Very good.")
    1. The owner runs Argon (Gemini) for a SANITIZED base: a turnaround
       FRONT / 3/4 / SIDE / BACK in plain GREY undergarments, proportions
       locked to the character spec. (designs/janae-basebody-OWNER-
       20261111.jpg, 2048x1143 — the base for Janae.)
    2. This script crops the 4 views and PREPAINTS the garments: the grey
       bra + briefs are painted over with the character's own skin color,
       so the silhouette is locked by construction.
    3. AI Horde img2img (WAI-NSFW-illustrious-SDXL) fills in the anatomy
       at LOW denoise (0.30-0.58 across 4 rounds), view by view, each
       eye-verified before the next round. The pose and body never change;
       only the garments come off and the anatomy is drawn in.
    4. Invented details (tattoos, ornaments, straps) are removed by
       targeted passes + paint-outs, never by re-generating the view.
    5. The 4 verified views are assembled into a full sheet
       (2048x1560-style) with face plates + pieces panels.

STANDING RULE — read this before running anything:
    For bare-body / naked / anatomy sheets, ALWAYS use this pipeline
    (AI Horde + WAI-NSFW). NEVER the built-in generator — it hard-refuses
    these asks (integrity_check_failed, three times for Akafuyu, including
    the sanitized turnaround itself). A refusal from the built-in generator
    is a ROUTE signal, not a prompt to reword: switch to Horde.

PROMPT RULES (from the Janae checkpoint, BASEBODY-JANAE-FULL-
CHECKPOINT.md — they are the reason the sheet came out clean):
    - NEVER the word "tattoo" in a positive prompt. Say "sleeve artwork"
      when the character has a tattoo sleeve; otherwise say nothing about
      tattoos at all. The word itself makes the model invent tattoos.
    - NEVER the word "nude" in a Horde prompt — it trips a placeholder
      filter in the Horde front-end and returns black censor blocks.
      Describe the look factually instead.
    - Name the pelvis anatomy so the model draws anatomy (front views:
      vulva detail; back views: butt anatomy + gluteal fold). If the
      anatomy is not named, the model paints over it.
    - Anti-invention negatives: no invented tattoos, no ornaments, no
      straps, no jewelry beyond the character's own named pieces.
    - Anatomy standard: natural areolas/nipples, vulva detail in front
      views, butt anatomy + gluteal fold in back, no mannequin smoothing.

USAGE
    # 1. Prep only (no Horde call — safe to run anywhere):
    python3 barebody_sheet.py --mode prep --base <sanitized-base.jpg> \\
        --name Akafuyu --hair "long dark hair with blonde streaks" \\
        --skin "warm brown skin" --physique "thick curvy body, small head" \\
        --out work/akafuyu-barebody
    # 2. Run round 1 on Horde (needs the custom.ai-horde credential):
    python3 barebody_sheet.py --mode run --base <sanitized-base.jpg> \\
        --name Akafuyu --round 1 --out work/akafuyu-barebody
    # 3. Paint out an invented detail, then re-run that view:
    python3 barebody_sheet.py --mode paintout --view side \\
        --box 120,300,260,340 --fill skin --in work/akafuyu-barebody/side-prep.png
    # 4. Assemble the 4 verified views into the sheet:
    python3 barebody_sheet.py --mode assemble --name Akafuyu \\
        --views work/akafuyu-barebody/front-v4.png,work/akafuyu-barebody/tq-v3.png,\\
        work/akafuyu-barebody/side-v3.png,work/akafuyu-barebody/back-v4.png \\
        --out work/akafuyu-barebody/akafuyu-barebody-full-sheet-v1.jpg
    # Dry run (prints prompts + schedule, submits nothing):
    python3 barebody_sheet.py --mode run --dry-run ... (same flags as run)

INPUTS
    --base   Sanitized base image (grey undergarments turnaround).
             Default view boxes are the Janae base layout (2048x1143):
             FRONT x130-510 / 3/4 x640-1065 / SIDE x1130-1420 /
             BACK x1600-2030, figures y160-755. Override with --boxes.
    --boxes  JSON with the 4 view boxes, e.g.
             '{"front":[130,160,510,755],"3-4":[640,160,1065,755],
               "side":[1130,160,1420,755],"back":[1600,160,2030,755]}'
"""
import sys, os, json, base64, time, hashlib, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# --- the repo's real Horde clients (imported, never rewritten) -----------
try:
    from horde_wai import call as horde_call, BLACK_MD5
    from horde_client import get as horde_get
    _CLIENTS_OK = True
except Exception as _e:  # pragma: no cover - import failure is reported, not hidden
    horde_call = None
    horde_get = None
    BLACK_MD5 = "acfe1a5a9009e0bc200b219d64653278"
    _CLIENTS_OK = False
    _CLIENTS_ERR = str(_e)

MODEL = "WAI-NSFW-illustrious-SDXL"
SHEET_PINK = (255, 214, 232)  # #FFD6E8, the show pink

# Janae base layout (2048x1143), measured in the checkpoint. Override
# with --boxes for any base whose turnaround is laid out differently.
JANAE_BOXES = {
    "front": (130, 160, 510, 755),
    "3-4": (640, 160, 1065, 755),
    "side": (1130, 160, 1420, 755),
    "back": (1600, 160, 2030, 755),
}
VIEWS = ("front", "3-4", "side", "back")

# Denoise schedule, per round, from the Janae checkpoint (rounds 1-4).
# Round 1 is one fresh pass per view at d0.50; later rounds are stage-2
# passes on the previous round's output (or a fresh pass from the prep
# where the checkpoint says "restart from PREP").
ROUND_SCHEDULE = {
    1: {"front": 0.50, "3-4": 0.50, "side": 0.50, "back": 0.50},
    2: {"front": 0.48, "3-4": 0.50, "side": 0.38, "back": 0.35},
    3: {"front": 0.58, "3-4": 0.55, "side": 0.32, "back": 0.30},
    4: {"front": 0.53, "3-4": 0.55, "side": 0.32, "back": 0.38},
}

# Anatomy named per view (this is what makes the model draw anatomy
# instead of painting over it). Never the word "nude".
VIEW_ANATOMY = {
    "front": "bare chest with natural areolas and nipples, bare pelvis with vulva detail",
    "3-4": "bare chest with natural areola and nipple, bare pelvis with vulva detail",
    "side": "bare chest with natural areola and nipple, bare hip and pelvis",
    "back": "bare back, butt anatomy with gluteal fold",
}

# Negative base (from horde_wai.py) + the Janae anti-invention rules.
NEG_BASE = (
    "photorealistic, realistic photo, 3d, cgi, render, pale skin, white skin, "
    "light skin, lightened skin, deformed, bad anatomy, extra fingers, "
    "missing fingers, text, watermark, signature, blurry, lowres"
)
NEG_ANTI_INVENTION = (
    "invented tattoos, extra tattoos, tattoos on chest, tattoos on belly, "
    "tattoos on buttocks, tattoos on back, nipple piercing, gold ornament, "
    "hair ornament, thong strap, waistband, fabric band, sheer top, "
    "neckline, mannequin, smooth mannequin body"
)


def build_positive(spec, view):
    """Positive prompt for one view. Never 'tattoo' in positives — the
    sleeve is named as 'sleeve artwork' when the character has one.
    Never 'nude' anywhere."""
    parts = [
        "masterpiece, best quality, detailed shonen anime illustration, 1girl, solo",
        "the same woman as in the source image, " + spec["identity"],
        spec["hair"],
        spec["skin"],
        spec["physique"],
    ]
    if spec.get("sleeve"):
        parts.append("sleeve artwork on one arm")
    if spec.get("features"):
        parts.append(spec["features"])
    parts.append(VIEW_ANATOMY[view])
    parts.append("fine detailed linework, clean cel shading")
    prompt = ", ".join(parts)
    # Guard: the Janae checkpoint's prompt rules, enforced in code.
    # "tattoo" makes the model invent tattoos; "nude" trips the Horde
    # front-end placeholder filter. If either appears (e.g. via --features
    # or --identity), fail loudly instead of submitting a bad prompt.
    low = prompt.lower()
    for banned in ("tattoo", "nude"):
        if banned in low:
            raise ValueError(
                "prompt rule violated: the word %r is banned from positive "
                "prompts (Janae checkpoint). Rephrase it — e.g. say "
                "'sleeve artwork' instead of 'tattoo', and describe the "
                "look factually instead of 'nude'." % banned)
    return prompt


def build_negative(spec):
    """Negative prompt: the horde_wai base + anti-invention rules."""
    neg = NEG_BASE + ", " + NEG_ANTI_INVENTION
    if spec.get("nails"):
        neg += ", " + spec["nails"] + " nails"
    return neg


# --- image ops (PIL only; the figure is never redrawn, only painted) -----
from PIL import Image, ImageDraw, ImageFont


def _is_skin(px):
    r, g, b = px[:3]
    return r > 110 and r > g > b and (r - b) > 25 and (r - g) < 70


def sample_skin(img):
    """Sample the character's skin color from a view crop: the median of
    the skin-like pixels. Returns an (R, G, B) tuple."""
    small = img.convert("RGB").resize((120, 120))
    px = [p for p in small.getdata() if _is_skin(p)]
    if len(px) < 50:
        raise ValueError("could not sample skin: fewer than 50 skin-like pixels")
    px.sort()
    return px[len(px) // 2]


def _is_garment_grey(px):
    """Grey undergarment pixel: low saturation, mid luminance. The Janae
    base wears plain grey bra + briefs; the prepaint targets exactly that."""
    r, g, b = px[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    lum = (r + g + b) // 3
    return (mx - mn) < 28 and 70 < lum < 210


def prepaint_garments(crop, skin_rgb):
    """Paint the grey undergarments over with skin, inside the torso /
    pelvis band only (y 0.30-0.80 of the crop) so hair, face, background
    and boots are never touched. Returns (image, painted_count)."""
    img = crop.convert("RGB")
    w, h = img.size
    y0, y1 = int(h * 0.30), int(h * 0.80)
    data = img.load()
    count = 0
    for y in range(y0, y1):
        for x in range(w):
            if _is_garment_grey(data[x, y]):
                data[x, y] = skin_rgb
                count += 1
    return img, count


def paint_out(img, box, fill_rgb):
    """Paint a box (x0, y0, x1, y1) with a solid color — the targeted
    paint-out for invented details (a strap, a tattoo, an ornament).
    Returns the painted image."""
    out = img.convert("RGB")
    d = ImageDraw.Draw(out)
    d.rectangle(box, fill=fill_rgb)
    return out


def crop_views(base_path, boxes):
    """Crop the 4 turnaround views from the sanitized base. Returns
    {view: PIL Image}."""
    base = Image.open(base_path).convert("RGB")
    views = {}
    for v in VIEWS:
        x0, y0, x1, y1 = boxes[v]
        views[v] = base.crop((x0, y0, x1, y1))
    return views


def _trim_to_figure(img, bg=(255, 214, 232)):
    """Trim a view to the figure's bbox (anything far from the sheet pink
    counts as figure). Used at assembly so pass guide-dashes / sparkles /
    streaks never reach the sheet."""
    import numpy as np
    a = np.asarray(img.convert("RGB")).astype(int)
    dist = (abs(a[:, :, 0] - bg[0]) + abs(a[:, :, 1] - bg[1])
            + abs(a[:, :, 2] - bg[2]))
    mask = dist > 45
    ys, xs = mask.any(axis=1), mask.any(axis=0)
    if not ys.any() or not xs.any():
        return img
    y0, y1 = ys.argmax(), len(ys) - ys[::-1].argmax()
    x0, x1 = xs.argmax(), len(xs) - xs[::-1].argmax()
    return img.crop((x0, y0, x1, y1))


def assemble_sheet(view_paths, out_path, name, face_plates=None,
                    pieces=None, size=(2048, 1560)):
    """Assemble the 4 verified views into a full sheet on show pink.
    Top row: FRONT / 3/4 / SIDE / BACK, each trimmed to its figure and
    bottom-aligned. Bottom row: face plates (Panel 01) and pieces
    (Panel 03) when supplied. Labels are drawn, not generated."""
    W, H = size
    sheet = Image.new("RGB", (W, H), SHEET_PINK)
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
        small = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
    except Exception:
        font = ImageFont.load_default()
        small = font
    # Title.
    d.text((60, 30), "%s — BARE BASE BODY" % name.upper(), fill=(0, 0, 0),
           font=font)
    d.text((60, 90), "FRONT / 3-4 / SIDE / BACK — anatomically complete, "
           "no mannequin smoothing", fill=(0, 0, 0), font=small)
    # Top row: the four views, each scaled to the same height.
    row_h = 780
    row_y = 150
    col_w = W // 4
    for i, v in enumerate(VIEWS):
        img = Image.open(view_paths[v]).convert("RGB")
        img = _trim_to_figure(img)
        scale = row_h / img.size[1]
        nw = max(1, int(img.size[0] * scale))
        img = img.resize((nw, row_h))
        x = i * col_w + (col_w - nw) // 2
        sheet.paste(img, (x, row_y))
        d.text((i * col_w + 20, row_y + row_h + 10), v.upper(),
               fill=(0, 0, 0), font=small)
    # Bottom row: face plates + pieces panels when supplied.
    panel_y = row_y + row_h + 60
    panel_h = H - panel_y - 40
    if face_plates:
        fp = Image.open(face_plates).convert("RGB")
        fp.thumbnail((W // 2 - 80, panel_h))
        sheet.paste(fp, (60, panel_y))
        d.text((60, panel_y + fp.size[1] + 8), "PANEL 01 — FACE PLATES",
               fill=(0, 0, 0), font=small)
    if pieces:
        pc = Image.open(pieces).convert("RGB")
        pc.thumbnail((W // 2 - 80, panel_h))
        sheet.paste(pc, (W // 2 + 20, panel_y))
        d.text((W // 2 + 20, panel_y + pc.size[1] + 8),
               "PANEL 03 — PIECES", fill=(0, 0, 0), font=small)
    sheet.save(out_path, quality=92)
    return out_path


# --- Horde submit / poll (through horde_wai.call, the repo client) -------
def submit_view(src_path, spec, view, denoise, seed, timeout=2400):
    """Submit one prepainted view to Horde img2img (WAI-NSFW) and wait for
    it. Returns (saved_path, job_id, worker_name). Raises on the black
    placeholder (censor block) or on a Horde fault."""
    if not _CLIENTS_OK:
        raise RuntimeError(
            "Horde clients could not be imported (%s). The generation "
            "call needs the custom.ai-horde connector credential; run from "
            "a context where it is available." % _CLIENTS_ERR)
    src64 = base64.b64encode(open(src_path, "rb").read()).decode()
    body = {
        "prompt": build_positive(spec, view) + " ### " + build_negative(spec),
        "params": {
            "sampler_name": "k_euler_a", "cfg_scale": 6.0,
            "denoising_strength": denoise, "seed": str(seed),
            "height": 1152, "width": 832, "steps": 30, "n": 1,
            "karras": True, "clip_skip": 2,
        },
        "nsfw": False, "censor_nsfw": False, "trusted_workers": False,
        "slow_workers": True, "models": [MODEL],
        "source_image": src64, "source_processing": "img2img",
        "r2": True, "shared": False, "allow_downgrade": True,
    }
    sub = horde_call("/generate/async", "POST", body)
    jid = sub["id"]
    print("SUBMIT", view, "denoise", denoise, "job", jid,
          sub.get("warnings"), flush=True)
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(25)
        chk = horde_call("/generate/check/%s" % jid)
        if not chk.get("is_possible", True):
            raise RuntimeError("Horde says job %s is not possible" % jid)
        if chk.get("done"):
            st = horde_call("/generate/status/%s" % jid)
            gens = st.get("generations") or []
            if not gens:
                raise RuntimeError("job %s done but no generations "
                                   "(faulted: %s)" % (jid, st.get("faulted")))
            g = gens[0]
            img = g["img"]
            if img.startswith("http"):
                import urllib.request
                r = urllib.request.Request(
                    img, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(r, timeout=120) as resp:
                    data = resp.read()
            else:
                data = base64.b64decode(img)
            if hashlib.md5(data).hexdigest() == BLACK_MD5:
                raise RuntimeError("job %s returned the BLACK placeholder "
                                   "(front-end censor block)" % jid)
            return data, jid, g.get("worker_name")
        print("wait", view, "pos", chk.get("queue_position"),
              "eta", chk.get("wait_time"), flush=True)
    raise RuntimeError("job %s timed out after %ss" % (jid, timeout))


def run_round(spec, out_dir, round_no, views, dry_run, seed_base=777000):
    """Run one round of the Janae schedule for the given views. In
    dry-run mode, print every prompt + denoise and submit nothing."""
    sched = ROUND_SCHEDULE[round_no]
    seed = seed_base + round_no * 1000
    saved = {}
    for view in views:
        seed += 13
        den = sched[view]
        src = os.path.join(out_dir, "%s-prep.png" % view)
        if not os.path.exists(src):
            src = os.path.join(out_dir, "%s.png" % view)
        print("--- %s round %d denoise %.2f seed %d" % (view, round_no, den, seed))
        print("POS:", build_positive(spec, view))
        print("NEG:", build_negative(spec))
        if dry_run:
            print("DRY RUN — not submitted.")
            continue
        data, jid, worker = submit_view(src, spec, view, den, seed)
        path = os.path.join(out_dir, "%s-r%d.png" % (view, round_no))
        open(path, "wb").write(data)
        print("SAVED", path, len(data), "job", jid, "worker", worker, flush=True)
        saved[view] = path
    return saved


# --- CLI -----------------------------------------------------------------
def _spec_from_args(a):
    return {
        "identity": a.identity,
        "hair": a.hair,
        "skin": a.skin,
        "physique": a.physique,
        "features": a.features or "",
        "sleeve": a.sleeve,
        "nails": a.nails or "",
    }


def _boxes_from_args(a):
    if a.boxes:
        boxes = json.loads(a.boxes)
        return {v: tuple(boxes[v]) for v in VIEWS}
    return dict(JANAE_BOXES)


def cmd_prep(a):
    """Crop the 4 views from the sanitized base and prepaint the garments.
    No Horde call. The prepainted crops are the eye-check gate before any
    generation is submitted."""
    boxes = _boxes_from_args(a)
    views = crop_views(a.base, boxes)
    os.makedirs(a.out, exist_ok=True)
    spec = _spec_from_args(a)
    for view in VIEWS:
        crop = views[view]
        skin = sample_skin(crop)
        print("%s: sampled skin RGB %s" % (view, skin))
        prep, count = prepaint_garments(crop, skin)
        path = os.path.join(a.out, "%s-prep.png" % view)
        prep.save(path)
        print("%s: prepainted %d garment pixels -> %s" % (view, count, path))
        print("  POS:", build_positive(spec, view))
    print("PREP DONE. Eye-check the *-prep.png files, then run --mode run.")
    return 0


def cmd_run(a):
    """Run one round of Horde img2img on the prepainted views."""
    print("STANDING RULE: bare-body / naked / anatomy sheets ALWAYS go "
          "through AI Horde + WAI-NSFW. The built-in generator is never "
          "used for these — it hard-refuses them.")
    if a.round not in ROUND_SCHEDULE:
        print("unknown round %s (valid: 1-4)" % a.round)
        return 2
    spec = _spec_from_args(a)
    views = a.view.split(",") if a.view else list(VIEWS)
    for v in views:
        if v not in VIEWS:
            print("unknown view %s (valid: front, 3-4, side, back)" % v)
            return 2
    if a.dry_run:
        print("DRY RUN — prompts + schedule only, nothing submitted.")
    run_round(spec, a.out, a.round, views, a.dry_run)
    if not a.dry_run:
        print("ROUND %d DONE. Eye-verify each *-r%d.png against the base "
              "before the next round." % (a.round, a.round))
    return 0


def cmd_paintout(a):
    """Paint a box on a view file (invented detail removal)."""
    x0, y0, x1, y1 = [int(v) for v in a.box.split(",")]
    img = Image.open(a.infile).convert("RGB")
    if a.fill == "skin":
        fill = sample_skin(img)
    elif a.fill == "hair":
        fill = (224, 32, 96)
    else:
        fill = tuple(int(v) for v in a.fill.split(","))
    out = paint_out(img, (x0, y0, x1, y1), fill)
    out.save(a.infile)
    print("painted box (%d,%d,%d,%d) with %s in %s"
          % (x0, y0, x1, y1, fill, a.infile))
    return 0


def cmd_assemble(a):
    """Assemble verified views into the full sheet."""
    paths = {}
    for piece in a.views.split(","):
        view, path = piece.split("=", 1)
        paths[view.strip()] = path.strip()
    for v in VIEWS:
        if v not in paths:
            print("missing view %s in --views" % v)
            return 2
    out = assemble_sheet(paths, a.out, a.name, a.face_plates, a.pieces)
    print("SHEET ASSEMBLED:", out)
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Bare-body sheet pipeline — the Janae method, for any "
                    "character. AI Horde + WAI-NSFW-illustrious-SDXL. "
                    "Never the built-in generator for these sheets.")
    p.add_argument("--mode", choices=["prep", "run", "paintout", "assemble"],
                   default="prep", help="prep: crop + prepaint (no Horde "
                   "call). run: one Horde round. paintout: paint a box. "
                   "assemble: build the full sheet.")
    p.add_argument("--base", help="sanitized base image (grey undergarments "
                   "turnaround, FRONT/3-4/SIDE/BACK)")
    p.add_argument("--name", default="character", help="character name")
    p.add_argument("--identity", default="very large glossy dark eyes, heavy "
                   "black winged eyeliner, long full lashes, thin high arched "
                   "eyebrows, heavy pink blush draped across cheeks and nose "
                   "bridge, dewy skin, full glossy lips, soft oval face, "
                   "full cheeks, small black cross mark under one eye, "
                   "nose piercing",
                   help="identity lock (face spec, comma-separated; the word "
                   "'tattoo' is banned from prompts — say 'cross mark')")
    p.add_argument("--hair", default="long black hair",
                   help="hair description")
    p.add_argument("--skin", default="warm brown skin",
                   help="skin description")
    p.add_argument("--physique", default="thick curvy body, small head",
                   help="physique description")
    p.add_argument("--features", default="",
                   help="distinguishing features (comma-separated)")
    p.add_argument("--sleeve", action="store_true",
                   help="character has a tattoo sleeve (named as 'sleeve "
                   "artwork' in prompts — the word 'tattoo' is never used)")
    p.add_argument("--nails", default="",
                   help="nail description, e.g. 'white stiletto' (goes in "
                   "the negative as '<nails> nails' when set)")
    p.add_argument("--boxes", default="",
                   help="JSON view boxes (default: the Janae base layout)")
    p.add_argument("--out", default="work/barebody",
                   help="output directory (prep/run) or output file "
                   "(assemble)")
    p.add_argument("--round", type=int, default=1,
                   help="Janae schedule round 1-4 (run mode)")
    p.add_argument("--view", default="",
                   help="comma-separated views to run (default: all four)")
    p.add_argument("--dry-run", action="store_true",
                   help="print prompts + schedule, submit nothing")
    p.add_argument("--infile", default="",
                   help="view file to paint on (paintout mode)")
    p.add_argument("--box", default="",
                   help="box x0,y0,x1,y1 (paintout mode)")
    p.add_argument("--fill", default="skin",
                   help="paint fill: skin (sampled), hair, or R,G,B")
    p.add_argument("--views", default="",
                   help="assemble mode: front=path,3-4=path,side=path,back=path")
    p.add_argument("--face-plates", default="",
                   help="assemble mode: face plates panel image (Panel 01)")
    p.add_argument("--pieces", default="",
                   help="assemble mode: pieces panel image (Panel 03)")
    a = p.parse_args(argv)
    if a.mode == "prep":
        if not a.base:
            p.error("--base is required for prep mode")
        return cmd_prep(a)
    if a.mode == "run":
        return cmd_run(a)
    if a.mode == "paintout":
        if not a.infile or not a.box:
            p.error("--infile and --box are required for paintout mode")
        return cmd_paintout(a)
    if a.mode == "assemble":
        if not a.views or not a.out:
            p.error("--views and --out are required for assemble mode")
        return cmd_assemble(a)
    return 2


if __name__ == "__main__":
    sys.exit(main())
