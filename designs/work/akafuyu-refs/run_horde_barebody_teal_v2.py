#!/usr/bin/env python3
"""Submit Akafuyu bare-body Sheet 3 TEAL SLIMMER round 6 to AI Horde — v2 rules.

PROMPT-REBUILD-V2.md governs this run (it overrides the old plan):
- v2 positive: "detailed anime illustration, 1girl, solo, the same woman
  as in the source image, [identity], teal and blue long wavy hair, light
  warm skin, thick curvy body, SMALL head, defined waist, big ass with
  depth from the side and back, black glasses, [VIEW_ANATOMY], fine
  detailed linework, clean cel shading". NO "masterpiece, best quality".
  ONE thickness signal ("thick curvy body"). Never "tattoo" or "nude"
  in a positive (enforced — raises).
- Denoise 0.30 for every view. ONE round from the source; a failed view
  gets ONE retry from the SAME source at 0.30 with a new seed (max 2
  passes per view). NEVER stage-2 from a view's own previous-round output.
- Sources (round 6): FRONT / 3-4 / SIDE fresh from the TEAL preps
  (barebody-teal/{view}-prep.png). BACK stage-2 from the prepainted
  recolor source (barebody-teal/back-recolor-src.png — MAIN back-r6 with
  its hair painted teal by paint_teal_hair_back.py). The other three MAIN
  slimmer views carry slop (front-r4 pale wash, 3-4-r7 cropped+speckled,
  side-r5 garbled swirls) and are NOT reused.
- Output dims are aspect-matched multiples of 64 derived from each
  source (the figure is never stretched).
- Key ONLY from the HORDE_API_KEY env var — never written, never logged.
  HTTP 429 -> STOP the whole run immediately (exit 2), do not hammer.
  A censored generation is NOT saved. A BLACK placeholder is NOT saved.

Usage:
  HORDE_API_KEY=<key> python3 run_horde_barebody_teal_v2.py --round 6
  HORDE_API_KEY=<key> python3 run_horde_barebody_teal_v2.py --round 6 --view front --seed-base 799500
"""
import sys, os, json, base64, time, hashlib, argparse
import urllib.request, urllib.error
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import build_negative, BLACK_MD5, VIEW_ANATOMY
from PIL import Image

BASE = "https://stablehorde.net/api/v2"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal"
MODEL = "WAI-NSFW-illustrious-SDXL"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-barebody:1.0:lane", "Content-Type": "application/json"}
VIEWS = ("front", "3-4", "side", "back")
DENOISE = 0.30

SPEC = {
    "identity": ("very large glossy dark eyes, heavy black winged eyeliner, "
                 "long full lashes, thin high arched eyebrows, heavy pink "
                 "blush draped across cheeks and nose bridge, dewy skin, "
                 "full glossy lips, soft oval face, full cheeks, small "
                 "septum piercing, freckles across nose and cheeks"),
    "hair": "teal and blue long wavy hair",
    "skin": "light warm skin",
    "physique": ("thick curvy body, SMALL head, defined waist, big ass "
                 "with depth from the side and back"),
    "features": "black glasses",
    "sleeve": False,
    "nails": "",
}

NEG_EXTRA = ("butterflies, butterfly motifs on the body, butterfly on the "
             "pelvis, butterfly on the face, butterfly on the chest")

# v2 sources: fresh preps, except BACK which is the prepainted recolor.
SOURCES = {
    "front": os.path.join(OUT, "front-prep.png"),
    "3-4": os.path.join(OUT, "3-4-prep.png"),
    "side": os.path.join(OUT, "side-prep.png"),
    "back": os.path.join(OUT, "back-recolor-src.png"),
}


