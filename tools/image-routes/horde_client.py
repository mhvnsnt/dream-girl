#!/usr/bin/env python3
"""AI Horde client (connector custom.ai-horde) — written for the gpuroute lane.
Follows ~/workspace/custom-connectors/custom.legacy-ai-horde/CONNECTOR.md:
surrogate credential via dynamic_credentials, host stablehorde.net only."""
import sys, os, json, base64, time
import urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
BASE = "https://stablehorde.net/api/v2"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
      "Client-Agent": "dreamgirl-gpuroute:1.0:lane", "Content-Type": "application/json"}
def req(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers=UA)
    add_surrogate_to_request(r, "custom.ai-horde", allowed_hosts=["stablehorde.net"])
    return r
def get(path):
    with urllib.request.urlopen(req(BASE + path), timeout=60) as resp:
        return read_json_response(resp)
if __name__ == "__main__":
    models = get("/status/models")
    rows = []
    for m in models:
        name = m.get("name", "")
        if any(k in name.lower() for k in ("illustrious", "wai", "noob", "animagine", "pony", "anime", "kayneg", "ntr")):
            rows.append((m.get("count", 0), m.get("queued", 0), name, round(m.get("performance", 0), 1)))
    rows.sort(reverse=True)
    for c, q, n, p in rows:
        print(f"workers={c:3d} queued={q:6.0f} perf={p}  {n}")
