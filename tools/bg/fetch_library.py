#!/usr/bin/env python3
"""Fetch + verify the DREAM GIRL look library (pins in tools/bg/library.json).

  python3 tools/bg/fetch_library.py            # download anything missing, verify, write LIBRARY_MANIFEST.json
  python3 tools/bg/fetch_library.py --verify   # only re-hash what is vendored

Sources: Poly Haven (CC0, api.polyhaven.com - md5 checked against the API) and the owner's own
mhvnsnt/cape-jones LUT pack (pinned commit, via `gh api`). Then bakes the Dream Girl layer:
production/backgrounds/library/dg/DG_<tod>.cube = our 撮影 grade + the mapped base LUT at its mix,
one portable .cube per time of day (Blender / Resolve / ffmpeg lut3d / AE).
"""
import argparse, base64, hashlib, json, os, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bgcommon import ROOT
PIN = json.load(open(os.path.join(ROOT, "tools/bg/library.json")))
LIB = os.path.join(ROOT, "production/backgrounds/library")
UA = {"User-Agent": "dream-girl-bg-pipeline/1.0"}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()

def sha256(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

def ph(asset, kind, res):
    files = json.loads(get(f"https://api.polyhaven.com/files/{asset}"))
    info = json.loads(get(f"https://api.polyhaven.com/info/{asset}"))
    if kind == "hdri":
        f = files["hdri"][res]["hdr"]; out = os.path.join(LIB, "hdri", f"{asset}_{res}.hdr")
    else:
        key = next(k for k in files if k.lower() in ("diffuse", "diff", "albedo", "color"))
        f = files[key][res]["jpg"]; out = os.path.join(LIB, "textures", f"{asset}_diff_{res}.jpg")
    return f, out, info

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--verify", action="store_true"); a = ap.parse_args()
    man = {"hdri": {}, "textures": {}, "luts": {}, "dg_luts": {}}
    for kind, sect in (("hdri", "hdri"), ("tex", "textures")):
        for asset, meta in PIN[sect].items():
            f, out, info = ph(asset, kind, meta["res"]) if not a.verify else (None, None, None)
            if a.verify:
                out = os.path.join(LIB, sect, f"{asset}_{meta['res']}.hdr" if kind == "hdri" else f"{asset}_diff_{meta['res']}.jpg")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            if not os.path.exists(out) and not a.verify:
                data = get(f["url"])
                if hashlib.md5(data).hexdigest() != f["md5"]: raise SystemExit(f"md5 mismatch {asset}")
                open(out, "wb").write(data); print("fetched", os.path.relpath(out, ROOT))
            entry = {"file": os.path.relpath(out, ROOT), "sha256": sha256(out), "license": "CC0-1.0",
                     "license_url": "https://polyhaven.com/license", "page": f"https://polyhaven.com/a/{asset}", **meta}
            if info: entry.update({"source_url": f["url"], "source_md5": f["md5"], "authors": list(info.get("authors", {}).keys()), "name": info.get("name")})
            man[sect][asset] = entry
    src = PIN["luts"]["_source"]
    for lut, meta in PIN["luts"].items():
        if lut.startswith("_"): continue
        out = os.path.join(LIB, "luts", f"{lut}.cube"); os.makedirs(os.path.dirname(out), exist_ok=True)
        if not os.path.exists(out) and not a.verify:
            data = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw",
                                   f"repos/{src['repo']}/contents/{src['path']}/{lut}.cube?ref={src['commit']}"], capture_output=True, check=True).stdout
            open(out, "wb").write(data); print("fetched", os.path.relpath(out, ROOT))
        man["luts"][lut] = {"file": os.path.relpath(out, ROOT), "sha256": sha256(out), "source": f"{src['repo']}@{src['commit'][:12]}:{src['path']}/{lut}.cube",
                            "license": src["license"], **meta}
    import lut as L
    for tod in sorted({t for k, m in PIN["luts"].items() if not k.startswith("_") for t in m["tods"]}):
        p = L.bake_dg(tod); man["dg_luts"][tod] = {"file": os.path.relpath(p, ROOT), "sha256": sha256(p),
                                                    "recipe": "post.grade(TOD) then base LUT at mix (tools/bg/lut.py bake_dg)"}
    json.dump(man, open(os.path.join(LIB, "LIBRARY_MANIFEST.json"), "w"), indent=1)
    print("manifest", os.path.relpath(os.path.join(LIB, "LIBRARY_MANIFEST.json"), ROOT))

if __name__ == "__main__":
    main()
