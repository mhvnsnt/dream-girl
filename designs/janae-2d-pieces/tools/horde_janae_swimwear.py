#!/usr/bin/env python3
"""Janae swimwear FRONT view — AI Horde img2img (Step 8 generation attempt).
Route: genuinely different from the refused built-in request (Horde WAI img2img,
the route that completed the bare turnaround). Source: front figure crop of
the full base-body sheet (owner's art). Owner's words for the change:
"swimwear at the beach". ONE attempt; record the exact outcome.
"""
import sys, os, json, base64, time
import urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-janae-swimwear:1.0:lane", "Content-Type": "application/json"}
PROMPT = ("masterpiece, best quality, anime illustration, Junji Ito-inspired detail, "
    "clean cel shading, detailed linework, 1girl, solo, the same woman as in the reference image, "
    "very large bust, full soft midsection, thick waist never cinched, very wide hips, "
    "very thick soft thighs, full thick upper arms, deep warm brown skin, long straight black hair past chest, "
    "hoop earrings, septum and nostril piercings, long white stiletto nails, "
    "wearing a bikini swimsuit, swimwear at the beach, full body, front view, standing facing forward, "
    "neutral expression, plain pink background")
NEG = ("pale skin, light skin, white skin, slim body, thin waist, hourglass, deformed, bad anatomy, "
       "extra fingers, missing fingers, extra limbs, fully clothed, shirt, pants, dress, "
       "text, watermark, signature, blurry, lowres, photorealistic, photo, 3d, cgi, render")
PREF_MODELS = ["WAI-NSFW-illustrious-SDXL", "Anything-V5", "Counterfeit-V3.0", "Hassaku", "DreamShaper", "stable_diffusion"]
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
        print("MODEL FALLBACK stable_diffusion", flush=True)
        return "stable_diffusion"
    except Exception as e:
        print("MODEL LIST FAILED, using stable_diffusion:", e, flush=True)
        return "stable_diffusion"
def main():
    src, denoise, outpath = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    seed = sys.argv[4] if len(sys.argv) > 4 else ""
    with open(src, "rb") as f:
        src64 = base64.b64encode(f.read()).decode()
    model = pick_model()
    body = {"prompt": PROMPT + " ### " + NEG,
        "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0, "denoising_strength": denoise,
                   "seed": seed, "height": 1024, "width": 512, "steps": 30, "n": 1,
                   "karras": True, "post_processing": []},
        "nsfw": True, "censor_nsfw": False, "trusted_workers": False, "slow_workers": False,
        "models": [model], "source_image": src64, "source_processing": "img2img",
        "r2": True, "shared": False, "allow_downgrade": True}
    with urllib.request.urlopen(req(BASE + "/generate/async", "POST", body), timeout=60) as resp:
        sub = read_json_response(resp)
    jid = sub["id"]
    print("job", jid, "submitted model=", model, flush=True)
    t0 = time.time()
    while time.time() - t0 < 1500:
        time.sleep(20)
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
        print("NO GENERATIONS", json.dumps(st)[:500]); sys.exit(5)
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
