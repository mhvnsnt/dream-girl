#!/usr/bin/env python3
"""FLA CUTOUT lane — split DG_PIECE_LIBRARY_V001 into per-character .fla volumes.

Why: the single library .fla is ~166MB (media stored twice: media/ + bin/*.dat,
the authentic XFL layout from build_fla.py) — over GitHub's 100MB single-file
push limit. Per-character volumes keep every file git-pushable with no LFS.
The single-file library still exists in the workdir for local use.
Each volume is a complete valid XFL .fla (DOMDocument + its media/symbols +
Scene 1 NOTES layer). Validated the same way as the full library (XML
well-formed, every media/bin/include/instance reference resolves).
"""
import json
import os
import shutil
import time
import zipfile
from collections import Counter

WORK = "/home/hatch/workspace/_fla-cutout-bank-20261112/cutout"
MANIFEST = os.path.join(WORK, "MANIFEST.json")
FULL_FLA = os.path.join(WORK, "fla", "DG_PIECE_LIBRARY_V001.fla")
OUTDIR = os.path.join(WORK, "fla", "split")
NOW = int(time.time())


def main():
    m = json.load(open(MANIFEST))
    by_char = {}
    for p in m["pieces"]:
        by_char.setdefault(p["character"], []).append(p)
    os.makedirs(OUTDIR, exist_ok=True)
    zfull = zipfile.ZipFile(FULL_FLA)
    full_names = set(zfull.namelist())
    import xml.etree.ElementTree as ET
    dom_full = ET.fromstring(zfull.read("DOMDocument.xml"))
    ns = {"x": "http://ns.adobe.com/xfl/2008/"}
    media_by_name = {}
    for b in dom_full.find("x:media", ns):
        media_by_name[b.get("name")] = b.get("bitmapDataHRef")
    report = {}
    for char in sorted(by_char):
        pieces = sorted(by_char[char], key=lambda z: z["symbol"])
        vol = "DG_PIECE_LIBRARY_V001_%s" % char
        vx = os.path.join(OUTDIR, vol)
        if os.path.exists(vx):
            shutil.rmtree(vx)
        for sub in ("LIBRARY", "media", "bin", "META-INF"):
            os.makedirs(os.path.join(vx, sub))
        # media + bin + LIBRARY xml: read from the full .fla zip (no 2nd full copy on disk)
        # Media filename is AUTHORITATIVE from the symbol's own LIBRARY xml
        # (build script renames on basename collision: <SYMBOL>.png) — never
        # guess it from the source basename.
        def media_fn_for(p):
            lib = ET.fromstring(zfull.read("LIBRARY/" + p["symbol"] + ".xml"))
            for bi in lib.iter("{http://ns.adobe.com/xfl/2008/}DOMBitmapInstance"):
                return bi.get("libraryItemName").replace("media/", "", 1)
            return p["file"]
        for p in pieces:
            media_fn = media_fn_for(p)
            with open(os.path.join(vx, "media", media_fn), "wb") as f:
                f.write(zfull.read("media/" + media_fn))
            bin_name = media_by_name.get("media/" + media_fn)
            if bin_name and "bin/" + bin_name in full_names:
                with open(os.path.join(vx, "bin", bin_name), "wb") as f:
                    f.write(zfull.read("bin/" + bin_name))
            with open(os.path.join(vx, "LIBRARY", p["symbol"] + ".xml"), "wb") as f:
                f.write(zfull.read("LIBRARY/" + p["symbol"] + ".xml"))
        # DOMDocument for this volume (same builders as build_fla_library.py)
        import uuid
        XFL_NS = "http://ns.adobe.com/xfl/2008/"

        def esc(s):
            return (s.replace("&", "&amp;").replace("<", "&lt;")
                    .replace(">", "&gt;").replace('"', "&quot;"))

        def item_id(name):
            return str(uuid.UUID(bytes=uuid.uuid5(
                uuid.NAMESPACE_URL, "dg-piece-library:" + name).bytes))

        def tw(px):
            return int(round(px * 20))
        media_xml = "".join(
            '<DOMBitmapItem name="media/%s" itemID="%s" useImportedJPEGData="false" compressionType="lossless" '
            'originalCompressionType="lossless" quality="50" href="media/%s" bitmapDataHRef="%s" '
            'frameRight="%d" frameBottom="%d"/>'
            % (esc(media_fn_for(p)),
               item_id("media:" + media_fn_for(p)),
               esc(media_fn_for(p)),
               esc(media_by_name.get("media/" + media_fn_for(p), "")),
               tw(p["size_px"][0]), tw(p["size_px"][1]))
            for p in pieces)
        includes_xml = "".join(
            '<Include href="LIBRARY/%s.xml" itemIcon="1" loadImmediate="false" itemID="%s" lastModified="%d"/>'
            % (esc(p["symbol"]), item_id(p["symbol"]), NOW) for p in pieces)
        notes = [
            "DG PIECE LIBRARY V001 — %s volume (%d symbols)." % (char, len(pieces)),
            "Full library: DG_PIECE_LIBRARY_V001 (410 symbols, 10 characters). See fla-library/MANIFEST.md.",
            "Method: Harmony cutout method (docs/production/HARMONY-CUTOUT-METHOD.md, method/harmony-cutout 32fb2951).",
            "One thing per piece, nothing baked in. Alpha verified per piece — see MANIFEST.json.",
        ]
        dom = ('<DOMDocument xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="%s" '
               'backgroundColor="#FFFFFF" width="1920" height="1280" frameRate="24" currentTimeline="1" '
               'xflVersion="2.1" creatorInfo="Adobe Animate" majorVersion="22">'
               '<media>%s</media><symbols>%s</symbols>'
               '<timelines><DOMTimeline name="Scene 1" layerDepthEnabled="true"><layers>'
               '<DOMLayer name="NOTES" color="#6D0101" autoNamed="false" locked="true" layerType="guide"><frames>'
               '<DOMFrame index="0" duration="1" keyMode="9728"><elements>%s</elements></DOMFrame>'
               '</frames></DOMLayer></layers></DOMTimeline></timelines></DOMDocument>'
               % (XFL_NS, media_xml, includes_xml,
                  "".join('<DOMStaticText>%s</DOMStaticText>' % esc(l) for l in notes)))
        with open(os.path.join(vx, "DOMDocument.xml"), "w") as f:
            f.write(dom)
        with open(os.path.join(vx, vol + ".xfl"), "w") as f:
            f.write("PROXY-CS5")
        with open(os.path.join(vx, "mimetype"), "w") as f:
            f.write("application/vnd.adobe.flash.video")
        with open(os.path.join(vx, "META-INF", "metadata.xml"), "w") as f:
            f.write('<metadata xmlns="http://ns.adobe.com/xfl/2008/"><DocumentMetadata/></metadata>')
        with open(os.path.join(vx, "PublishSettings.xml"), "w") as f:
            f.write("<PublishSettings/>")
        with open(os.path.join(vx, "MobileSettings.xml"), "w") as f:
            f.write("<MobileSettings/>")
        fla_path = os.path.join(OUTDIR, vol + ".fla")
        with zipfile.ZipFile(fla_path, "w", zipfile.ZIP_DEFLATED) as z:
            for root, _, files in os.walk(vx):
                for fn in sorted(files):
                    full = os.path.join(root, fn)
                    z.write(full, os.path.relpath(full, vx))
        shutil.rmtree(vx)  # xfl dir is redundant once zipped — keep disk lean
        # validate this volume
        z = zipfile.ZipFile(fla_path)
        names = set(z.namelist())
        d = ET.fromstring(z.read("DOMDocument.xml"))
        bad = []
        for b in d.find("x:media", ns):
            if b.get("href") not in names:
                bad.append(("media", b.get("href")))
            if "bin/" + b.get("bitmapDataHRef") not in names:
                bad.append(("bin", b.get("bitmapDataHRef")))
        for inc in d.find("x:symbols", ns):
            if inc.get("href") not in names:
                bad.append(("symbol", inc.get("href")))
        media_names = {b.get("name") for b in d.find("x:media", ns)}
        for n in sorted(names):
            if n.startswith("LIBRARY/"):
                r = ET.fromstring(z.read(n))
                for bi in r.iter("{http://ns.adobe.com/xfl/2008/}DOMBitmapInstance"):
                    if bi.get("libraryItemName") not in media_names:
                        bad.append(("bitmap", n))
        print("%-10s %3d symbols  %10d bytes  refs: %s"
              % (char, len(pieces), os.path.getsize(fla_path),
                 "OK" if not bad else str(bad)))
        report[char] = {"volume": vol + ".fla", "symbols": len(pieces),
                        "bytes": os.path.getsize(fla_path),
                        "refs_ok": not bad}
    with open(os.path.join(OUTDIR, "split-report.json"), "w") as f:
        json.dump(report, f, indent=1)
    print("total volumes:", len(report),
          "total bytes:", sum(v["bytes"] for v in report.values()))


if __name__ == "__main__":
    main()
