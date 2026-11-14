# COLOUR-MODEL SHEET — the per-character / per-prop colour spec (shiage)

**Studio model:** Colouring department (色彩部) — colour design (色彩設計),
per-cut colour specification (色指定), cel painting (仕上げ), colour inspection
(色検査). Digital since the 1990s. (STUDIO-STRUCTURE.md §3.1; FREE-TOOLS.md §4.)

## What a colour model is

A colour model is created for accurate colour-referencing during production,
when painting characters and props. It can be an OpenToonz drawing, a scanned
image, or an image from third-party software; the colour-model palette defines
the styles/colours for painting animation levels. Palette styles are "linked"
to lines/filled areas by indexes; editing a style updates all lines/areas
using it, so colours can be changed/calibrated after painting without
correcting line by line. (FREE-TOOLS.md §4.1, from the OpenToonz production
workflow docs.)

## What lives in the cut's 00-pre/ folder

For every character and prop in the cut:

1. **Colour-model image** — the reference drawing/painting of the character or
   prop in its approved colours (from the settei / locked sheet).
2. **Palette file** — the indexed palette for that character/prop
   (OpenToonz/Tahoma2D `.tpl` when the cut lives there; the universe master
   palette `universe-palette.gpl` in this folder is the colour-KEY half — the
   swatch list the painter picks from, loadable in Krita/GIMP).
3. **Written spec** — this sheet, filled in per character/prop:

| Item | Value |
|---|---|
| Character / prop | |
| Colour-model image | (path) |
| Palette file | (path) |
| Skin | (hex + name + where it appears) |
| Hair | (hex + name) |
| Eyes | (hex + name) |
| Outfit — main | (hex + name per piece) |
| Outfit — accents | (hex + name) |
| Line colour | (hex — the ink colour for this character) |
| Shadow colour | (hex — the one hard shadow shape colour) |
| Notes | (e.g. "skin held — never lightened", "bleached dread tips canon") |

## The universe keys (already measured — use them, do not re-derive)

- **Sailor Moon pink (universe colour-language key): #FA00A7** (RGB 250, 0, 167).
- **Diary pink (Dream Girl logo pink): #FD62A3** — proven swappable for the
  Sailor Moon background key (38.8% of pixels, scene unbroken).
- **Universe master palette (24 colours):** `universe-palette.gpl` in this
  folder — generated from `color-keys.json` by `export_palette_gpl.py`.
  #1 #F4EAEC pale paper pink-white (32/34 posters), #2 #060507 near-black
  (27/34), #3 #191C24 dark slate. The light/dark split — pastel pink vs
  near-black, saturated character accents — is the universe's colour language.

## Honest limits

- A Krita/GIMP palette is a swatch list, not an indexed style system —
  changing a swatch does NOT recolour painted pixels (Krita has no indexed
  colour mode). For shiage recolouring across hundreds of cels, use the
  OpenToonz/Tahoma2D indexed palettes (§4.1) — one style change repaints
  every frame using it.
- No dedicated free per-cut colour-spec app was verified (FREE-TOOLS.md §4.4).
  The working method is this sheet + the colour-model image + the palette
  file. Do not go looking for a dedicated app before trying that.
- The indexed-palette workflow waits on the Tahoma2D install (same gate as
  the live X-sheet — studio finisher lane owns the libturbojpeg fix).
