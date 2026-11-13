#!/usr/bin/env python3
"""Poll a Horde job id until done, then download the result. Long deadline.
Usage: wait_horde.py JOB_ID OUTFILE [DEADLINE_SECONDS]"""
import sys, os, time, json, subprocess, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}

def get_json(url):
    req = urllib.request.Request(url, method="GET", headers=UA)
    add_surrogate_to_request(req, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    with urllib.request.urlopen(req, timeout=60) as resp:
        return read_json_response(resp)

gid, out = sys.argv[1], sys.argv[2]
deadline = time.time() + (int(sys.argv[3]) if len(sys.argv) > 3 else 1200)
while time.time() < deadline:
    st = get_json(API + "/generate/status/" + gid)
    if st.get("done"):
        gens = st.get("generations") or []
        if not gens:
            print("DONE but no generations:", json.dumps(st)[:500]); sys.exit(1)
        img_url = gens[0].get("img")
        print("done, model:", gens[0].get("model"), "seed:", gens[0].get("seed"), "worker:", gens[0].get("worker_name"))
        print("img:", img_url)
        ok = False
        for attempt in (1, 2, 3):
            r = subprocess.run(["curl", "-sL", "--retry", "3", "--retry-delay", "5", "-o", out, img_url],
                               capture_output=True, text=True, timeout=180)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) >= 10000:
                ok = True; break
            print("download attempt %d failed rc=%d" % (attempt, r.returncode))
        if not ok:
            print("DOWNLOAD FAILED"); sys.exit(1)
        print("wrote %s (%d bytes)" % (out, os.path.getsize(out))); sys.exit(0)
    print("waiting: queue=%s wait=%ss is_possible=%s" % (st.get("queue_position"), st.get("wait_time"), st.get("is_possible")), flush=True)
    time.sleep(30)
print("TIMEOUT"); sys.exit(1)