def build_positive_v2(spec, view):
    """v2 positive prompt. Never 'tattoo' or 'nude' — enforced."""
    parts = [
        "detailed anime illustration, 1girl, solo",
        "the same woman as in the source image, " + spec["identity"],
        spec["hair"],
        spec["skin"],
        spec["physique"],
    ]
    if spec.get("features"):
        parts.append(spec["features"])
    parts.append(VIEW_ANATOMY[view])
    parts.append("fine detailed linework, clean cel shading")
    prompt = ", ".join(parts)
    low = prompt.lower()
    for banned in ("tattoo", "nude"):
        if banned in low:
            raise ValueError("prompt rule violated: %r banned from positives"
                             % banned)
    return prompt


def dims_for(src_path):
    """Aspect-matched output dims (multiples of 64) from the source size."""
    w, h = Image.open(src_path).size
    rw = max(256, int(round(w / 64.0)) * 64)
    rh = max(256, int(round(h / 64.0)) * 64)
    return (rw, rh)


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
    w, h = dims_for(src_path)
    body = {
        "prompt": build_positive_v2(SPEC, view) + " ### " + build_negative(SPEC) + ", " + NEG_EXTRA,
        "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0,
                   "denoising_strength": denoise, "seed": str(seed),
                   "height": h, "width": w, "steps": 30, "n": 1,
                   "karras": True, "clip_skip": 2},
        "nsfw": True, "censor_nsfw": False, "trusted_workers": False,
        "slow_workers": True, "models": [MODEL],
        "source_image": src64, "source_processing": "img2img",
        "r2": True, "shared": False, "allow_downgrade": True,
    }
    try:
        sub = call("/generate/async", "POST", body, api_key())
    except urllib.error.HTTPError as e:
        if e.code == 429:
            print("RATE-LIMITED 429 on submit for %s — STOPPING whole run" % view, flush=True)
            sys.exit(2)
        if e.code in (401, 403):
            print("AUTH-FAILED %s on submit for %s — STOPPING" % (e.code, view), flush=True)
            sys.exit(3)
        raise
    return sub


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--round", type=int, default=6)
    p.add_argument("--view", default="")
    p.add_argument("--seed-base", type=int, default=799000)
    p.add_argument("--denoise", type=float, default=DENOISE)
    p.add_argument("--src-override", default="",
                   help="comma list view=path to override a source file")
    a = p.parse_args()
    srcs = dict(SOURCES)
    for pair in (a.src_override.split(",") if a.src_override else []):
        v, path = pair.split("=", 1)
        srcs[v.strip()] = path.strip()
    views = a.view.split(",") if a.view else list(VIEWS)
    pending = {}
    seed = a.seed_base + a.round * 1000
    for view in views:
        seed += 13
        src = srcs[view]
        if not os.path.exists(src):
            print("MISSING source file:", src)
            continue
        print("--- %s round %d denoise %.2f seed %d size %s src %s" % (
            view, a.round, a.denoise, seed, dims_for(src), os.path.basename(src)))
        print("POS:", build_positive_v2(SPEC, view))
        try:
            sub = submit(src, view, a.denoise, seed)
        except SystemExit:
            raise
        except Exception as e:
            print("SUBMIT FAIL", view, type(e).__name__, str(e)[:300], flush=True)
            continue
        jid = sub["id"]
        pending[jid] = (view, a.denoise)
        print("SUBMIT", view, a.denoise, jid, "kudos cost:", sub.get("kudos"),
              sub.get("warnings"), flush=True)
    t0 = time.time()
    saved = []
    while pending and time.time() - t0 < 2400:
        time.sleep(25)
        for jid in list(pending):
            view, den = pending[jid]
            try:
                chk = call("/generate/check/%s" % jid, key=api_key())
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    print("RATE-LIMITED 429 on check for %s — waiting 120s" % view, flush=True)
                    time.sleep(120)
                else:
                    print("CHKERR", jid, str(e)[:100], flush=True)
                continue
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
                    if g.get("censored"):
                        print("CENSORED", view, den, "job", jid, "- NOT saved", flush=True)
                    else:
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
