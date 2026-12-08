#!/usr/bin/env python3
"""Submit Akafuyu NAKED pin-up posters to AI Horde (WAI-NSFW) — thin glue.

Bases: the prepainted show posters (pinups-naked/v2-prep.png,
v3-prep.png). The pin-ups are naked, sexy hentai style, in our art
style + her likeness, NO teeth (teeth are DROPPED — the sources have
gap teeth, so the prompt + negative must close the mouth).
Pose/composition reference is the Gorillaz v1 poster (leaning pin-up,
big happy smile, full-body portrait) — the v1 itself is REJECTED and
is NEVER a source, only the pose reference.

Three pin-ups:
  pinup1 (v2 base): front view, hands on hips, leaning slightly,
    big happy smile, naked, full-body portrait.
  pinup2 (v3 base): 3/4 view, twirling, big happy smile, naked,
    full-body portrait.
  pinup3 (v2 base): leaning 3/4 back view, looking over her shoulder
    with a big happy smile, naked, full-body portrait. (The hardest
    — a back view from a front base; if round 1 stays front, retry
    at a higher denoise or from the bare-body back view.)

Reads the Horde API key ONLY from the environment (HORDE_API_KEY).
Never written to a file, never logged, never put in any note.

Prompts use barebody_sheet.build_positive/build_negative with a
pin-up SPEC (same identity/hair/skin/physique as the bare-body
sheets, plus the pin-up pose + "closed lips, no teeth" and the
anatomy per pin-up). Never the word "tattoo" or "nude" in a
positive prompt (the builder enforces it). Butterflies are banned
in the negative (the "butterfly" lesson from the bare-body run).

Usage:
  HORDE_API_KEY=<key> python3 run_horde_pinups.py --round 1 [--pinup pinup1]
Polls until all submitted jobs are done (timeout 2400s) and saves
each result as {pinup}-r{round}.png in OUT. Checks the BLACK
placeholder MD5.
"""
import sys, os, json, base64, time, hashlib, argparse
import urllib.request, urllib.error
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import build_positive, build_negative, BLACK_MD5

BASE = "https://stablehorde.net/api/v2"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/pinups-naked"
MODEL = "WAI-NSFW-illustrious-SDXL"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-pinups:1.0:lane", "Content-Type": "application/json"}

# Aspect-matched to the preps (v2 960x2175 aspect .441, v3 1120x2240
# aspect .500) so the figure is never stretched.
DIMS = {
    "pinup1": (448, 1024),  # v2 base
    "pinup2": (512, 1024),  # v3 base
    "pinup3": (448, 1024),  # v2 base
    "pinup3b": (384, 1024),  # thick BACK view base (320x896, aspect .357)
}
SRC = {
    "pinup1": "v2-prep.png",
    "pinup2": "v3-prep.png",
    "pinup3": "v2-prep.png",
    "pinup3b": "back-base.png",
}
# Denoise per pin-up, round 1 (fresh from the preps, d0.50 — the
# bare-body round-1 value; higher denoise = more drift).
DENOISE = {"pinup1": 0.50, "pinup2": 0.50, "pinup3": 0.50, "pinup3b": 0.50}
PINUPS = ("pinup1", "pinup2", "pinup3", "pinup3b")

SPEC_BASE = {
    "identity": ("very large glossy dark eyes, heavy black winged eyeliner, "
                 "long full lashes, thin high arched eyebrows, heavy pink "
                 "blush draped across cheeks and nose bridge, dewy skin, "
                 "full glossy lips, soft oval face, full cheeks, small "
                 "septum piercing, freckles across nose and cheeks"),
    "hair": "bright pink and red long wavy hair with bangs",
    "skin": "light warm skin",
    "physique": "thick curvy body, small head, big ass with depth from the side and back",
    "features": "",
    "sleeve": False,
    "nails": "",
}

# Per-pin-up pose + anatomy. The mouth is named explicitly: the
# sources have gap teeth, and teeth are DROPPED — the pin-ups have
# a big happy smile with CLOSED lips and NO teeth showing.
POSE = {
    "pinup1": ("leaning pin-up pose, front view, hands on hips, leaning "
               "slightly to one side, big happy closed-lip smile, bare "
               "chest with natural areolas and "
               "nipples, bare pelvis with vulva detail, full-body portrait"),
    "pinup2": ("leaning pin-up pose, three-quarter view, twirling, one "
               "hand on her hip, big happy closed-lip smile, bare chest "
               "with natural areola and nipple, bare "
               "pelvis with vulva detail, full-body portrait"),
    "pinup3": ("leaning pin-up pose, three-quarter back view, looking "
               "over her shoulder with a big happy closed-lip smile, "
               "bare back, butt anatomy with gluteal "
               "fold, full-body portrait"),
    "pinup3b": ("leaning pin-up pose, three-quarter back view, leaning "
               "slightly to one side, looking over her shoulder with a "
               "big happy closed-lip smile, bare back, butt anatomy with "
               "gluteal fold, full-body portrait"),
}

NEG_EXTRA = ("butterflies, butterfly motifs on the body, butterfly on the "
             "pelvis, butterfly on the face, butterfly on the chest, "
             "teeth, open mouth, gap teeth, fangs, pointed teeth, "
             "clothes, clothing, shirt, dress, skirt, bra, panties, "
             "underwear, veil, sheer fabric, translucent garment, "
             "white dress, flared skirt, sheer skirt")


