#!/usr/bin/env python3
"""Leonardo.Ai API client for Dream Girl character-sheet work.
POST /api/rest/v1/generations (async), poll status, download result.
Auth: Authorization: Bearer <LEONARDO_API_KEY> (env var; key lives in the
Secure Vault, NEVER in the repo, NEVER in chat).

ACCESS MODEL (verified 2026-11-13, from Leonardo.Ai docs + pricing):
- The API is PAY-AS-YOU-GO, separate from web-app subscriptions. To get a
  key: log in to the Leonardo web app -> API Access -> BUY / TOP UP API
  credit -> Create New Key. A top-up is a PURCHASE (owner decision only,
  no card without his explicit say).
- The FREE tier (150 Fast Tokens/day) is WEB-APP ONLY. It does NOT cover
  the API. Character Reference (the likeness-holding feature) is a WEB-APP
  feature (add master image as image guidance -> Character Reference,
  strength Low/Mid/High). It is NOT confirmed available via the API.
- The API DOES support image-to-image (init_image_id + init_strength) and
  ControlNet, which are the closest API equivalents to Character Reference.
  Character Reference via API is UNCONFIRMED — needs verification with a
  real API key.
- If Leonardo.Ai refuses bare-body / NSFW generation, record it plainly
  and move on. Do NOT reword, retry, or bypass a refusal.

Usage:
  leonardo_api.py txt2img PROMPT OUTFILE [WIDTH HEIGHT]
  leonardo_api.py img2img INPUT_PNG PROMPT OUTFILE [STRENGTH]
  leonardo_api.py models            (list available models)
Exit 0 = valid image written. Exit 1 = failed.
"""
import sys, os, json, time, urllib.request, urllib.error

BASE = "https://cloud.leonardo.ai/api/rest/v1"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}

def api_key():
    k = os.environ.get("LEONARDO_API_KEY", "").strip()
    if not k:
        print("LEONARDO_API_KEY not set. Get a key: Leonardo web app -> API Access -> "
              "top up API credit -> Create New Key. (Top-up is a purchase; owner decision.)",
              file=sys.stderr)
        sys.exit(1)
    return k

def req(method, path, payload=None):
    url = BASE + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {**UA, "Authorization": "Bearer " + api_key()}
    if data is not None:
        headers["Content-Type"] = "application/json"
    r = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print("HTTP %d %s: %s" % (e.code, path, body[:800]), file=sys.stderr)
        raise

def upload_image(path):
    """Upload an init image, return its id. POST /init-image."""
    import base64
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    ext = os.path.splitext(path)[1].lower().lstrip(".") or "png"
    res = req("POST", "/init-image", {"extension": ext})
    up = res.get("uploadInitImage") or {}
    presigned = up.get("url")
    img_id = up.get("id")
    fields = json.loads(up.get("fields", "{}")) if isinstance(up.get("fields"), str) else (up.get("fields") or {})
    if not presigned or not img_id:
        print("init-image upload URL missing: " + json.dumps(res)[:500], file=sys.stderr)
        sys.exit(1)
    # Presigned PUT of the raw bytes.
    data = base64.b64decode(b64)
    put = urllib.request.Request(presigned, data=data, method="PUT",
                                 headers={"Content-Type": "image/" + ext})
    try:
        with urllib.request.urlopen(put, timeout=120) as resp:
            resp.read()
    except urllib.error.HTTPError as e:
        print("init-image PUT failed HTTP %d" % e.code, file=sys.stderr)
        sys.exit(1)
    return img_id

def create_generation(payload):
    res = req("POST", "/generations", payload)
    gen = res.get("sdGenerationJob") or {}
    gid = gen.get("generationId")
    if not gid:
        print("SUBMIT FAILED: " + json.dumps(res)[:800], file=sys.stderr)
        sys.exit(1)
    print("generation id: " + gid, flush=True)
    return gid

def poll(gid, deadline_s=600):
    deadline = time.time() + deadline_s
    while time.time() < deadline:
        res = req("GET", "/generations/" + gid)
        gen = res.get("generations_by_pk") or {}
        status = gen.get("status")
        if status == "COMPLETE":
            imgs = gen.get("generated_images") or []
            if not imgs:
                print("COMPLETE but no images: " + json.dumps(res)[:500], file=sys.stderr)
                sys.exit(1)
            return imgs[0].get("url"), gen.get("modelId")
        if status == "FAILED":
            print("GENERATION FAILED: " + json.dumps(res)[:500], file=sys.stderr)
            sys.exit(1)
        print("waiting: status=%s" % status, flush=True)
        time.sleep(15)
    print("TIMEOUT after %ds" % deadline_s, file=sys.stderr)
    sys.exit(1)

def download(url, out):
    import subprocess
    for attempt in (1, 2, 3):
        r = subprocess.run(["curl", "-sL", "--retry", "3", "--retry-delay", "5",
                            "-o", out, url], capture_output=True, text=True, timeout=180)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) >= 10000:
            print("wrote %s (%d bytes)" % (out, os.path.getsize(out)), flush=True)
            return
        print("download attempt %d failed (rc=%d)" % (attempt, r.returncode), flush=True)
    print("DOWNLOAD FAILED after 3 tries", file=sys.stderr)
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        return 1
    cmd = sys.argv[1]
    if cmd == "models":
        res = req("GET", "/platformModels")
        for m in res.get("custom_models", []) + res.get("platformModels", []):
            print(m.get("id"), m.get("name"))
        return 0
    if cmd == "txt2img":
        prompt, out = sys.argv[2], sys.argv[3]
        w = int(sys.argv[4]) if len(sys.argv) > 4 else 1024
        h = int(sys.argv[5]) if len(sys.argv) > 5 else 1024
        gid = create_generation({
            "prompt": prompt, "width": w, "height": h,
            "num_images": 1, "alchemy": True, "photoReal": False,
        })
        url, model = poll(gid)
        print("done, model: " + str(model), flush=True)
        download(url, out)
        return 0
    if cmd == "img2img":
        inp, prompt, out = sys.argv[2], sys.argv[3], sys.argv[4]
        strength = float(sys.argv[5]) if len(sys.argv) > 5 else 0.35
        print("uploading init image...", flush=True)
        img_id = upload_image(inp)
        print("init image id: " + img_id, flush=True)
        gid = create_generation({
            "prompt": prompt, "width": 1024, "height": 1024,
            "num_images": 1, "alchemy": True, "photoReal": False,
            "init_image_id": img_id, "init_strength": strength,
        })
        url, model = poll(gid)
        print("done, model: " + str(model), flush=True)
        download(url, out)
        return 0
    print("unknown command: " + cmd, file=sys.stderr)
    return 1

if __name__ == "__main__":
    sys.exit(main())
