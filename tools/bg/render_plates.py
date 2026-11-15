#!/usr/bin/env python3
"""Render finished BG plates for EP01 cuts: BG + BOOK (multiplane foreground) + review preview.

  python3 tools/bg/render_plates.py 001R            # one cut
  python3 tools/bg/render_plates.py 101 102A 107    # several
  python3 tools/bg/render_plates.py --all           # every cut in production/backgrounds/cuts.json
  python3 tools/bg/render_plates.py --list

Outputs (per cut) in production/backgrounds/plates/ep01/<cut>/:
  EP01_<cut>_BG_v001.png     RGB, plate size incl. overscan (cuts.json "plate")
  EP01_<cut>_BOOK_v001.png   RGBA foreground overlay (only when the cut has a BOOK)
  EP01_<cut>_preview.jpg     960 px BG+BOOK composite for review / INDEX
then regenerates production/backgrounds/INDEX.md + plates.json + SHA256SUMS.
"""
import argparse, hashlib, json, os, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bgcommon import ROOT, blender_bin
import post
from PIL import Image
CUTS = os.path.join(ROOT, "production/backgrounds/cuts.json")
PL = os.path.join(ROOT, "production/backgrounds/plates/ep01")
VER = "v002"   # v002 = painterly TV-BG look (real light, atmosphere, Kuwahara brushwork); v001 = cel/ink look (git history)

def load():
    return {c["cut"]: c for c in json.load(open(CUTS))["cuts"]}

def diary_plate(c, out_bg):
    w, h = c["plate"]
    im = Image.open(os.path.join(ROOT, "production/backgrounds/textures/diary_paper_0.jpg")).convert("RGB").resize((w, h), Image.LANCZOS)
    im.save(out_bg, optimize=True)

LIBRARY_COPIES = {"101": ("production/backgrounds/ep01/quezada-room-morning/bg-room-paint-v002.png",
                          "production/backgrounds/ep01/quezada-room-morning/fg-bed-paint-v002.png")}

def style_of(c):
    return "cel" if c["post"] == "manga_bw" else "paint"

