#!/usr/bin/env python3
"""FLA CUTOUT lane — build DG_PIECE_LIBRARY_V001.fla (XFL direct authoring).

Assembles every verified cut piece into ONE .fla piece library:
  one graphic symbol per piece (bitmap inside), named DG_<CHAR>_<PART>_<VIEW>.
Scene 1 holds only a NOTES guide layer (this is a LIBRARY, not a posed puppet).
XFL authoring reuses the build_fla.py pattern from the Animate wire-in lane
(~/workspace/_adobe-animate-wirein-20261112/build_fla.py) — same DOMDocument /
DOMSymbolItem / DOMBitmapItem shapes, same bin/*.dat crc media store.

Include set (mechanical, auditable):
  - every PNG in the classified audit (/tmp/fla_classified.jsonl) EXCEPT the
    exclusion list below;
  - + 3 fresh Valerie cuts from cut_valerie.py (this lane, binary alpha).
Exclusions (recorded in MANIFEST.md):
  - class RGB-NO-ALPHA (contact sheets, debug paint — not pieces)
  - basename contains contact-sheet / reassembly / _debug / BLINK_CYCLE
  - rebuild/front HAIR_SIDE_L + HAIR_SIDE_R (verified mislabeled: arm/shirt
    crops, NOT hair — own-eyes check this lane)
  - boochie clothing relaxed/swim *-v1, *-v2, *-v4 (manifest UNUSED)
  - freakyt unused (brow_L/R NOT CUT, nose-v1, mouth_*-v1, everyday/*-v1)
  - janae unused 5 (brow-L-tq, ear-L/R-front, head-base-tq, nose-tq)
Metadata: per-lane PIECE-MANIFEST.json entries matched by basename when present
(draw_order / peg / pivot / source sheet); otherwise filename-derived.
Alpha class per file comes from the distance-transform classification
(BINARY / EDGE-AA / NEAR-BINARY / SOFT-EDGE / SOFT-INTERIOR / FX-GLOW).
SOFT-INTERIOR is NOT an auto-exclusion: thin soft-stroke feature art
(brows/eyes/mouths/hands) carries it legitimately — the manifest notes it.
The ONE real soft defect (cutout-boochie.png) is included flagged RE-CUT OWED.

Outputs (cutout/fla/ + cutout/):
  DG_PIECE_LIBRARY_V001.fla, DG_PIECE_LIBRARY_V001/ (xfl dir),
  MANIFEST.json, MANIFEST.md
"""
import json
import os
import re
import shutil
import time
import uuid
import zipfile
import zlib
from collections import Counter, defaultdict

from PIL import Image

WORK = "/home/hatch/workspace/_fla-cutout-bank-20261112/cutout"
OUTDIR = os.path.join(WORK, "fla")
XFL_NAME = "DG_PIECE_LIBRARY_V001"
XFL_NS = "http://ns.adobe.com/xfl/2008/"
STAGE_W, STAGE_H, FPS = 1920, 1280, 24
NOW = int(time.time())

CLASSIFIED = "/tmp/fla_classified.jsonl"
VALERIE_DIR = os.path.join(WORK, "pieces")

