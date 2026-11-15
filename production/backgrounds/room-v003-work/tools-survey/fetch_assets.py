#!/usr/bin/env python3
"""Fetch the surveyed CC0 assets for the Tammy's-room tools survey (2026-11-14).
Mirrors the repo's own fetchers: Poly Haven via api.polyhaven.com with md5 checks
(same want-filter as tools/bg/fetch_donors.py: gltf 1k + .bin + _diff_/_alpha_),
AmbientCG 1K-JPG zips via the public v3 API (no key, CC0), Kenney Furniture Kit zip.
Writes a manifest JSON next to the assets. Run from the workdir.
"""
import hashlib, json, os, sys, urllib.request, zipfile

UA = {"User-Agent": "dream-girl-tools-survey/1.0"}
ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
MAN = {}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
        return r.read()

def md5(b): return hashlib.md5(b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()

def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(data)
    return os.path.getsize(path)

# --- Poly Haven textures: 1k diffuse jpg ---
for name in ["white_plaster_rough_01", "rough_linen", "plank_flooring"]:
    try:
        files = json.loads(get(f"https://api.polyhaven.com/files/{name}"))
        key = next(k for k in files if k.lower() in ("diffuse", "diff", "albedo", "color"))
        f = files[key]["1k"]["jpg"]
        data = get(f["url"])
        assert md5(data) == f["md5"], f"md5 mismatch {name}"
        p = os.path.join(ASSETS, "textures", f"{name}_diff_1k.jpg")
        save(p, data)
        MAN[name] = {"kind": "texture", "source": "polyhaven", "page": f"https://polyhaven.com/a/{name}",
                     "license": "CC0-1.0", "license_url": "https://polyhaven.com/license",
                     "source_url": f["url"], "source_md5": f["md5"], "file": os.path.relpath(p, ROOT),
                     "bytes": len(data), "sha256": sha(data)}
        print("ok tex", name, len(data))
    except Exception as e:
        MAN[name] = {"kind": "texture", "source": "polyhaven", "error": str(e)}
        print("FAIL tex", name, e)

# --- Poly Haven models: gltf 1k + bin + diff/alpha (fetch_donors.py want-filter) ---
MODELS = {"alarm_clock_01": 13006, "ceramic_vase_01": 2548, "potted_plant_04": 6097,
          "planter_pot_clay": 3080, "rubber_duck_toy": 4288, "binder_notebook": 18077,
          "wooden_bookshelf_worn": 10106}
for name, poly in MODELS.items():
    try:
        files = json.loads(get(f"https://api.polyhaven.com/files/{name}"))
        info = json.loads(get(f"https://api.polyhaven.com/info/{name}"))
        g = files["gltf"]["1k"]["gltf"]
        want = {os.path.basename(g["url"]): g}
        for rel, meta in g["include"].items():
            if rel.endswith(".bin") or "_diff_" in rel or "_alpha" in rel:
                want[rel] = meta
        got = []
        for rel, meta in want.items():
            data = get(meta["url"])
            if "md5" in meta:
                assert md5(data) == meta["md5"], f"md5 mismatch {name}/{rel}"
            p = os.path.join(ASSETS, "models", name, rel)
            save(p, data)
            got.append({"file": os.path.relpath(p, ROOT), "bytes": len(data), "sha256": sha(data)})
        MAN[name] = {"kind": "model", "source": "polyhaven", "page": f"https://polyhaven.com/a/{name}",
                     "license": "CC0-1.0", "license_url": "https://polyhaven.com/license",
                     "source_url": g["url"], "source_md5": g["md5"],
                     "polycount_api": info.get("polycount"), "polycount_checked": poly,
                     "authors": list(info.get("authors", {}).keys()), "files": got}
        print("ok model", name, "polys", info.get("polycount"), "files", len(got))
    except Exception as e:
        MAN[name] = {"kind": "model", "source": "polyhaven", "error": str(e)}
        print("FAIL model", name, e)

# --- AmbientCG materials: 1K-JPG zip, extract the Color map only ---
for aid, use in [("Fabric080", "pink-mauve fabric: rug/curtains"),
                 ("Plaster001", "plain plaster: walls, tint pink via toon base"),
                 ("WoodFloor051", "light wood floor, alt to Poly Haven wood_floor"),
                 ("Paper001", "paper: diary pages / desk paper")]:
    try:
        url = f"https://ambientcg.com/get?file={aid}_1K-JPG.zip"
        data = get(url)
        zp = os.path.join(ASSETS, "textures", f"{aid}_1K-JPG.zip")
        save(zp, data)
        z = zipfile.ZipFile(zp)
        names = z.namelist()
        color = [n for n in names if n.endswith("_Color.jpg")]
        assert color, f"no Color map in {aid} zip: {names}"
        out = os.path.join(ASSETS, "textures", os.path.basename(color[0]))
        save(out, z.read(color[0]))
        MAN[aid] = {"kind": "texture", "source": "ambientcg", "page": f"https://ambientcg.com/a/{aid}",
                    "license": "CC0-1.0", "license_url": "https://ambientcg.com/license/",
                    "source_url": url, "use": use, "zip_file": os.path.relpath(zp, ROOT),
                    "zip_bytes": len(data), "zip_sha256": sha(data),
                    "color_map": os.path.relpath(out, ROOT), "color_bytes": os.path.getsize(out),
                    "zip_contents": names}
        print("ok acg", aid, "zip", len(data), "color", os.path.basename(color[0]))
    except Exception as e:
        MAN[aid] = {"kind": "texture", "source": "ambientcg", "error": str(e)}
        print("FAIL acg", aid, e)

# --- Kenney Furniture Kit 2.0 (CC0) — direct zip URL as published in a third-party SOURCES.md ---
try:
    url = "https://kenney.nl/media/pages/assets/furniture-kit/440e0608a4-1677580847/kenney_furniture-kit.zip"
    data = get(url)
    if data[:2] != b"PK":
        raise ValueError(f"not a zip (first bytes {data[:40]!r})")
    zp = os.path.join(ASSETS, "kenney_furniture-kit.zip")
    save(zp, data)
    z = zipfile.ZipFile(zp)
    names = z.namelist()
    MAN["kenney_furniture_kit"] = {"kind": "model-pack", "source": "kenney",
        "page": "https://kenney.nl/assets/furniture-kit", "license": "CC0-1.0",
        "license_url": "https://kenney.nl/support", "source_url": url,
        "zip_file": os.path.relpath(zp, ROOT), "zip_bytes": len(data), "zip_sha256": sha(data),
        "files": len(names), "sample_models": [n for n in names if n.endswith(".glb")][:10]}
    print("ok kenney furniture kit", len(data), "files", len(names))
except Exception as e:
    MAN["kenney_furniture_kit"] = {"kind": "model-pack", "source": "kenney", "error": str(e)}
    print("FAIL kenney", e)

json.dump(MAN, open(os.path.join(ROOT, "assets", "MANIFEST.json"), "w"), indent=1, sort_keys=True)
print("manifest written")
