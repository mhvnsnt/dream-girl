#!/usr/bin/env python3
"""CUT 103 Horde generation client (txt2img grids + single keys).
Route: Horde first per lane brief (r2:false, nsfw:true). One real attempt per
grid; failures are recorded, then the route switches per route-switching law.
Auth via stored custom.ai-horde credential + surrogate helper (never raw key).
Usage: horde_gen.py --prompt P --neg N --out FILE [--width W --height H --steps S --cfg C --model M --seed SEED --timeout SECS]
"""
import argparse, base64, json, sys, time, urllib.request, urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}


def req_json(url, payload=None, method="GET"):
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers={**UA, "Content-Type": "application/json"})
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    with urllib.request.urlopen(r, timeout=60) as resp:
        return read_json_response(resp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--neg", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1344)
    ap.add_argument("--height", type=int, default=1792)
    ap.add_argument("--steps", type=int, default=30)
    ap.add_argument("--cfg", type=float, default=7.0)
    ap.add_argument("--model", default="Animagine XL 3.1")
    ap.add_argument("--seed", default="")
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()

    payload = {
        "prompt": args.prompt,
        "params": {
            "sampler_name": "k_dpmpp_2m",
            "cfg_scale": args.cfg,
            "denoising_strength": 1.0,
            "steps": args.steps,
            "width": args.width,
            "height": args.height,
            "n": 1,
        },
        "nsfw": True,
        "trusted_workers": False,
        "slow_workers": True,
        "censor_nsfw": False,
        "r2": False,
        "shared": False,
        "models": [args.model],
    }
    if args.neg:
        payload["params"]["negative_prompt"] = args.neg
    if args.seed:
        payload["params"]["seed"] = args.seed

    try:
        sub = req_json(f"{BASE}/generate/async", payload, method="POST")
    except urllib.error.HTTPError as e:
        print(f"SUBMIT HTTP {e.code}: {e.read().decode()[:500]}", file=sys.stderr)
        return 2
    gid = sub.get("id")
    kudos = sub.get("kudos")
    print(f"submitted id={gid} kudos_cost={kudos} model={args.model} {args.width}x{args.height} steps={args.steps}")
    if not gid:
        print(f"no id in response: {sub}", file=sys.stderr)
        return 2

    t0 = time.time()
    while time.time() - t0 < args.timeout:
        try:
            chk = req_json(f"{BASE}/generate/check/{gid}")
        except urllib.error.HTTPError as e:
            print(f"CHECK HTTP {e.code}", file=sys.stderr)
            time.sleep(15)
            continue
        if chk.get("done"):
            break
        print(f"  waiting... done={chk.get('done')} queue={chk.get('queue_position')} wait={chk.get('wait_time')}s elapsed={int(time.time()-t0)}s", flush=True)
        time.sleep(20)
    else:
        print("TIMEOUT waiting for generation", file=sys.stderr)
        return 3

    st = req_json(f"{BASE}/generate/status/{gid}")
    gens = st.get("generations") or []
    if not gens:
        print(f"no generations in status: {st}", file=sys.stderr)
        return 2
    img = gens[0].get("img", "")
    print(f"got generation: worker={gens[0].get('worker_name')} model={gens[0].get('model')} seed={gens[0].get('seed')} img_len={len(img)}")
    if img.startswith("http"):
        with urllib.request.urlopen(urllib.request.Request(img, headers=UA), timeout=120) as resp:
            raw = resp.read()
    elif img.startswith("data:"):
        raw = base64.b64decode(img.split(",", 1)[1])
    else:
        raw = base64.b64decode(img)
    with open(args.out, "wb") as f:
        f.write(raw)
    print(f"saved {args.out} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
