# PD Toon Kit Lite — NOT DOWNLOADED (needs one browser click)

**Tool:** PD Toon Kit Lite v1.0.1 by Pixel Dreamer Studio — free one-click toon shader
for Blender (Anime Soft look + inverted-hull outline, keeps image textures/normal maps,
never edits original materials, Restore Original button).
**Source:** https://pixeldreamerstudio.itch.io/pd-toon-kit-lite
**File:** `PD_Toon_Kit_Lite_v1.0.1.zip`, 13 kB, uploaded 2026-11-04.
**Licence:** GPL-3.0-or-later. Free for personal and commercial projects.
**Blender:** 4.2+, EEVEE. Author states tested in Blender 4.5 LTS and 5.2 —
the only tool in this category explicitly tested on 5.2.

## Why it is not in this folder

itch.io serves the file behind a JS-driven $0 "purchase" flow. Three curl attempts
against itch's own `download_url` endpoint all returned the itch download *page*
HTML instead of the zip (the signed token URL is a download-page URL, not the file;
the real file fetch is triggered by JS on that page and sets no cookie curl can
carry). No account, no card, no payment is involved — it just needs a real browser
click. A parent/browser lane can get it in ~30 seconds:

1. Open https://pixeldreamerstudio.itch.io/pd-toon-kit-lite
2. Click **Download Now** → click **"No thanks, just take me to the downloads"**
   (do NOT enter an email or pay — the $2.00 shown is a suggested tip, min price $0)
3. Click **Download** next to `PD_Toon_Kit_Lite_v1.0.1.zip` (13 kB)
4. Save it here as `PD_Toon_Kit_Lite_v1.0.1.zip`

## Install (once downloaded)

Edit > Preferences > Get Extensions > ⋮ menu > Install from Disk > pick the zip.
Select objects, press Make Toon. Requires EEVEE (uses Shader to RGB).

## Paid sibling (NOT pulled)

PD Toon Kit (full) is $4.79 on the same itch page — 11 looks, rim/specular/shadow-tint
controls, outline colour, reusable "PD Toon BSDF" node group. Not downloaded, paid.
