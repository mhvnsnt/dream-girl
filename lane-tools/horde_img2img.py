#!/usr/bin/env python3
"""AI Horde img2img (photo-driven anime conversion) for Dream Girl Phase 2.
usage: horde_img2img.py <crop.png> <denoise> <model> <outpath> [seed] [extra_prompt]"""
import sys, os, json, base64, time
import urllib.request, urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-bootstrap:1.0:lane", "Content-Type": "application/json"}

BASE_PROMPT = ("masterpiece, best quality, anime illustration, detailed shonen anime portrait, "
    "1girl, solo, the same woman as in the photo, very large glossy eyes, heavy black winged eyeliner, "
    "long full lashes, igari blush across cheeks and nose bridge, full glossy lips, soft round face, "
    "warm brown skin, small cross tattoo under one eye, nose piercing, fine detailed linework, "
    "clean cel shading, keep her exact hairstyle, hair color, outfit and accessories")
NEG = ("photorealistic, realistic, photo, 3d, cgi, render, pale skin, white skin, light skin, "
       "deformed, bad anatomy, extra fingers, missing fingers, text, watermark, signature, blurry, lowres")

def req(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers=UA)
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    return r

def main():
    crop, denoise, model, outpath = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
    seed = sys.argv[5] if len(sys.argv) > 5 else ""
    extra = sys.argv[6] if len(sys.argv) > 6 else ""
    with open(crop, "rb") as f:
        src64 = base64.b64encode(f.read()).decode()
    body = {
        "prompt": BASE_PROMPT + (", " + extra if extra else "") + " ### " + NEG,
        "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0, "denoising_strength": denoise,
                   "seed": seed, "height": 1152, "width": 832, "steps": 30, "n": 1,
                   "karras": True, "post_processing": []},
        "nsfw": True, "censor_nsfw": False, "trusted_workers": False, "slow_workers": False,
        "models": [model], "source_image": src64, "source_processing": "img2img",
        "r2": True, "shared": False, "allow_downgrade": True,
    }
    with urllib.request.urlopen(req(BASE + "/generate/async", "POST", body), timeout=60) as resp:
        sub = read_json_response(resp)
    jid = sub["id"]
    print("job", jid, "submitted", flush=True)
    t0 = time.time()
    while time.time() - t0 < 900:
        time.sleep(15)
        with urllib.request.urlopen(req(BASE + f"/generate/check/{jid}"), timeout=60) as resp:
            chk = read_json_response(resp)
        print("  check", {k: chk.get(k) for k in ("done", "is_possible", "wait_time", "queue_position", "processing", "waiting")}, flush=True)
        if chk.get("done"):
            break
        if not chk.get("is_possible", True):
            print("JOB IMPOSSIBLE on this model/params"); sys.exit(3)
    else:
        print("TIMEOUT"); sys.exit(4)
    with urllib.request.urlopen(req(BASE + f"/generate/status/{jid}"), timeout=60) as resp:
        st = read_json_response(resp)
    gens = st.get("generations") or []
    if not gens:
        print("NO GENERATIONS", json.dumps(st)[:400]); sys.exit(5)
    g = gens[0]
    img = g["img"]
    if img.startswith("http"):
        r = urllib.request.Request(img, headers={"User-Agent": UA["User-Agent"]})
        with urllib.request.urlopen(r, timeout=120) as resp:
            data = resp.read()
    else:
        data = base64.b64decode(img)
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    with open(outpath, "wb") as f:
        f.write(data)
    print("SAVED", outpath, len(data), "bytes; worker:", g.get("worker_name"), "model:", g.get("model"), "seed:", g.get("seed"))

if __name__ == "__main__":
    main()