# (audit path substring, character, source-sheet label)
LANES = [
    ("/_guys-rigs-recut-20261111/pieces/quezada/v11/", "QUEZADA",
     "quezada v11 generations (media-generation-v11-*.webp)"),
    ("/_guys-rigs-recut-20261111/rebuild/pieces/front/", "QUEZADA",
     "rebuild front manifest (sheet_x/sheet_y)"),
    ("/_guys-rigs-recut-20261111/rebuild/pieces/back/", "QUEZADA",
     "rebuild back manifest"),
    ("/_guys-rigs-recut-20261111/rebuild/pieces/tq/", "QUEZADA",
     "rebuild tq manifest"),
    ("/_cast-basebodies-20261112/boochie-2d/", "BOOCHIE",
     "boochie-2d sheets (relaxed-home / swimwear / everyday v1)"),
    ("/_cast-basebodies-20261112/freakyt-2d/", "FREAKYT",
     "freakyt-sheet-v1-turnaround.webp"),
    ("/_cast-basebodies-20261112/janae-2d/", "JANAE",
     "designs/janae-basebody-full-sheet-v1.jpg"),
    ("/_cast-basebodies-20261112/montray-2d/", "MONTRAY",
     "montray-2d sheets (everyday_teacher / shirtless_action / relaxed_home / swimwear_beach)"),
    ("/_cast-basebodies-20261112/ozzie-2d/", "OZZIE",
     "ozzie-2d sheets (bare-body T-pose v3 GATE PASS)"),
    ("/_cast-basebodies-20261112/quezada-2d/", "QUEZADA",
     "quezada-sheet-v1.webp / relaxed-outfit-sheet-v1"),
    ("/_cast-basebodies-20261112/tammy-2d/", "TAMMY",
     "designs/tammy-basebody-sheet-v1.jpg"),
    ("/_cast-basebodies-20261112/terico-2d/", "TERICO",
     "terico-2d sheets (everyday / relaxed_home / swimwear)"),
    ("/dream-girl/designs/cutout-", "CUTOUT",
     "designs/ whole-figure cutouts (showcase sheets)"),
    ("/dream-girl/designs/tammy-figure-", "TAMMY",
     "designs/ tammy whole-figure cutouts"),
]

JANAE_UNUSED = {
    "janae-piece-brow-L-tq-v1.png", "janae-piece-ear-L-front-v1.png",
    "janae-piece-ear-R-front-v1.png", "janae-piece-head-base-tq-v1.png",
    "janae-piece-nose-tq-v1.png",
}
FREAKYT_UNUSED_RES = [
    re.compile(r"pieces/features/brow_[LR]\.png$"),
    re.compile(r"pieces/features/nose-v1\.png$"),
    re.compile(r"pieces/features/mouth_.*-v1\.png$"),
    re.compile(r"pieces/everyday/.*-v1\.png$"),
]
BOOCHIE_UNUSED_RES = [
    re.compile(r"clothing/relaxed/.*-v[124]\.png$"),
    re.compile(r"clothing/swim/.*-v[124]\.png$"),
]


def is_excluded(path, cls):
    base = os.path.basename(path)
    if cls == "RGB-NO-ALPHA":
        return "no alpha channel (contact sheet / debug paint — not a piece)"
    if "contact-sheet" in base or "reassembly" in base or "_debug" in base:
        return "composite / contact sheet / debug artifact — not a piece"
    if "BLINK_CYCLE" in base:
        return "blink-cycle strip, not a single piece (build_fla.py skips it too)"
    if base in ("DG_QUEZADA_FRONT_HAIR_SIDE_L.png",
                "DG_QUEZADA_FRONT_HAIR_SIDE_R.png"):
        return ("MISLABELED — verified by eye: arm/shirt crops, NOT hair; "
                "torso+arm pieces already cover that art")
    if "/boochie-2d/" in path:
        for rx in BOOCHIE_UNUSED_RES:
            if rx.search(path):
                return "UNUSED per boochie-2d PIECE-MANIFEST.json (superseded iteration)"
    if "/freakyt-2d/" in path:
        for rx in FREAKYT_UNUSED_RES:
            if rx.search(path):
                return "UNUSED per freakyt-2d PIECE-MANIFEST.json"
    if "/janae-2d/" in path and base in JANAE_UNUSED:
        return "UNUSED per janae-2d PIECE-MANIFEST.json"
    if base == "DG_MONTRAY_PROP_SKATEBOARD_PINK.png":
        return ("SOFT-INTERIOR translucent prop (pink board renders ghostly); "
                "standard skateboard piece included instead")
    return None


def lane_of(path):
    for sub, char, sheet in LANES:
        if sub in path:
            return char, sheet
    return "UNKNOWN", ""


def symbol_name(char, path):
    base = os.path.basename(path)
    stem = os.path.splitext(base)[0]
    stem = re.sub(r"^DG_", "", stem)
    stem = re.sub(r"[^A-Za-z0-9]+", "_", stem).strip("_").upper()
    if char == "CUTOUT":
        return "DG_CUTOUT_" + stem
    if stem.startswith(char):
        return "DG_" + stem
    return "DG_%s_%s" % (char, stem)


