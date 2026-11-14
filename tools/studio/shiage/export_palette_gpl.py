#!/usr/bin/env python3
"""Export the Dream Girl universe master palette as a .gpl file.

Source: production/backgrounds/textures/posters-v2/color-keys.json (color-keys
lane, 2026-11-14) — the 24-colour universe master palette, weighted KMeans
across all 34 AI-poster-pack-V1 posters, ranked by total coverage.
Top colours: #1 #F4EAEC pale paper pink-white (in 32/34 posters),
#2 #060507 near-black (27/34), #3 #191C24 dark slate.
Sailor Moon pink (the universe colour-language key): #FA00A7.

.gpl is the GIMP palette format, which Krita imports natively
(Palette Docker: imports .gpl — FREE-TOOLS.md section 4.2). One file, no
account, no upload. The .gpl is a SWATCH list, not an indexed style system —
changing a swatch does NOT recolour painted pixels (Krita has no indexed
colour mode). The indexed-palette shiage system lives in OpenToonz/Tahoma2D
(FREE-TOOLS.md section 4.1); this file is the colour-key half: the keys the
painter picks from, in a format the painting desk can load.

Usage: python3 export_palette_gpl.py [PATH-TO-color-keys.json]
  Writes universe-palette.gpl next to this script.
"""
import json
import sys

DEFAULT_SRC = ("../../../../production/backgrounds/textures/posters-v2/"
               "color-keys.json")


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
    with open(src) as f:
        data = json.load(f)
    palette = data["universe_palette"]
    out = "universe-palette.gpl"
    with open(out, "w") as f:
        f.write("GIMP Palette\n")
        f.write("Name: Dream Girl Universe Master Palette\n")
        f.write("Columns: 4\n")
        f.write("# 24-colour universe master palette — weighted KMeans across "
                "34 AI Poster Pack V1 posters (color-keys lane, 2026-11-14).\n")
        f.write("# #1 #F4EAEC pale paper pink-white, #2 #060507 near-black, "
                "#3 #191C24 dark slate.\n")
        f.write("# Sailor Moon pink (universe colour-language key): #FA00A7.\n")
        f.write("# Diary pink (Dream Girl logo pink): #FD62A3.\n")
        f.write("# Ranked by total coverage across the pack; "
                "poster_count = posters the colour appears in.\n")
        for i, c in enumerate(palette, 1):
            r, g, b = c["rgb"]
            f.write(f"{r:3d} {g:3d} {b:3d}  "
                    f"#{i:02d} {c['hex']} {c['name']} "
                    f"({c['poster_count']}/34 posters, "
                    f"{c['coverage_total_pct']:.1f}% total)\n")
    print(f"Wrote {out}: {len(palette)} colours from {src}.")
    print("Load in Krita: Palette Docker > Import > universe-palette.gpl. "
          "Load in GIMP: Palettes > Import Palette.")


if __name__ == "__main__":
    main()
