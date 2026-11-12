#!/usr/bin/env python3
"""Ozzie CLOTHED outfits — AI Horde img2img (successor lane, 2026-11-12).
Variant of tools/horde_ozzie_img2img.py with CLOTHED prompts only.
Route A is CLOSED for bare art; these are clothed outfit asks (relaxed/home
wear, swimwear) from the dressed base-front outfit sheet, same standing
front pose — no pose change, only the clothes change.
usage: horde_ozzie_clothed.py <src.png> <denoise> <outpath> <extra_prompt> [seed]
The extra prompt replaces the outfit description; base prompt + negative are fixed.
"""
import sys, os, json, base64, time
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-ozzie-basebody:1.0:lane", "Content-Type": "application/json"}

BASE_PROMPT = ("masterpiece, best quality, anime illustration, Junji Ito-inspired horror manga style, "
    "clean cel shading, detailed linework, 1boy, solo, the same man as in the reference image, "
    "muscular Black man, dark brown skin, black durag, facial piercings on brow nose and cheek, "
    "hoop earrings, silver Cuban chain necklace, "
    "full body character sheet, standing straight facing forward, arms relaxed at his sides, "
    "neutral expression, plain white background, front view")
NEG = ("nude, naked, bare chest, shirtless, pale skin, light skin, white skin, "
       "deformed, bad anatomy, extra fingers, missing fingers, extra limbs, text, watermark, "
       "signature, blurry, lowres, photorealistic, photo, 3d, cgi, render, grey skin, zombie, decay")

PREF_MODELS = ["Anything-V5", "Counterfeit-V3.0", "Hassaku", "DreamShaper", "stable_diffusion"]

def req(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers=UA)
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    return r

def pick_model():
    try:
        with urllib.request.urlopen(req(BASE + "/status/models"), timeout=60) as resp:
            models = read_json_response(resp)
        by_name = {m["name"]: m for m in models}
        for name in PREF_MODELS:
            m = by_name.get(name)
            if m and m.get("count", 0) > 0:
                print(f"MODEL {name} workers={m['count']}", flush=True)
                return name
        print("MODEL FALLBACK stable_diffusion (no preferred model with workers)", flush=True)
        return "stable_diffusion"
    except Exception as e:
        print("MODEL LIST FAILED, using stable_diffusion:", e, flush=True)
        return "stable_diffusion"

def main():
    src, denoise, outpath = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    extra = sys.argv[4] if len(sys.argv) > 4 else ""
    seed = sys.argv[5] if len(sys.argv) > 5 else ""
    with open(src, "rb") as f:
        src64 = base64.b64encode(f.read()).decode()
    model = pick_model()
    body = {
        "prompt": BASE_PROMPT + ", " + extra + " ### " + NEG,
        "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0, "denoising_strength": denoise,
                   "seed": seed, "height": 1536, "width": 640, "steps": 30, "n": 1,
                   "karras": True, "post_processing": []},
        "nsfw": False, "censor_nsfw": True, "trusted_workers": False, "slow_workers": False,
        "models": [model], "source_image": src64, "source_processing": "img2img",
        "r2": True, "shared": False, "allow_downgrade": True,
    }
    with urllib.request.urlopen(req(BASE + "/generate/async", "POST", body), timeout=60) as resp:
        sub = read_json_response(resp)
    jid = sub["id"]
    print("job", jid, "submitted model=", model, flush=True)
    t0 = time.time()
    while time.time() - t0 < 1500:
        time.sleep(15)
        with urllib.request.urlopen(req(BASE + f"/generate/check/{jid}"), timeout=60) as resp:
            chk = read_json_response(resp)
        print("  check", {k: chk.get(k) for k in ("done", "is_possible", "wait_time", "queue_position", "processing", "waiting")}, flush=True)
        if chk.get("done"):
            break
        if not chk.get("is_possible", True):
            print("JOB NOT POSSIBLE", chk, flush=True)
            return 2
    with urllib.request.urlopen(req(BASE + f"/generate/status/{jid}"), timeout=60) as resp:
        st = read_json_response(resp)
    gens = st.get("generations") or []
    print("generations:", len(gens), flush=True)
    if not gens:
        print("NO GENERATIONS", st, flush=True)
        return 3
    img = gens[0].get("img")
    print("img url:", (img or "")[:120], flush=True)
    # download (curl fallback like the predecessor: urllib IncompleteRead x3)
    import subprocess
    r = subprocess.run(["curl", "-sL", "--max-time", "300", "-o", outpath, img],
                       capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(outpath) or os.path.getsize(outpath) < 1000:
        print("curl download failed, trying urllib:", r.returncode, r.stderr[:300], flush=True)
        with urllib.request.urlopen(img, timeout=300) as resp:
            open(outpath, "wb").write(resp.read())
    print(f"saved {outpath}: {os.path.getsize(outpath)} B", flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