# ---------- manifest metadata (best effort, basename match) ----------
def load_manifest_meta():
    meta = {}  # basename -> dict

    def put(basename, d):
        if basename not in meta:
            meta[basename] = {}
        meta[basename].update({k: v for k, v in d.items() if v is not None})

    def walk(obj, ctx=None):
        if isinstance(obj, dict):
            f = obj.get("file") or obj.get("path")
            if isinstance(f, str) and f.lower().endswith(".png"):
                put(os.path.basename(f), {
                    "part": obj.get("name"),
                    "draw_order": obj.get("draw_order"),
                    "peg": obj.get("peg"),
                    "pivot": obj.get("pivot"),
                    "source": obj.get("source") or obj.get("source_sheet"),
                    "size_px": obj.get("size_px"),
                })
            for v in obj.values():
                walk(v, ctx)
        elif isinstance(obj, list):
            for v in obj:
                walk(v, ctx)

    cands = [
        "/home/hatch/workspace/_guys-rigs-recut-20261111/pieces/quezada/v11/v11_manifest.json",
        "/home/hatch/workspace/_guys-rigs-recut-20261111/rebuild/pieces/front/manifest.json",
        "/home/hatch/workspace/_guys-rigs-recut-20261111/rebuild/pieces/back/manifest.json",
        "/home/hatch/workspace/_guys-rigs-recut-20261111/rebuild/pieces/tq/manifest.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/freakyt-2d/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/janae-2d/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/boochie-2d/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/montray-2d/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/terico-2d/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/quezada-2d/manifest/PIECE-MANIFEST.json",
        "/home/hatch/workspace/_cast-basebodies-20261112/ozzie-2d/tools/harmony-cutout/PIECE-MANIFEST.json",
    ]
    for c in cands:
        try:
            walk(json.load(open(c)))
        except Exception as e:
            print("manifest skip %s: %s" % (c, e))
    # v11 manifest entries are keyed by filename with source/note fields
    try:
        v11 = json.load(open(cands[0]))
        for k, v in v11.items():
            if isinstance(v, dict):
                put(k, {"source": v.get("source"), "note": v.get("note"),
                        "size_px": v.get("size")})
    except Exception as e:
        print("v11 extra skip:", e)
    return meta


# ---------- XFL builders (same shapes as build_fla.py) ----------
def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def item_id(name):
    return str(uuid.UUID(bytes=uuid.uuid5(
        uuid.NAMESPACE_URL, "dg-piece-library:" + name).bytes))


def tw(px):
    return int(round(px * 20))


def matrix(a=1.0, d=1.0, tx=0, ty=0):
    return ('<matrix><Matrix a="%s" b="0" c="0" d="%s" tx="%s" ty="%s"/></matrix>'
            % ("%g" % a, "%g" % d, "%g" % tx, "%g" % ty))


def tpoint(x, y):
    return '<transformationPoint><Point x="%s" y="%s"/></transformationPoint>' % ("%g" % x, "%g" % y)


def layer(name, frames_xml, color="#000000", locked=False, layer_type=None):
    attrs = ' name="%s" color="%s" autoNamed="false"' % (esc(name), color)
    if locked:
        attrs += ' locked="true"'
    if layer_type:
        attrs += ' layerType="%s"' % layer_type
    return "<DOMLayer%s><frames>%s</frames></DOMLayer>" % (attrs, frames_xml)


def frame(index, elements, duration=1, name=None):
    nm = (' name="%s"' % esc(name)) if name else ""
    return ('<DOMFrame index="%d" duration="%d" keyMode="9728"%s><elements>%s</elements></DOMFrame>'
            % (index, duration, nm, elements))


def symbol_doc(name, layers_xml):
    return ('<DOMSymbolItem xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="%s" name="%s" '
            'itemID="%s" symbolType="graphic" lastModified="%d"><timeline><DOMTimeline name="%s">'
            '<layers>%s</layers></DOMTimeline></timeline></DOMSymbolItem>'
            % (XFL_NS, esc(name), item_id(name), NOW, esc(name), layers_xml))