def render_cut(c, samples=24):
    cut = c["cut"]; d = os.path.join(PL, cut); os.makedirs(d, exist_ok=True)
    bg = os.path.join(d, f"EP01_{cut}_BG_{VER}.png"); bk = os.path.join(d, f"EP01_{cut}_BOOK_{VER}.png")
    w, h = c["plate"]; t0 = time.time()
    if c["location"] == "diary_space":
        diary_plate(c, bg)
    else:
        with tempfile.TemporaryDirectory() as td:
            raw_bg = os.path.join(td, "bg.png"); raw_bk = os.path.join(td, "book.png")
            args = ["--samples", str(samples), "--style", style_of(c), "--render", f"{c['camera']}:{raw_bg}:{w}x{h}:BG"]
            if c["book"]: args += ["--render", f"{c['camera']}:{raw_bk}:{w}x{h}:BOOK"]
            cmd = [blender_bin(), "-b", "--factory-startup", "--python-exit-code", "1", "-P",
                   os.path.join(ROOT, "tools/bg/_blender_build.py"), "--", c["location"], c["tod"]] + args
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                sys.stderr.write(r.stdout[-2000:] + r.stderr[-2000:]); raise SystemExit(f"render failed {cut}")
            raw_dir = os.path.join(ROOT, "production/backgrounds/plates/_raw", cut); os.makedirs(raw_dir, exist_ok=True)
            import shutil
            shutil.copy(raw_bg, os.path.join(raw_dir, "bg_raw.png"))
            if c["book"]: shutil.copy(raw_bk, os.path.join(raw_dir, "book_raw.png"))
            post.process(raw_bg, bg, mode=c["post"], tod=c["tod"], style=style_of(c))
            if c["book"]:
                post.process(raw_bk, bk, mode=c["post"], tod=c["tod"], style=style_of(c))
    if os.path.exists(bk) and Image.open(bk).getextrema()[3][1] == 0:
        os.remove(bk); print(f"  {cut}: BOOK pass empty in this framing -> no BOOK file (flag: book=true in cuts.json but nothing in frame)")
    if cut in LIBRARY_COPIES:   # adopted location-library slots (one source of truth, see INDEX.md)
        import shutil
        for src, dst in ((bg, LIBRARY_COPIES[cut][0]), (bk, LIBRARY_COPIES[cut][1])):
            if os.path.exists(src): shutil.copy(src, os.path.join(ROOT, dst))
    # review composite
    im = Image.open(bg).convert("RGBA")
    if os.path.exists(bk):
        im.alpha_composite(Image.open(bk).convert("RGBA"))
    pv = im.convert("RGB"); pv.thumbnail((960, 960)); pv.save(os.path.join(d, f"EP01_{cut}_preview.jpg"), quality=86)
    print(f"{cut}: {w}x{h} {c['location']}/{c['tod']} {time.time()-t0:.0f}s")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def write_index():
    cuts = json.load(open(CUTS))["cuts"]; rows = []; plates = {}
    for c in cuts:
        cut = c["cut"]; d = os.path.join(PL, cut)
        bg = os.path.join(d, f"EP01_{cut}_BG_{VER}.png"); bk = os.path.join(d, f"EP01_{cut}_BOOK_{VER}.png")
        if not os.path.exists(bg): continue
        rel = lambda p: os.path.relpath(p, ROOT)
        entry = {"bg": rel(bg), "book": rel(bk) if os.path.exists(bk) else None,
                 "preview": rel(os.path.join(d, f"EP01_{cut}_preview.jpg")), "size": c["plate"],
                 "location": c["location"], "tod": c["tod"], "camera": c["camera"], "bg_method": c["bg_method"],
                 "camera_move": c["camera_move"], "post": c["post"], "label": "BLENDER_PLATE" if c["location"] != "diary_space" else "PROCEDURAL_2D_PLATE"}
        plates[cut] = entry
        rows.append(f"| {cut} | {c['location']} | {c['tod']} | {c['bg_method']} | {c['plate'][0]}x{c['plate'][1]} | `{entry['bg']}` | {('`'+entry['book']+'`') if entry['book'] else '-'} | {c['camera']} | {c['camera_move']} |")
    json.dump(plates, open(os.path.join(ROOT, "production/backgrounds/plates.json"), "w"), indent=1)
    hdr = ["# EP01 BG INDEX - cut -> plate files (machine-readable twin: `plates.json`)", "",
           "Generated by `tools/bg/render_plates.py`. Cut builders read `production/backgrounds/plates.json`:",
           "`plates[cut].bg` is the bottom layer, the character cel goes over it, `plates[cut].book` (RGBA) goes on top.",
           "Plate sizes include overscan for the camera move. All plates are labelled BLENDER_PLATE (rendered from the",
           "repo's 3D sets) or PROCEDURAL_2D_PLATE; **no AI_PLATE is used**. bg_method rules: docs/production/BG-PIPELINE.md §3.", "",
           "| Cut | Location | TOD | BG method | Plate px | BG | BOOK | Camera preset | Camera move |",
           "|---|---|---|---|---|---|---|---|---|"]
    lib = ["", "## Location library `production/backgrounds/ep01/<location-slug>/` (deposits adopted, one source of truth)", "",
           "Cuts may deposit a plate they need now; this workstream adopts it here instead of starting a second tree.",
           "Folder convention from the CUT 101 deposit (PR #8): `bg-*.png` (bottom), `mid-*.png` (light / shadow layers), `fg-*.png` (BOOK, RGBA).", "",
           "| Cut | Location slug | Plates | Origin | Notes |", "|---|---|---|---|---|",
           "| CUT 101 (`cut002`) v1 | `ep01/quezada-room-morning/` | `bg-room.png`, `mid-shaft.png`, `mid-shadow.png`, `fg-bed.png` | CUT 101 v1 deposit, `tools/cuts/prepare_cut002.py` (PIL paint), NOT AI_PLATE | kept unchanged so existing cut lookups work |",
           "| CUT 101 v2 | `ep01/quezada-room-morning/` | `bg-room-v2.png`, `mid-shaft-v2.png`, `mid-shadow-v2.png`, `fg-bed-v2.png` | CUT 101 v2 deposit, `tools/cuts/pipeline_v2/paint_room_v2.py`, NOT AI_PLATE | kept unchanged |",
           "| CUT 101 BG-lane painted set (**location default**) | `ep01/quezada-room-morning/` | `bg-room-paint-v002.png`, `fg-bed-paint-v002.png` | this workstream: same layout as v2 (window left, posters + candle shelf, chains, mirror back-right, bed FG) rebuilt as a lit 3D set (`tools/bg/sets.py::quezada_room`) + painterly 撮影 post | identical to `plates/ep01/101/EP01_101_{BG,BOOK}_v002.png`; 2560x1440 like the deposit, light shaft baked into BG |",
           ]
    open(os.path.join(ROOT, "production/backgrounds/INDEX.md"), "w").write("\n".join(hdr + rows + lib) + "\n")
    # SHA256SUMS over everything committed under production/backgrounds (except sets/*.blend build products)
    base = os.path.join(ROOT, "production/backgrounds"); lines = []
    for dp, dn, fn in os.walk(base):
        dn[:] = [x for x in dn if x not in ("_src", "sets", "_raw")]
        for f in sorted(fn):
            if f in ("SHA256SUMS",) or f.endswith(".blend"): continue
            p = os.path.join(dp, f); lines.append(f"{sha(p)}  {os.path.relpath(p, base)}")
    open(os.path.join(base, "SHA256SUMS"), "w").write("\n".join(sorted(lines, key=lambda l: l[66:])) + "\n")