def api_key():
    k = os.environ.get("HORDE_API_KEY", "")
    if not k:
        raise RuntimeError("HORDE_API_KEY is not set in the environment")
    return k


def call(path, method="GET", body=None, key=None):
    data = json.dumps(body).encode() if body is not None else None
    headers = dict(UA)
    if key:
        headers["apikey"] = key
    r = urllib.request.Request(BASE + path, data=data, method=method, headers=headers)
    with urllib.request.urlopen(r, timeout=90) as resp:
        return json.loads(resp.read().decode())


def submit(src_path, pinup, denoise, seed):
    src64 = base64.b64encode(open(src_path, "rb").read()).decode()
    w, h = DIMS[pinup]
    spec = dict(SPEC_BASE)
    spec["features"] = POSE[pinup]
    # build_positive appends VIEW_ANATOMY[view]; pin-ups are not a
    # turnaround view, so pass a view whose anatomy is already in the
    # pose text and let the builder add its line too — use "front"
    # (its anatomy line duplicates the pose's, harmless).
    body = {
        "prompt": build_positive(spec, "front") + " ### " + build_negative(spec) + ", " + NEG_EXTRA,
        "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0,
                   "denoising_strength": denoise, "seed": str(seed),
                   "height": h, "width": w, "steps": 30, "n": 1,
                   "karras": True, "clip_skip": 2},
        "nsfw": True, "censor_nsfw": False, "trusted_workers": False,
        "slow_workers": True, "models": [MODEL],
        "source_image": src64, "source_processing": "img2img",
        "r2": True, "shared": False, "allow_downgrade": True,
    }
    key = api_key()
    try:
        sub = call("/generate/async", "POST", body, key)
    except urllib.error.HTTPError as e:
        if e.code in (401, 403):
            alt = os.environ.get("HORDE_API_KEY2", "")
            if alt and alt != key:
                print("key 1 auth failed (%s), trying key 2" % e.code, flush=True)
                sub = call("/generate/async", "POST", body, alt)
            else:
                raise
        else:
            raise
    return sub


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--round", type=int, default=1)
    p.add_argument("--pinup", default="")
    p.add_argument("--seed-base", type=int, default=797000)
    p.add_argument("--from", type=int, default=0, dest="from_round",
                   help="source round: 0 = fresh from the prep files; N = "
                   "stage-2 on the round-N outputs ({pinup}-rN.png)")
    p.add_argument("--denoise", type=float, default=None,
                   help="override the denoise for every pin-up in this "
                   "invocation")
    a = p.parse_args()
    pinups = a.pinup.split(",") if a.pinup else list(PINUPS)
    pending = {}
    seed = a.seed_base + a.round * 1000
    for pinup in pinups:
        seed += 13
        den = a.denoise if a.denoise is not None else DENOISE[pinup]
        if a.from_round == 0:
            src = os.path.join(OUT, SRC[pinup])
        else:
            src = os.path.join(OUT, "%s-r%d.png" % (pinup, a.from_round))
        if not os.path.exists(src):
            print("MISSING source file:", src)
            continue
        print("--- %s round %d denoise %.2f seed %d size %s src %s" % (
            pinup, a.round, den, seed, DIMS[pinup], os.path.basename(src)))
        print("POSE:", POSE[pinup])
        try:
            sub = submit(src, pinup, den, seed)
        except Exception as e:
            print("SUBMIT FAIL", pinup, type(e).__name__, str(e)[:300], flush=True)
            continue
        jid = sub["id"]
        pending[jid] = (pinup, den)
        print("SUBMIT", pinup, den, jid, "kudos cost:", sub.get("kudos"),
              sub.get("warnings"), flush=True)
    t0 = time.time()
    saved = []
    while pending and time.time() - t0 < 2400:
        time.sleep(25)
        for jid in list(pending):
            pinup, den = pending[jid]
            try:
                chk = call("/generate/check/%s" % jid, key=api_key())
            except Exception as e:
                print("CHKERR", jid, str(e)[:100], flush=True)
                continue
            if not chk.get("is_possible", True):
                print("IMPOSSIBLE", pinup, den, flush=True)
                del pending[jid]
                continue
            if chk.get("done"):
                st = call("/generate/status/%s" % jid, key=api_key())
                gens = st.get("generations") or []
                if gens:
                    g = gens[0]
                    img = g["img"]
                    if img.startswith("http"):
                        r = urllib.request.Request(
                            img, headers={"User-Agent": UA["User-Agent"]})
                        with urllib.request.urlopen(r, timeout=120) as resp:
                            data = resp.read()
                    else:
                        data = base64.b64decode(img)
                    md5 = hashlib.md5(data).hexdigest()
                    if md5 == BLACK_MD5:
                        print("BLACK-PLACEHOLDER", pinup, den, "job", jid, flush=True)
                    else:
                        path = os.path.join(OUT, "%s-r%d.png" % (pinup, a.round))
                        open(path, "wb").write(data)
                        print("SAVED", path, len(data), md5[:8],
                              "censored:", g.get("censored"),
                              "worker:", g.get("worker_name"), flush=True)
                        saved.append(path)
                else:
                    print("NOGEN", pinup, den, "faulted:", st.get("faulted"), flush=True)
                del pending[jid]
            else:
                print("wait", pinup, "pos", chk.get("queue_position"),
                      "eta", chk.get("wait_time"), flush=True)
    print("ROUND %d END saved:" % a.round, saved, flush=True)
    if pending:
        print("PENDING LEFT:", {k: v for k, v in pending.items()}, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
