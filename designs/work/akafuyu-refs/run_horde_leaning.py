#!/usr/bin/env python3
"""Submit the Akafuyu NAKED leaning pin-up to AI Horde (WAI-NSFW).

Base: pinups-naked/leaning-prep.png — the Gorillaz v1 poster with the
leopard coat + black dress + pink butterfly prepainted with the
poster's warm skin (prep_pinup_leaning_v4.py). The v1 is the POSE
reference only (leaning pin-up, big happy smile, full-body portrait);
the style is OUR show style (sexy hentai anime, B&W manga ink +
screentone on show pink), NO teeth (closed-lip smile).

Reads the Horde API key ONLY from the environment (HORDE_API_KEY).
Never written to a file, never logged, never put in any note.

Usage:
  HORDE_API_KEY=<key> python3 run_horde_leaning.py --round 1 [--denoise 0.50] [--from 0]
  --from N = stage-2 on the round-N output (leaning-rN.png).
Polls until the job is done (timeout 2400s) and saves as
leaning-r{round}.png in OUT. Checks the BLACK placeholder MD5.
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
SRC = os.path.join(OUT, "leaning-prep.png")
W, H = 512, 1024  # prep is 1120x2240, aspect 0.500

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
POSE = ("leaning pin-up pose, front view, leaning to one side, one hand "
        "resting on her hip, big happy closed-lip smile, mouth closed, "
        "lips closed, no teeth showing, bare neck, no jewelry, no "
        "accessories, bare chest with "
        "natural areolas and nipples, bare pelvis with vulva detail, "
        "white leg warmers and black platform boots with buckles, "
        "full-body portrait")
NEG_EXTRA = ("butterflies, butterfly motifs on the body, butterfly on the "
             "pelvis, butterfly on the face, butterfly on the chest, "
             "teeth, open mouth, gap teeth, fangs, pointed teeth, grin, "
             "open smile, choker, collar, necklace, bell, pendant, "
             "jewelry, earrings, wings, horns, spikes, wristband, watch, "
             "bracelet, wrist cuff, "
             "clothes, clothing, shirt, dress, skirt, bra, panties, "
             "underwear, veil, sheer fabric, translucent garment, "
             "white dress, flared skirt, sheer skirt, leopard print, "
             "leopard coat, fur coat")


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


def submit(src_path, denoise, seed):
    src64 = base64.b64encode(open(src_path, "rb").read()).decode()
    spec = dict(SPEC_BASE)
    spec["features"] = POSE
    body = {
        "prompt": build_positive(spec, "front") + " ### " + build_negative(spec) + ", " + NEG_EXTRA,
        "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0,
                   "denoising_strength": denoise, "seed": str(seed),
                   "height": H, "width": W, "steps": 30, "n": 1,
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
    p.add_argument("--denoise", type=float, default=0.50)
    p.add_argument("--seed-base", type=int, default=799000)
    p.add_argument("--from", type=int, default=0, dest="from_round")
    a = p.parse_args()
    seed = a.seed_base + a.round * 1000 + 13
    src = SRC if a.from_round == 0 else os.path.join(OUT, "leaning-r%d.png" % a.from_round)
    if not os.path.exists(src):
        print("MISSING source file:", src)
        return 1
    print("--- leaning round %d denoise %.2f seed %d size %sx%s src %s" % (
        a.round, a.denoise, seed, W, H, os.path.basename(src)))
    print("POSE:", POSE)
    try:
        sub = submit(src, a.denoise, seed)
    except Exception as e:
        print("SUBMIT FAIL", type(e).__name__, str(e)[:300], flush=True)
        return 1
    jid = sub["id"]
    print("SUBMIT leaning", a.denoise, jid, "kudos cost:", sub.get("kudos"),
          sub.get("warnings"), flush=True)
    t0 = time.time()
    while time.time() - t0 < 2400:
        time.sleep(25)
        try:
            chk = call("/generate/check/%s" % jid, key=api_key())
        except Exception as e:
            print("CHKERR", jid, str(e)[:100], flush=True)
            continue
        if not chk.get("is_possible", True):
            print("IMPOSSIBLE leaning", flush=True)
            return 1
        if chk.get("done"):
            st = call("/generate/status/%s" % jid, key=api_key())
            gens = st.get("generations") or []
            if gens:
                g = gens[0]
                img = g["img"]
                if img.startswith("http"):
                    r = urllib.request.Request(img, headers={"User-Agent": UA["User-Agent"]})
                    with urllib.request.urlopen(r, timeout=120) as resp:
                        data = resp.read()
                else:
                    data = base64.b64decode(img)
                md5 = hashlib.md5(data).hexdigest()
                if md5 == BLACK_MD5:
                    print("BLACK-PLACEHOLDER leaning job", jid, flush=True)
                    return 1
                path = os.path.join(OUT, "leaning-r%d.png" % a.round)
                open(path, "wb").write(data)
                print("SAVED", path, len(data), md5[:8],
                      "censored:", g.get("censored"),
                      "worker:", g.get("worker_name"), flush=True)
                return 0
            print("NOGEN leaning faulted:", st.get("faulted"), flush=True)
            return 1
        print("wait leaning pos", chk.get("queue_position"),
              "eta", chk.get("wait_time"), flush=True)
    print("TIMEOUT leaning", flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
