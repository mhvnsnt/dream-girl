#!/usr/bin/env python3
"""Phase 2 hero set on AI Horde, WAI-NSFW-illustrious-SDXL (short queue, Illustrious/Noob family).
Clean-prompt recipe (no filter-flag words), clip_skip 2, nsfw:false."""
import sys, os, json, base64, time, hashlib
import urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-gpuroute:1.0:lane", "Content-Type": "application/json"}
SRC = "/home/hatch/workspace/_dreamgirl-bootstrap-20261110/work/kaggle-dataset"
OUT = "/home/hatch/workspace/_dreamgirl-gpuroute-20261111/out"
os.makedirs(OUT, exist_ok=True)
BLACK_MD5 = "acfe1a5a9009e0bc200b219d64653278"
BASE_PROMPT = ("masterpiece, best quality, detailed shonen anime illustration, 1girl, solo, portrait of "
  "the same woman as in the source photo, very large glossy dark eyes, heavy black winged eyeliner, "
  "long full lashes, thin high arched eyebrows, heavy pink blush draped across cheeks and nose bridge, "
  "dewy skin, full glossy brown lips, soft oval face, full cheeks, warm brown skin, small black cross "
  "tattoo under one eye, nose piercing, fine detailed linework, clean cel shading, keep her exact "
  "hairstyle, hair color, outfit and accessories from the photo")
NEG = ("photorealistic, realistic photo, 3d, cgi, render, pale skin, white skin, light skin, lightened "
  "skin, deformed, bad anatomy, extra fingers, missing fingers, text, watermark, signature, blurry, lowres")
JOBS = [
  ("crop-ref-blue-closeup", 0.45, "long royal blue hair, spiked choker with bat-wing heart pendant, black off-shoulder knit top"),
  ("crop-ref-blue-closeup", 0.60, "long royal blue hair, spiked choker with bat-wing heart pendant, black off-shoulder knit top"),
  ("crop-ref-pink", 0.45, "long pastel pink hair, black graphic t-shirt, bell choker"),
  ("crop-ref-pink", 0.52, "long pastel pink hair, black graphic t-shirt, bell choker"),
  ("crop-ref-pink", 0.60, "long pastel pink hair, black graphic t-shirt, bell choker"),
  ("crop-face-source-closeup", 0.45, "long black hair, spiked choker, black off-shoulder top"),
  ("crop-face-source-closeup", 0.52, "long black hair, spiked choker, black off-shoulder top"),
  ("crop-face-source-closeup", 0.60, "long black hair, spiked choker, black off-shoulder top"),
]
def req(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers=UA)
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    return r
def call(path, method="GET", body=None):
    with urllib.request.urlopen(req(BASE + path, method, body), timeout=90) as resp:
        return read_json_response(resp)
def main():
    pending = {}
    seed = 777000
    for crop, den, extra in JOBS:
        seed += 13
        src64 = base64.b64encode(open(f"{SRC}/{crop}.png", "rb").read()).decode()
        body = {"prompt": BASE_PROMPT + ", " + extra + " ### " + NEG,
                "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0, "denoising_strength": den,
                           "seed": str(seed), "height": 1152, "width": 832, "steps": 30, "n": 1,
                           "karras": True, "clip_skip": 2},
                "nsfw": False, "censor_nsfw": False, "trusted_workers": False, "slow_workers": True,
                "models": ["WAI-NSFW-illustrious-SDXL"], "source_image": src64,
                "source_processing": "img2img", "r2": True, "shared": False, "allow_downgrade": True}
        try:
            sub = call("/generate/async", "POST", body)
            pending[sub["id"]] = (crop, den)
            print("SUBMIT", crop, den, sub["id"], sub.get("warnings"), flush=True)
        except Exception as e:
            print("SUBMIT FAIL", crop, den, type(e).__name__, str(e)[:200], flush=True)
    t0 = time.time(); saved = []
    while pending and time.time() - t0 < 2400:
        time.sleep(25)
        for jid in list(pending):
            try: chk = call(f"/generate/check/{jid}")
            except Exception as e: print("CHKERR", jid, str(e)[:100], flush=True); continue
            crop, den = pending[jid]
            if not chk.get("is_possible", True):
                print("IMPOSSIBLE", crop, den, flush=True); del pending[jid]; continue
            if chk.get("done"):
                st = call(f"/generate/status/{jid}")
                gens = st.get("generations") or []
                if gens:
                    g = gens[0]; img = g["img"]
                    if img.startswith("http"):
                        r = urllib.request.Request(img, headers={"User-Agent": UA["User-Agent"]})
                        with urllib.request.urlopen(r, timeout=120) as resp: data = resp.read()
                    else: data = base64.b64decode(img)
                    md5 = hashlib.md5(data).hexdigest()
                    path = f"{OUT}/{crop}__d{int(den*100)}__wai.webp"
                    open(path, "wb").write(data)
                    tag = "BLACK-PLACEHOLDER!" if md5 == BLACK_MD5 else "real?"
                    print("SAVED", path, len(data), md5[:8], tag, "censored:", g.get("censored"), "worker:", g.get("worker_name"), flush=True)
                    saved.append(path)
                else: print("NOGEN", crop, den, "faulted:", st.get("faulted"), flush=True)
                del pending[jid]
            else:
                print("wait", crop, den, "pos", chk.get("queue_position"), "eta", chk.get("wait_time"), flush=True)
    print("HERO END saved:", saved, flush=True)
    if pending: print("PENDING LEFT:", {k: v for k, v in pending.items()}, flush=True)
if __name__ == "__main__":
    main()
