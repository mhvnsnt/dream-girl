#!/usr/bin/env python3
"""Transition Style One (001R -> CUT 101) — AI Horde batch driver.
Adapted from the AI poster lane's horde_posters.py (proven 2026-11-14):
- r2: False (base64 inline; R2 direct downloads FAIL through the egress proxy)
- slow_workers + allow_downgrade (kudos 25.0, low)
- nsfw: True per job for Tammy (routes AWAY from SFW workers that return the
  CENSORED placeholder; content stays fully clothed)
- Only the black-placeholder MD5 is auto-rejected; small files are saved and
  flagged for own-eyes (poster-lane lesson: flat/B&W images compress small)
- Frame: 896x512 landscape (16:9-ish, multiples of 64), per-job w/h override
- Usage: python3 horde_transition.py [--jobs work/jobs-batchA.json] [--only tr01_g1]
"""
import sys, os, json, base64, time, hashlib, argparse
import urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
from PIL import Image
import io

BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-transition-001r-101:1.0:lane", "Content-Type": "application/json"}
MODELS = ["WAI-NSFW-illustrious-SDXL", "NTR MIX IL-Noob XL", "Nova Anime XL"]
BLACK_MD5 = "acfe1a5a9009e0bc200b219d64653278"
CENSORED_MD5 = "dc9322da"  # poster lane 2026-11-14: SFW-worker CENSORED placeholder (21,798 B, identical every time)
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
RAW = os.path.join(HERE, "raw")
OUT = os.path.join(HERE, "final")
os.makedirs(RAW, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

def req(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers=UA)
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    return r

def call(path, method="GET", body=None):
    with urllib.request.urlopen(req(BASE + path, method, body), timeout=90) as resp:
        return read_json_response(resp)

def finalize(data, job_id, out_w=896, out_h=512):
    """bytes -> out_w x out_h PNG at work/final/<id>.png. Returns (path, size, md5, flag)."""
    md5 = hashlib.md5(data).hexdigest()
    if md5 in (BLACK_MD5, CENSORED_MD5):
        rej = os.path.join(RAW, f"{job_id}.rejected")
        open(rej, "wb").write(data)
        return None, None, md5, "BLACK-PLACEHOLDER" if md5 == BLACK_MD5 else "CENSORED-PLACEHOLDER"
    try:
        img = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception as e:
        return None, None, md5, f"UNREADABLE:{e}"
    raw_path = os.path.join(RAW, f"{job_id}.png")
    img.save(raw_path)
    flag = "OK" if len(data) >= 30000 else "SMALL-FLAG-OWN-EYES"
    w, h = img.size
    target = out_w / out_h
    if w / h > target:
        nw = int(h * target); x0 = (w - nw) // 2; img = img.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / target); y0 = (h - nh) // 2; img = img.crop((0, y0, w, y0 + nh))
    img = img.resize((out_w, out_h), Image.LANCZOS)
    final = os.path.join(OUT, f"{job_id}.png")
    img.save(final)
    return final, img.size, md5, flag

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", default=os.path.join(HERE, "jobs-batchA.json"))
    ap.add_argument("--only", default=None, help="comma-separated job ids to run")
    ap.add_argument("--max-wait", type=int, default=2400)
    args = ap.parse_args()
    jobs = json.load(open(args.jobs))
    if args.only:
        keep = set(args.only.split(","))
        jobs = [j for j in jobs if j["id"] in keep]
    log_path = os.path.join(WORK, "generation-log.jsonl")
    pending, meta = {}, {}
    seed = 20261114
    for job in jobs:
        seed += 17
        body = {
            "prompt": job["prompt"] + " ### " + job.get("negative", ""),
            "params": {"sampler_name": "k_euler_a", "cfg_scale": 6.0,
                       "seed": str(seed),
                       "height": job.get("height", 512), "width": job.get("width", 896),
                       "steps": 30, "n": 1, "karras": True, "clip_skip": 2},
            "nsfw": job.get("nsfw", False), "censor_nsfw": False, "trusted_workers": False,
            "slow_workers": True, "models": MODELS,
            "r2": False, "shared": False, "allow_downgrade": True,
        }
        if job.get("ref"):
            src = Image.open(job["ref"]).convert("RGB")
            buf = io.BytesIO(); src.save(buf, "PNG")
            body["source_image"] = base64.b64encode(buf.getvalue()).decode()
            body["source_processing"] = "img2img"
            body["params"]["denoising_strength"] = job.get("denoise", 0.55)
        try:
            sub = call("/generate/async", "POST", body)
            pending[sub["id"]] = job["id"]
            meta[job["id"]] = {"job": job["id"], "horde_id": sub["id"], "status": "submitted"}
            print("SUBMIT", job["id"], sub["id"], sub.get("warnings"), flush=True)
        except Exception as e:
            print("SUBMIT FAIL", job["id"], type(e).__name__, str(e)[:200], flush=True)
            meta[job["id"]] = {"job": job["id"], "status": "submit-fail", "error": str(e)[:200]}
    t0 = time.time()
    while pending and time.time() - t0 < args.max_wait:
        time.sleep(25)
        for jid in list(pending):
            job_id = pending[jid]
            try:
                chk = call(f"/generate/check/{jid}")
            except Exception as e:
                print("CHECK ERR", job_id, str(e)[:120], flush=True); continue
            if not chk.get("is_possible", True):
                print("IMPOSSIBLE", job_id, flush=True)
                meta[job_id]["status"] = "impossible"; del pending[jid]; continue
            if chk.get("done"):
                st = call(f"/generate/status/{jid}")
                gens = st.get("generations") or []
                if gens:
                    g = gens[0]; img = g["img"]
                    data = None
                    for attempt in range(3):
                        try:
                            if img.startswith("http"):
                                r = urllib.request.Request(img, headers={"User-Agent": UA["User-Agent"]})
                                with urllib.request.urlopen(r, timeout=180) as resp: data = resp.read()
                            else:
                                data = base64.b64decode(img)
                            break
                        except Exception as e:
                            print("FETCH RETRY", job_id, "attempt", attempt + 1, str(e)[:120], flush=True)
                            time.sleep(5)
                    if data is None:
                        print("FETCH FAIL", job_id, flush=True)
                        meta[job_id]["status"] = "fetch-fail"; del pending[jid]; continue
                    job = next(j for j in jobs if j["id"] == job_id)
                    path, size, md5, flag = finalize(data, job_id,
                        job.get("width", 896), job.get("height", 512))
                    meta[job_id].update({"status": "saved" if path else "rejected",
                                         "path": path, "bytes": len(data), "md5": md5,
                                         "flag": flag, "model": g.get("model"),
                                         "worker": g.get("worker_name"), "censored": g.get("censored")})
                    print("SAVED" if path else "REJECTED", job_id, path, len(data), md5[:8], flag,
                          "model:", g.get("model"), "worker:", g.get("worker_name"), flush=True)
                else:
                    print("NO GEN", job_id, "faulted:", st.get("faulted"), flush=True)
                    meta[job_id]["status"] = "no-gen"
                del pending[jid]
            else:
                print("wait", job_id, "pos", chk.get("queue_position"), "eta", chk.get("wait_time"), flush=True)
    for jid, job_id in list(pending.items()):
        meta[job_id]["status"] = "timeout-pending"
    with open(log_path, "a") as f:
        for job_id, m in meta.items():
            f.write(json.dumps(m) + "\n")
    saved = [m for m in meta.values() if m.get("status") == "saved"]
    print(f"BATCH END saved {len(saved)}/{len(jobs)}", flush=True)
    if pending:
        print("STILL PENDING:", [pending[j] for j in pending], flush=True)

if __name__ == "__main__":
    main()
