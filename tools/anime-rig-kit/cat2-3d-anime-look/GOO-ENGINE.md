# Goo Engine — record only (NO binary downloaded, NO clone made)

**Status:** RECORD ONLY. Source is free (GPL); pre-built binaries are Patreon-gated.
No purchase, no subscription, no download of binaries was made for this pull-in.

## Identity

- **What:** A custom build of Blender by DillonGoo Studios, tuned for NPR / 3D-anime
  rendering. Renders with its own engine built on **EEVEE Legacy**; **Cycles is NOT
  included** (per the official features page, checked 2026-11-14).
- **Repo:** https://github.com/dillongoostudios/goo-engine
- **Features page:** https://www.dillongoostudios.com/gooengine-features
- **Licence:** GPL-3.0 — Blender fork. Repo README: "Blender as a whole is licensed
  under the GNU General Public License, Version 3." (CG Channel's 2023 write-up
  likewise confirms the source is GPL.)
- **Default branch:** `goo-engine-main`
- **Repo last updated:** 2026-11-14 (per GitHub API, checked 2026-11-14)

## Current Blender base version

- Official features page (crawled 2026-11-14): **"The current build is based on
  Blender 4.4**, so it also includes all native Blender 4.4 features."
- Branches (GitHub API, 2026-11-14):
  - `blender-v4.5-release` — last commit 2026-05-18 (`6dc0b208d1`)
  - `goo-engine-v4.4-release` — last commit 2026-09-14 (`d281a65ebe`)
  - also `goo-engine-v4.3-release`, `goo-engine-v4.2-release`, `goo-engine-v4.1-release`,
    `goo-engine-v4.0-release`, `goo-engine-v3.6-release`, `goo-blender-stable`, `master`
- So the newest branch tracks Blender 4.5, but the studio's own "current build"
  statement still says 4.4. Treat 4.4 as the shipped base; 4.5 branch exists but
  is not what the features page advertises.

## What it adds over stock Blender

From the official features page (`dillongoostudios.com/gooengine-features`) and the
repo README:

- **Shader Info node** — the biggest addition for toon shading. Splits EEVEE lighting
  into separate outputs: **Diffuse Shading, Cast Shadows, Self Shadows, Ambient
  Lighting**, plus a **Half-lambert factor** (added in 4.1.1). Stock Eevee's
  Shader-to-RGB cannot separate cast shadows from self shadows; this node can.
- **Light Groups** — per-light shading control (Blender has since added Light Linking
  to EEVEE Next; Goo helped bring it in).
- **Set Depth node**, **Light Info node** (per-light colour/power/direction in the
  shader), **Screenspace Info node**, **Curvature node**.
- **Procedural textures:** SDF nodes, Hex Grid Texture, Water Ripples, Twirl,
  **OKLab Color Ramp**.
- **Grease Pencil 3.0** — Goo's Grease Pencil features ported to GP 3.0.
- Original release also added: alpha blending in the Holdout shader (semi-transparent
  objects), F-Curve isolation in the Graph Editor, viewport line-width control.
- Every Goo node lives in its own **Goo Engine** section of the shader Add menu.

## Build from source (notes, NOT executed)

- Same build requirements as Blender itself:
  https://developer.blender.org/docs/handbook/building_blender/
- Clone one branch only, shallow, to keep it small (a full Blender source tree with
  submodules is multi-GB — do NOT clone the whole fork casually):
  `git clone --depth 1 --branch goo-engine-v4.4-release https://github.com/dillongoostudios/goo-engine.git`
  (or `--branch blender-v4.5-release` for the newest branch).
- Then follow Blender's standard `make update` / `make` build flow.
- No build was attempted on this VM (no Blender binary here, RAM is tight).

## Patreon binary note

- Pre-built binaries (Windows/macOS) are available ONLY via DillonGoo Studios'
  Patreon: https://www.patreon.com/dillongoo
- CG Channel (2023) reported the tier at **£4.50/month** — that price is old;
  verify the current tier on Patreon before quoting it. **No subscription was
  bought and no binary was downloaded for this pull-in.**

## Why it matters for Dream Girl (3D rigs that must look 2D)

- The Shader Info node is the one thing stock Blender cannot do: separate **cast
  shadows** (e.g. hair shadow on the face) from **self shadows** (terminator band)
  so each gets its own anime band/tint. That is exactly the Quezada Stand
  light-body look and the Tammy face-shadow look.
- Light Groups let key / fill / rim lights be shaded independently per character —
  useful when Quezada's blue+red spectral bodies share a scene with Tammy's
  diary-pink palette.
- **Heads-up — Blender 5.3 is catching up:** Blender 5.3 (released 2026-11-10)
  lands native NPR nodes from the Goo/NPR-prototype collaboration (Light Info,
  Light Evaluation, Shadow Raycast, Light Accumulation — see 80.lv, 2026-08-24).
  Before committing a lane to the Goo fork, test whether stock Blender 5.3's new
  nodes already cover the Shader Info use case; the fork costs a whole Blender
  build to maintain.

## Verification (2026-11-14)

- Repo exists, GPL, updated 2026-11-14; README fetched from
  `goo-engine-main` (2,449 bytes).
- Features page fetched (322,185 bytes HTML) — "based on Blender 4.4" confirmed.
- Branch commit dates via GitHub API (see above).
- No binary, no clone, no payment. Record only, per brief.