def main():
    rows = [json.loads(l) for l in open(CLASSIFIED)]
    meta = load_manifest_meta()
    print("manifest metadata entries:", len(meta))

    pieces = []   # dicts: symbol, src, char, sheet, alpha_class, w, h, bytes, meta
    excluded = []
    seen_symbols = {}
    for r in rows:
        path = r["file"]
        cls = r.get("class", "?")
        why = is_excluded(path, cls)
        if why:
            excluded.append({"file": path, "alpha_class": cls, "reason": why})
            continue
        if r.get("class") in ("ERROR", "SKIP-WEBP"):
            excluded.append({"file": path, "alpha_class": cls,
                             "reason": r.get("error", "skipped (webp/error)")})
            continue
        char, sheet = lane_of(path)
        sym = symbol_name(char, path)
        if sym in seen_symbols:  # uniqueness guard
            i = 2
            while ("%s_%d" % (sym, i)) in seen_symbols:
                i += 1
            sym = "%s_%d" % (sym, i)
        seen_symbols[sym] = path
        try:
            w, h = r["size"]
            nbytes = os.path.getsize(path)
        except Exception as e:
            excluded.append({"file": path, "alpha_class": cls,
                             "reason": "unreadable on disk: %s" % e})
            continue
        m = meta.get(os.path.basename(path), {})
        alpha_note = {
            "BINARY": "binary 0/255 alpha (flood-fill key / clean cut)",
            "EDGE-AA": "edge anti-aliasing only (mid pixels hug the outline)",
            "NEAR-BINARY": "near-binary (median nonzero alpha >=253; soft edge band only)",
            "SOFT-EDGE": "soft edge band (generated art — usable as-is)",
            "SOFT-INTERIOR": ("soft-stroke feature art — thin line art whose alpha "
                              "IS the art, not a cut defect; see MANIFEST.md"),
            "FX-GLOW": "translucent by design (guardian glow FX)",
        }.get(cls, "")
        if os.path.basename(path) == "cutout-boochie.png":
            alpha_note = ("REAL DEFECT — figure interior median alpha 221/255 "
                          "(p10 110): translucent, ghosts over non-black bg. "
                          "Included flagged; RE-CUT OWED (see GAP G-2).")
        pieces.append({
            "symbol": sym,
            "file": os.path.basename(path),
            "src": path,
            "character": char,
            "source_sheet": m.get("source") or sheet,
            "part": m.get("part"),
            "draw_order": m.get("draw_order"),
            "peg": m.get("peg"),
            "pivot": m.get("pivot"),
            "manifest_note": m.get("note"),
            "alpha_class": cls,
            "alpha_note": alpha_note,
            "alpha_verified": "PIL mode + histogram + distance-transform classification",
            "cut_method": "lane cut (flood-fill key / generated piece — see source lane manifest)",
            "size_px": [w, h],
            "bytes": nbytes,
        })

    # fresh Valerie cuts (this lane)
    for fn in ["DG_VALERIE_FRONT.png", "DG_VALERIE_CLOSEUP.png",
               "DG_VALERIE_CATPAWS.png"]:
        p = os.path.join(VALERIE_DIR, fn)
        im = Image.open(p)
        w, h = im.size
        src_map = {"DG_VALERIE_FRONT.png": "designs/valerie-portraits/valerie-portrait-1-front.jpg",
                   "DG_VALERIE_CLOSEUP.png": "designs/valerie-portraits/valerie-portrait-2-closeup.jpg",
                   "DG_VALERIE_CATPAWS.png": "designs/valerie-portraits/valerie-portrait-3-catpaws.jpg"}
        sym = "DG_VALERIE_" + fn.replace("DG_VALERIE_", "").replace(".png", "")
        pieces.append({
            "symbol": sym, "file": fn, "src": p, "character": "VALERIE",
            "source_sheet": src_map[fn], "part": sym.replace("DG_VALERIE_", ""),
            "draw_order": None, "peg": None, "pivot": None, "manifest_note": None,
            "alpha_class": "BINARY",
            "alpha_note": "binary 0/255 alpha — fresh flood-fill outline cut this lane (own-eyes checked on pink)",
            "alpha_verified": "PIL mode + histogram + distance-transform classification",
            "cut_method": "PIL/OpenCV flood-fill background key (tol 30, border-connected, close 3x3 x2, largest-component) — INTERIM; Inkscape vector re-cut OWED",
            "size_px": [w, h], "bytes": os.path.getsize(p),
        })

    total_bytes = sum(p["bytes"] for p in pieces)
    print("pieces:", len(pieces), "total media bytes:", total_bytes)
    print("per character:", dict(Counter(p["character"] for p in pieces)))
    print("alpha classes:", dict(Counter(p["alpha_class"] for p in pieces)))
    print("excluded:", len(excluded))
    print("manifest-metadata hits:", sum(1 for p in pieces if p["part"] or p["draw_order"] is not None))

    # ---------- author XFL ----------
    if os.path.exists(OUTDIR):
        shutil.rmtree(OUTDIR)
    xfl = os.path.join(OUTDIR, XFL_NAME)
    for sub in ("LIBRARY", "media", "bin", "META-INF"):
        os.makedirs(os.path.join(xfl, sub))
    media_items, bin_names = [], {}
    symbols = {}
    for p in sorted(pieces, key=lambda z: z["symbol"]):
        src, fn = p["src"], p["file"]
        # media filenames must be unique inside media/ — prefix collisions
        media_fn = fn
        dst = os.path.join(xfl, "media", media_fn)
        if os.path.exists(dst):
            media_fn = p["symbol"] + ".png"
            dst = os.path.join(xfl, "media", media_fn)
        shutil.copyfile(src, dst)
        crc = zlib.crc32(open(src, "rb").read()) & 0xffffffff
        bin_name = "M 1 %d.dat" % crc
        shutil.copyfile(src, os.path.join(xfl, "bin", bin_name))
        bin_names[p["symbol"]] = bin_name
        w, h = p["size_px"]
        media_items.append((p["symbol"], media_fn, w, h))
        art = ('<DOMBitmapInstance libraryItemName="media/%s" symbolType="graphic">%s%s</DOMBitmapInstance>'
               % (esc(media_fn), matrix(), tpoint(0, 0)))
        layers = layer("art", frame(0, art, duration=1), color="#999999")
        notes = layer("NOTES", frame(0,
            "".join('<DOMStaticText>%s</DOMStaticText>' % esc(l) for l in [
                "PIECE %s" % p["symbol"],
                "Character: %s | Part: %s" % (p["character"], p["part"] or p["file"]),
                "Source: %s" % p["source_sheet"],
                "Alpha: %s — %s" % (p["alpha_class"], p["alpha_note"]),
                "Cut: %s" % p["cut_method"],
                "Size: %dx%d | Draw order: %s | Peg: %s | Pivot: %s"
                % (w, h, p["draw_order"], p["peg"], p["pivot"]),
            ]), duration=1), color="#6D0101", locked=True, layer_type="guide")
        symbols[p["symbol"]] = symbol_doc(p["symbol"], layers + notes)

    for name, xml in symbols.items():
        with open(os.path.join(xfl, "LIBRARY", name + ".xml"), "w") as f:
            f.write(xml)
    media_xml = "".join(
        '<DOMBitmapItem name="media/%s" itemID="%s" useImportedJPEGData="false" compressionType="lossless" '
        'originalCompressionType="lossless" quality="50" href="media/%s" bitmapDataHRef="%s" '
        'frameRight="%d" frameBottom="%d"/>'
        % (esc(fn), item_id("media:" + fn), esc(fn), esc(bin_names[sym]), tw(w), tw(h))
        for (sym, fn, w, h) in media_items)
    includes_xml = "".join(
        '<Include href="LIBRARY/%s.xml" itemIcon="1" loadImmediate="false" itemID="%s" lastModified="%d"/>'
        % (esc(nm), item_id(nm), NOW) for nm in sorted(symbols))
    notes_text = [
        "DG PIECE LIBRARY V001 — FLA cutout piece library (Dream Girl).",
        "Pieces: %d symbols, %d characters. One graphic symbol per verified cut piece." % (len(symbols), len(set(p["character"] for p in pieces))),
        "Method: Toon Boom Harmony cutout method (docs/production/HARMONY-CUTOUT-METHOD.md, branch method/harmony-cutout 32fb2951).",
        "One thing per piece, nothing baked in; head bases carry NO baked features.",
        "Alpha verified per piece (PIL mode + histogram + distance-transform class). See MANIFEST.json / MANIFEST.md.",
        "Adobe Animate does NOT run on this Linux VM (Win/macOS only) — this .fla is XFL direct authoring, same path as DG_QUEZADA_PUPPET_V001.fla.",
        "Stage 1920x1280 @24fps. Scene 1 holds only this NOTES layer — place symbols from the Library.",
        "Known: cutout-boochie.png is SOFT-INTERIOR (translucent interior) — RE-CUT OWED. Tammy V4 panel-1 cut OWED (scrapbook sheet, needs Inkscape path trace).",
    ]
    dom = ('<DOMDocument xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="%s" '
           'backgroundColor="#FFFFFF" width="%d" height="%d" frameRate="%d" currentTimeline="1" '
           'xflVersion="2.1" creatorInfo="Adobe Animate" majorVersion="22">'
           '<media>%s</media><symbols>%s</symbols>'
           '<timelines><DOMTimeline name="Scene 1" layerDepthEnabled="true"><layers>%s</layers></DOMTimeline></timelines>'
           '</DOMDocument>' % (XFL_NS, STAGE_W, STAGE_H, FPS, media_xml, includes_xml,
           layer("NOTES", frame(0, "".join(
               '<DOMStaticText>%s</DOMStaticText>' % esc(l) for l in notes_text),
               duration=1), color="#6D0101", locked=True, layer_type="guide")))
    with open(os.path.join(xfl, "DOMDocument.xml"), "w") as f:
        f.write(dom)
    with open(os.path.join(xfl, XFL_NAME + ".xfl"), "w") as f:
        f.write("PROXY-CS5")
    with open(os.path.join(xfl, "mimetype"), "w") as f:
        f.write("application/vnd.adobe.flash.video")
    with open(os.path.join(xfl, "META-INF", "metadata.xml"), "w") as f:
        f.write('<metadata xmlns="http://ns.adobe.com/xfl/2008/"><DocumentMetadata/></metadata>')
    for extra in ("PublishSettings.xml", "MobileSettings.xml"):
        with open(os.path.join(xfl, extra), "w") as f:
            f.write("<PublishSettings/>" if "Publish" in extra else "<MobileSettings/>")

    fla_path = os.path.join(OUTDIR, XFL_NAME + ".fla")
    with zipfile.ZipFile(fla_path, "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(xfl):
            for fn in sorted(files):
                full = os.path.join(root, fn)
                z.write(full, os.path.relpath(full, xfl))
    print("fla:", fla_path, os.path.getsize(fla_path), "bytes; symbols:", len(symbols))

    manifest = {
        "library": XFL_NAME,
        "built": time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(NOW)),
        "method": "Harmony cutout method (docs/production/HARMONY-CUTOUT-METHOD.md, method/harmony-cutout 32fb2951); XFL direct authoring (build_fla.py pattern)",
        "stage": {"width": STAGE_W, "height": STAGE_H, "fps": FPS},
        "counts": {"pieces": len(pieces),
                   "per_character": dict(Counter(p["character"] for p in pieces)),
                   "alpha_classes": dict(Counter(p["alpha_class"] for p in pieces)),
                   "excluded": len(excluded)},
        "fla": {"file": XFL_NAME + ".fla", "bytes": os.path.getsize(fla_path),
                "symbols": len(symbols), "media": len(media_items)},
        "pieces": sorted(pieces, key=lambda z: (z["character"], z["symbol"])),
        "excluded": sorted(excluded, key=lambda z: z["file"]),
        "gaps": [
            "G-1 Tammy V4 sheet panel-1 cut OWED (scrapbook sheet; needs Inkscape vector-path trace).",
            "G-2 cutout-boochie.png SOFT-INTERIOR (translucent interior) — RE-CUT OWED.",
            "G-3 Terico true bare turnaround OWED (no bare-body pieces exist).",
            "G-4 Janae 'profile d45' file not located by name (d45 = denoise-0.45 batch).",
            "RESEARCH.md not landed yet at build time (research lane in progress) — library follows Harmony method + build_fla.py approach; re-check against RESEARCH.md when it lands.",
            "Inkscape NOT verified on this VM at build time (tooling lane installing) — fresh cuts are PIL/OpenCV interim; vector re-cuts owed.",
        ],
    }
    with open(os.path.join(WORK, "MANIFEST.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    print("manifest:", os.path.join(WORK, "MANIFEST.json"))


if __name__ == "__main__":
    main()
