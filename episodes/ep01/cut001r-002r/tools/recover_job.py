#!/usr/bin/env python3
"""Recover one in-flight Horde job (plate_page_lift v3, Batch C) after the
runtime restart killed the Batch C driver mid-poll. Polls the existing job id
only — never resubmits. Usage: python3 recover_job.py <horde_job_id> <job_id>"""
import sys, os, json, base64, time, hashlib, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from horde_transition import call, finalize, UA

jid, job_id = sys.argv[1], sys.argv[2]
t0 = time.time()
while time.time() - t0 < 900:
    chk = call(f"/generate/check/{jid}")
    print("poll", job_id, "done:", chk.get("done"), "pos:", chk.get("queue_position"),
          "eta:", chk.get("wait_time"), "faulted:", chk.get("faulted"), flush=True)
    if chk.get("done"):
        st = call(f"/generate/status/{jid}")
        gens = st.get("generations") or []
        if not gens:
            print("NO GEN faulted:", st.get("faulted"), flush=True)
            sys.exit(2)
        g = gens[0]
        img = g["img"]
        data = base64.b64decode(img) if not img.startswith("http") else None
        if data is None:
            r = urllib.request.Request(img, headers={"User-Agent": UA["User-Agent"]})
            with urllib.request.urlopen(r, timeout=180) as resp:
                data = resp.read()
        path, size, md5, flag = finalize(data, job_id, 896, 512)
        print("RECOVERED" if path else "REJECTED", job_id, path, len(data), md5[:8], flag,
              "model:", g.get("model"), "worker:", g.get("worker_name"), flush=True)
        with open("generation-log.jsonl", "a") as f:
            f.write(json.dumps({"job": job_id, "horde_id": jid, "status": "saved" if path else "rejected",
                                "path": path, "bytes": len(data), "md5": md5, "flag": flag,
                                "model": g.get("model"), "worker": g.get("worker_name"),
                                "censored": g.get("censored"), "recovered": True}) + "\n")
        sys.exit(0)
    time.sleep(25)
print("RECOVER TIMEOUT — job still pending on Horde:", jid, flush=True)
sys.exit(3)