def write_provenance():
    import platform
    base = os.path.join(ROOT, "production/backgrounds")
    man = json.load(open(os.path.join(base, "donors/donors_manifest.json")))
    try:
        bv = subprocess.run([blender_bin(), "-v"], capture_output=True, text=True).stdout.splitlines()[0]
    except Exception:
        bv = "Blender 5.2 (version query failed)"
    L = ["# PROVENANCE — EP01 background plates, sets, donors, textures", "",
         "Generated by `tools/bg/render_plates.py` (re-run any command to refresh). Per-file SHA-256: `SHA256SUMS`.", "",
         "## Tools", f"- {bv} (EEVEE ray-traced GI + soft shadows, Standard view transform; Freestyle only for the manga B&W cuts)", f"- Python {platform.python_version()} + numpy + Pillow (post / textures / sheets)",
         "- ffmpeg (hybrid proof encode)", "", "## Labels",
         "- `BLENDER_PLATE`: rendered from the repo's 3D sets (`tools/bg/sets.py`) + post (`tools/bg/post.py`).",
         "- `PROCEDURAL_2D_PLATE`: diary paper painted by `tools/bg/paint_textures.py`.",
         "- **AI_PLATE: none.** No AI image model touched any BG plate, texture or set (v001 or v002).",
         "- STAND-IN: all wall posters (generic art, not licensed anime/K-pop art); #BEAUWAY poster (graphic, face blank); the hybrid-proof character (until rig/tammy-3d-anime lands).", "",
         "## Painted textures (procedural, deterministic, this repo)",
         "`production/backgrounds/textures/*` — cloud cards, posters, #BEAUWAY poster, diary paper, QUICKIE MART sign, graffiti tags. Fonts: DejaVu Sans Bold (Bitstream Vera licence), Comic Relief Bold (SIL OFL 1.1) if present on the build machine.", "",
         "## Third-party donor geometry (CC0 1.0, Poly Haven) — textures stripped to flat colour, re-skinned with the repo's painted materials", "",
         "| Asset | Source | Authors | Source glTF SHA-256 | Committed GLB SHA-256 |", "|---|---|---|---|---|"]
    for k in sorted(man):
        m = man[k]
        L.append(f"| {k} | {m['page']} | {', '.join(m.get('authors', []))} | `{m['source_gltf_sha256'][:16]}…` | `{m['glb_sha256'][:16]}…` |")
    L += ["", "## Adopted deposits", "- `ep01/quezada-room-morning/` v1/v2 plates: deposited by the CUT 101 work (PR #8), painted in-repo with PIL, NOT AI_PLATE; bytes unchanged here (see that folder's README).",
          "- `ep01/quezada-room-morning/*-paint-v002.png`: copies of this workstream's CUT 101 v002 plates.", "",
          "Licence: https://polyhaven.com/license (CC0 — no attribution required; credited anyway).", "",
          "## Research sources", "See `docs/production/BG-PIPELINE.md` §1–§2 (studio process, hybrid 2D/3D, Guilty Gear Xrd, Blender projection)."]
    open(os.path.join(base, "PROVENANCE.md"), "w").write("\n".join(L) + "\n")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cuts", nargs="*"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true"); ap.add_argument("--samples", type=int, default=16)
    ap.add_argument("--index-only", action="store_true")
    ap.add_argument("--ver", default=VER, help="plate version tag (default v002; room upgrade lane renders v003+)")
    ap.add_argument("--repost", action="store_true", help="re-run post (撮影) from cached raw renders in plates/_raw")
    a = ap.parse_args(); C = load()
    globals()["VER"] = a.ver
    if a.list:
        for k, c in C.items(): print(k, c["location"], c["tod"], c["camera"], c["plate"], c["bg_method"])
        return
    if a.repost:
        for k in (list(C) if a.all else a.cuts):
            c = C[k]; d = os.path.join(PL, k); raw = os.path.join(PL, "_raw", k)
            post.process(os.path.join(raw, "bg_raw.png"), os.path.join(d, f"EP01_{k}_BG_{VER}.png"), mode=c["post"], tod=c["tod"], style=style_of(c))
            if c["book"]: post.process(os.path.join(raw, "book_raw.png"), os.path.join(d, f"EP01_{k}_BOOK_{VER}.png"), mode=c["post"], tod=c["tod"], style=style_of(c))
            im = Image.open(os.path.join(d, f"EP01_{k}_BG_{VER}.png")).convert("RGBA")
            if c["book"]: im.alpha_composite(Image.open(os.path.join(d, f"EP01_{k}_BOOK_{VER}.png")).convert("RGBA"))
            pv = im.convert("RGB"); pv.thumbnail((960, 960)); pv.save(os.path.join(d, f"EP01_{k}_preview.jpg"), quality=86)
            print("reposted", k)
    elif not a.index_only:
        for k in (list(C) if a.all else a.cuts):
            render_cut(C[k], a.samples)
    write_provenance(); write_index()

if __name__ == "__main__":
    main()
