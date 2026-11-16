#!/usr/bin/env python3
"""Submit Akafuyu bare-body Sheet 1 MAIN (THICKER) round views to AI Horde.

Thin glue on run_horde_barebody.py's pattern (same Horde call, same model,
nsfw:true, key ONLY from the HORDE_API_KEY env var — never written, never
logged). MAIN look: long dark hair with blonde streaks; base = the hallway
sheet (v4 preps, COPIED to barebody-main-thicker/ — the preps are
identical to the slimmer run; only the prompt and OUT dir differ).

ROUND 1 (from the v2/v3 preps) FAILED on all four views — the model kept
or invented garments (FRONT sweater from the 'I LOVE NY' text outline;
3-4/SIDE kept the black jacket back + dotted/white garment; BACK kept the
whole outfit). The v4 preps remove the text + seams (torso-clean) and cap
the hair mask above the garments. ROUND 2 is a FRESH re-run from the v4
preps (--round 2 --from 0 --denoise 0.50), NOT a stage-2 on the r1 files

THICKER SPEC: "fuller" not "thicker" for thighs/hips — the BANNED
language ("wide and thick hips", "wide and thick legs", "fat", "fat ass",
"thicker everywhere") is never used. Round 1 denoise is 0.55 (not 0.50)
so the model reshapes the slimmer base into the thicker frame; the
eye-check gate is that the thick frame reads CLEARLY thicker than the
slimmer sheet, matching her real 2022 photos (fuller bust, softer waist
still defined, thicker thighs, fuller hips — NOT the "too fat"
generations).
(the r1 files are garment-invented and kept only as the failure record).

Crop sizes (v2 boxes): front 331x832, 3-4 239x813, side 249x812,
back 310x811. DIMS are aspect-matched multiples of 64.

FRONT LOCKS NOTE: the front prep's side locks are PALE in the prep (the
lock and the black jacket are one connected dark mass, so the hair mask
cannot protect the lock without also protecting the whole jacket — the
jacket is fully painted out instead, and the locks' shape survives as
pale strands + blonde streaks). The prompt names "long dark hair with
blonde streaks", so the model recolors the locks dark. The round-1
eye-check verifies the hair came out dark; if it comes back pale/blonde,
that is a stage-2 fix (hair-emphasis re-run), not a prep change.

Usage:
HORDE_API_KEY=<redacted> python3 run_horde_barebody_main.py --round 1
HORDE_API_KEY=<redacted> python3 run_horde_barebody_main.py --round 2 --from 1
"""
import sys, os, json, base64, time, hashlib, argparse
import urllib.request, urllib.error
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import build_positive, build_negative, BLACK_MD5, ROUND_SCHEDULE
ROUND_SCHEDULE[1] = {"front": 0.55, "3-4": 0.55, "side": 0.55, "back": 0.55}
ROUND_SCHEDULE[5] = {"front": 0.50, "3-4": 0.50, "side": 0.50, "back": 0.50}
ROUND_SCHEDULE[6] = {"front": 0.35, "3-4": 0.35, "side": 0.45, "back": 0.35}

BASE = "https://stablehorde.net/api/v2"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main-thicker"
MODEL = "WAI-NSFW-illustrious-SDXL"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-barebody:1.0:lane", "Content-Type": "application/json"}

# Aspect-matched to the MAIN v2 crops (front 331x832, 3-4 239x813,
# side 249x812, back 310x811) so the figure is never stretched.
DIMS = {
    "front": (384, 960),
    "3-4": (256, 896),
    "side": (256, 832),
    "back": (320, 832),
}
VIEWS = ("front", "3-4", "side", "back")

SPEC = {
    "identity": ("very large glossy dark eyes, heavy black winged eyeliner, "
                 "long full lashes, thin high arched eyebrows, heavy pink "
                 "blush draped across cheeks and nose bridge, dewy skin, "
                 "full glossy lips, soft oval face, full cheeks, small "
                 "septum piercing, freckles across nose and cheeks"),
    "hair": "long dark hair with blonde streaks",
    "skin": "light warm skin",
    "physique": "thicker curvy body, small head, fuller bust, softer waist still defined, fuller hips, fuller thighs, big ass with depth from the side and back",
    "features": "",
    "sleeve": False,
    "nails": "",
}

NEG_EXTRA = ("butterflies, butterfly motifs on the body, butterfly on the "
             "pelvis, butterfly on the face, butterfly on the chest")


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


def submit(src_path, view, denoise, seed):
    src64 = base64.b64encode(open(src_path, "rb").read()).decode()
    w, h = DIMS[view]
    body = {
        "prompt": build_positive(SPEC, view) + " ### " + build_negative(SPEC) + ", " + NEG_EXTRA,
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
    p.add_argument("--view", default="")
    p.add_argument("--seed-base", type=int, default=777000)
    p.add_argument("--from", type=int, default=0, dest="from_round",
                   help="source round: 0 = fresh from the prep files; N = "
                   "stage-2 on the round-N outputs ({view}-rN.png)")
    p.add_argument("--denoise", type=float, default=None,
                   help="override the schedule denoise for every view in "
                   "this invocation")
    a = p.parse_args()
    sched = ROUND_SCHEDULE[a.round]
    views = a.view.split(",") if a.view else list(VIEWS)
    pending = {}
    seed = a.seed_base + a.round * 1000
    for view in views:
        seed += 13
        den = a.denoise if a.denoise is not None else sched[view]
        if a.from_round == 0:
            src = os.path.join(OUT, "%s-prep.png" % view)
        else:
            src = os.path.join(OUT, "%s-r%d.png" % (view, a.from_round))
        if not os.path.exists(src):
            print("MISSING source file:", src)
            continue
        print("--- %s round %d denoise %.2f seed %d size %s src %s" % (
            view, a.round, den, seed, DIMS[view], os.path.basename(src)))
        print("POS:", build_positive(SPEC, view))
        try:
            sub = submit(src, view, den, seed)
        except Exception as e:
            print("SUBMIT FAIL", view, type(e).__name__, str(e)[:300], flush=True)
            continue
        jid = sub["id"]
        pending[jid] = (view, den)
        print("SUBMIT", view, den, jid, "kudos cost:", sub.get("kudos"),
              sub.get("warnings"), flush=True)
    t0 = time.time()
    saved = []
    while pending and time.time() - t0 < 2400:
        time.sleep(25)
        for jid in list(pending):
            view, den = pending[jid]
            try:
                chk = call("/generate/check/%s" % jid, key=api_key())
            except Exception as e:
                print("CHKERR", jid, str(e)[:100], flush=True)
                continue
            if not chk.get("is_possible", True):
                print("IMPOSSIBLE", view, den, flush=True)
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
                        print("BLACK-PLACEHOLDER", view, den, "job", jid, flush=True)
                    else:
                        path = os.path.join(OUT, "%s-r%d.png" % (view, a.round))
                        open(path, "wb").write(data)
                        print("SAVED", path, len(data), md5[:8],
                              "censored:", g.get("censored"),
                              "worker:", g.get("worker_name"), flush=True)
                        saved.append(path)
                else:
                    print("NOGEN", view, den, "faulted:", st.get("faulted"), flush=True)
                del pending[jid]
            else:
                print("wait", view, "pos", chk.get("queue_position"),
                      "eta", chk.get("wait_time"), flush=True)
    print("ROUND %d END saved:" % a.round, saved, flush=True)
    if pending:
        print("PENDING LEFT:", {k: v for k, v in pending.items()}, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
