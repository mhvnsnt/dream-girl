#!/usr/bin/env python3
"""CUT 102 Horde grid client — free route (Horde first, per brief).
Submits text2img grid jobs (3x4 = 12 douga cells), polls, downloads.
Auth via stored custom.ai-horde credential (surrogate exchange) — never raw keys.
Usage:
  python3 horde_grid.py submit --grid G01 --prompt-file prompts/G01.txt [--model "Nova Anime XL"] [--width 1024 --height 1280]
  python3 horde_grid.py poll --id <jobid> --out grids/G01.png
  python3 horde_grid.py run --grid G01   (submit + poll in one go)
State: job ids recorded in workdir/horde-jobs.json (resume-safe).
"""
import argparse, base64, json, os, sys, time, urllib.request, urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = os.path.dirname(os.path.abspath(__file__))
API = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
      "Client-Agent": "dream-girl-cut102:1.0:mhvnsnt"}
JOBS = os.path.join(BASE, "horde-jobs.json")

LOCK = ("Montray Brooks, Black man with long thick dark dreadlocks, short beard "
        "and mustache, lean skater build, dark brown skin, wearing a white patched "
        "jumpsuit and a white baseball cap that says CHAMPIONS, gold chains, big warm grin. "
        "His pink skateboard has a wave and star graphic. Cap stays on his head in every panel. "
        "Two small children sit on the concrete bowl edge: a boy in a blue hoodie and blue shorts, "
        "a girl in a yellow jacket and pink shorts with pigtails; they draw in an open sketchbook. "
        "In the sketchbook is a child's crayon drawing of a woman with big round eyes, royal blue hair, "
        "a little choker and a tiny cross under one eye, simple wobbly crayon lines, warm brown skin.")
STYLE = ("Anime production stills, clean black ink line art with cel shading, "
         "Junji Ito detail, late afternoon amber light from frame-left, concrete skate park, "
         "warm late-afternoon sky, long soft shadows. "
         "No text, no watermark, no logo, no speech bubbles, no title card.")
NEG = ("photorealistic, 3d render, cgi, blurry, deformed hands, extra fingers, "
       "wrong anatomy, missing cap, cap flying off, whitewashed skin, slim generic body, "
       "text, watermark, logo, cropped head, extra limbs, duplicate character")

def load_jobs():
    if os.path.exists(JOBS):
        return json.load(open(JOBS))
    return {}

def save_jobs(j):
    with open(JOBS, "w") as f:
        json.dump(j, f, indent=1)

def req_json(method, url, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers={**UA, "Content-Type": "application/json"})
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    with urllib.request.urlopen(r, timeout=60) as resp:
        return read_json_response(resp)

def submit(grid, prompt_text, model, width, height, steps=28, cfg=7.0, seed=None):
    body = {
        "prompt": prompt_text,
        "params": {
            "n": 1, "steps": steps, "cfg_scale": cfg,
            "sampler_name": "k_euler_a", "width": width, "height": height,
            "negative_prompt": NEG,
        },
        "nsfw": True, "r2": False,
        "models": [model],
    }
    if seed is not None:
        body["params"]["seed"] = str(seed)
    d = req_json("POST", f"{API}/generate/async", body)
    jid = d.get("id")
    jobs = load_jobs()
    jobs[grid] = {"id": jid, "model": model, "kudos": d.get("kudos"), "prompt": prompt_text[:400]}
    save_jobs(jobs)
    print(f"SUBMITTED {grid} id={jid} kudos={d.get('kudos')} model={model}")
    return jid

def poll(jid, out, timeout_s=1800):
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        try:
            c = req_json("GET", f"{API}/generate/check/{jid}")
        except urllib.error.HTTPError as e:
            print(f"check HTTP {e.code}, retrying in 20s"); time.sleep(20); continue
        if not c.get("done"):
            print(f"wait={c.get('wait_time', '?')}s queue={c.get('queue_position', '?')} processing={c.get('processing')} elapsed={int(time.time()-t0)}s", flush=True)
            time.sleep(30); continue
        d = req_json("GET", f"{API}/generate/status/{jid}")
        if True:
            gens = d.get("generations", [])
            if not gens:
                print("DONE but no generations"); return 2
            img = gens[0]["img"]
            os.makedirs(os.path.dirname(out), exist_ok=True)
            if img.startswith("http"):
                ureq = urllib.request.Request(img, headers=UA)
                with urllib.request.urlopen(ureq, timeout=120) as resp:
                    data = resp.read()
            else:
                b64 = img.split(",", 1)[-1] if img.startswith("data:") else img
                data = base64.b64decode(b64)
            with open(out, "wb") as f:
                f.write(data)
            print(f"SAVED {out} {len(data)} bytes")
            return 0
        print(f"wait={d.get('wait_time', '?')}s queue={d.get('queue_position', '?')} elapsed={int(time.time()-t0)}s", flush=True)
        time.sleep(30)
    print("TIMEOUT polling"); return 3

def grid_prompt(action, framing):
    return (f"3 columns by 4 rows grid of 12 separate anime animation frames in sequence, "
            f"same character in every panel, panels separated by thin white gutters. {STYLE} "
            f"Character: {LOCK} Setting: concrete skate park bowl in the late afternoon. "
            f"Action across the 12 panels in order: {action} Framing across the sequence: {framing} "
            f"Each panel is a genuinely different drawing: pose, knees, arms, grin, dreadlocks and "
            f"board position change a little from panel to panel, smooth animation progression, "
            f"never the same drawing repeated.")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["submit", "poll", "run"])
    ap.add_argument("--grid", required=True)
    ap.add_argument("--action", default="")
    ap.add_argument("--framing", default="")
    ap.add_argument("--model", default="Nova Anime XL")
    ap.add_argument("--width", type=int, default=1024)
    ap.add_argument("--height", type=int, default=1280)
    ap.add_argument("--id", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    out = a.out or os.path.join(BASE, "grids", f"{a.grid}.png")
    if a.cmd in ("submit", "run"):
        prompt = grid_prompt(a.action, a.framing)
        jid = submit(a.grid, prompt, a.model, a.width, a.height)
        if a.cmd == "submit":
            print(jid); sys.exit(0)
    else:
        jid = a.id or load_jobs().get(a.grid, {}).get("id")
        if not jid:
            print("no job id"); sys.exit(2)
    sys.exit(poll(jid, out))
