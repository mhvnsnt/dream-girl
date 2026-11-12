#!/usr/bin/env python3
"""Fetch CC0 donor models (Poly Haven) and convert them to texture-stripped GLBs.

Usage:  python3 tools/bg/fetch_donors.py            # fetch + convert all in donors.json
        python3 tools/bg/fetch_donors.py --only fire_hydrant

Output: production/backgrounds/donors/<name>.glb  (geometry + flat base colour only)
        production/backgrounds/donors/donors_manifest.json (url, md5-verified, sha256 of source + output)
Raw downloads are cached in production/backgrounds/donors/_src/ (git-ignored).
The committed GLBs mean a fresh clone does NOT need the network; this script only
re-creates them.
"""
import argparse, hashlib, json, os, subprocess, sys, urllib.request
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.dirname(__file__))
from bgcommon import blender_bin
DON = os.path.join(ROOT, "production/backgrounds/donors")
SRC = os.path.join(DON, "_src")
API = "https://api.polyhaven.com"
UA = {"User-Agent": "dream-girl-bg-pipeline/1.0"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def fetch(name):
    d = os.path.join(SRC, name); os.makedirs(d, exist_ok=True)
    files = json.loads(get(f"{API}/files/{name}"))
    info = json.loads(get(f"{API}/info/{name}"))
    g = files["gltf"]["1k"]["gltf"]
    want = {os.path.basename(g["url"]): g}
    for rel, meta in g["include"].items():
        if rel.endswith(".bin") or "_diff_" in rel or "_alpha" in rel:
            want[rel] = meta
    for rel, meta in want.items():
        out = os.path.join(d, rel); os.makedirs(os.path.dirname(out), exist_ok=True)
        if not os.path.exists(out):
            data = get(meta["url"])
            if "md5" in meta and hashlib.md5(data).hexdigest() != meta["md5"]:
                raise SystemExit(f"md5 mismatch {rel}")
            open(out, "wb").write(data)
    return os.path.join(d, os.path.basename(g["url"])), g["url"], info

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    names = json.load(open(os.path.join(os.path.dirname(__file__), "donors.json")))["models"]
    if a.only: names = [n for n in names if n in a.only]
    manpath = os.path.join(DON, "donors_manifest.json")
    man = json.load(open(manpath)) if os.path.exists(manpath) else {}
    for n in names:
        src, url, info = fetch(n)
        out = os.path.join(DON, f"{n}.glb")
        subprocess.run([blender_bin(), "-b", "--factory-startup", "--python-exit-code", "1", "-P",
                        os.path.join(os.path.dirname(__file__), "_strip_donor.py"), "--", src, out],
                       check=True, stdout=subprocess.DEVNULL)
        man[n] = {"source_url": url, "page": f"https://polyhaven.com/a/{n}", "license": "CC0 1.0",
                  "authors": list(info.get("authors", {}).keys()), "source_gltf_sha256": sha(src),
                  "glb": f"production/backgrounds/donors/{n}.glb", "glb_sha256": sha(out),
                  "glb_bytes": os.path.getsize(out)}
        print(f"{n}: {man[n]['glb_bytes']//1024} KB")
        json.dump(man, open(manpath, "w"), indent=1, sort_keys=True)

if __name__ == "__main__":
    main()
