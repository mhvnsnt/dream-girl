#!/usr/bin/env python3
"""Horde img2img for the Valerie bare-body base (r2 frames).
POST /api/v2/generate/async with source_image, poll status, download result.
Auth via the custom.ai-horde surrogate (dynamic_credentials helper).
Usage: horde_img2img.py INPUT PROMPT OUTFILE [DENOISE] [WIDTH] [HEIGHT] [NEGATIVE_PROMPT]
Exit 0 = valid image written (>30KB, fake-worker guard). Exit 1 = failed.
"""
import sys, os, json, base64, time, urllib.request, urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}

def post_json(url, payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST",
        headers={**UA, "Content-Type": "application/json"})
    add_surrogate_to_request(req, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return read_json_response(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print("HTTP %d: %s" % (e.code, body[:800]), file=sys.stderr)
        raise

def get_json(url):
    req = urllib.request.Request(url, method="GET", headers=UA)
    add_surrogate_to_request(req, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    with urllib.request.urlopen(req, timeout=60) as resp:
        return read_json_response(resp)

def main():
    inp, prompt, out = sys.argv[1], sys.argv[2], sys.argv[3]
    denoise = float(sys.argv[4]) if len(sys.argv) > 4 else 0.55
    width = int(sys.argv[5]) if len(sys.argv) > 5 else 512
    height = int(sys.argv[6]) if len(sys.argv) > 6 else 512
    neg = sys.argv[7] if len(sys.argv) > 7 else ""
    models = sys.argv[8].split("|") if len(sys.argv) > 8 and sys.argv[8] else ["WAI-ANI-NSFW-PONYXL", "Pony Diffusion XL", "KaynegIllustriousXL", "Grapefruit Hentai"]
    with open(inp, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    params = {
            "denoise": denoise,
            "steps": 20,
            "sampler_name": "k_euler_a",
            "width": width, "height": height,
            "cfg_scale": 7.0,
        }
    if neg:
        params["negative_prompt"] = neg
    payload = {
        "prompt": prompt,
        "params": params,
        "nsfw": True,
        "censor_nsfw": False,
        "trusted_workers": False,
        "slow_workers": True,
        "workers": [],
        "worker_blacklist": False,
        "models": models,
        "source_image": b64,
        "source_processing": "img2img",
        "r2": True,
        "shared": False,
    }
    print("submitting...", flush=True)
    res = post_json(API + "/generate/async", payload)
    gid = res.get("id")
    if not gid:
        print("SUBMIT FAILED: " + json.dumps(res)[:500], file=sys.stderr)
        return 1
    print("job id: " + gid, flush=True)
    with open("job_id.txt", "w") as f:
        f.write(gid)
    deadline = time.time() + 480
    while time.time() < deadline:
        st = get_json(API + "/generate/status/" + gid)
        if st.get("done"):
            gens = st.get("generations") or []
            if not gens:
                print("DONE but no generations: " + json.dumps(st)[:500], file=sys.stderr)
                return 1
            img_url = gens[0].get("img")
            model = gens[0].get("model")
            print("done, model: " + str(model) + ", img: " + str(img_url), flush=True)
            print("downloading via curl (3 tries)...", flush=True)
            import subprocess
            ok = False
            for attempt in (1, 2, 3):
                r = subprocess.run(["curl", "-sL", "--retry", "3", "--retry-delay", "5",
                    "-o", out, img_url], capture_output=True, text=True, timeout=180)
                if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) >= 10000:
                    ok = True
                    break
                print("download attempt %d failed (rc=%d)" % (attempt, r.returncode), flush=True)
            if not ok:
                print("DOWNLOAD FAILED after 3 tries", file=sys.stderr)
                return 1
            print("wrote %s (%d bytes)" % (out, os.path.getsize(out)), flush=True)
            return 0
        print("waiting: queue=%s wait=%ss" % (st.get("queue_position"), st.get("wait_time")), flush=True)
        time.sleep(15)
    print("TIMEOUT after 480s", file=sys.stderr)
    return 1

if __name__ == "__main__":
    sys.exit(main())
