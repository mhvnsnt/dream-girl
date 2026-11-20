# TupiTube Desk — Beginner 2D Animation

**Version:** 0.2.22 (stable, 2020-08-15) · **Licence:** GPL-2.0-or-later
(free, open source)
**Upstream:** https://www.tupitube.com/ · https://github.com/xtingray/tupitube.desk
**Status in this repo:** DOC-ONLY — no binary landed. See below for why.

## Why doc-only (honest gap)

- The GitHub repo `xtingray/tupitube.desk` publishes NO releases (404 on
  the releases API) — there is no direct binary to pull from GitHub.
- The official download page (http://maefloresta.com/portal/downloads.php)
  is FORM-GATED: it asks the visitor to fill a form before downloading.
  No direct Linux installer URL is published.
- Queued as a low-priority item in `BROWSER-QUEUE.md`: only attempt if
  cheap, and if the form is the only route, record that and close it.
  TupiTube is beginner-grade and 2020-stale; it is a nice-to-have, not a
  gap-closer.

## What it is

Free and open-source 2D animation software (C++/Qt) from the Colombian
startup Mae Floresta, aimed at children, teenagers and beginners. Vector +
raster drawing, frame-by-frame animation, tweening (colour, position),
built-in effects library, storyboards, export to OGG/AVI/MPEG/SWF and PNG /
JPEG / SVG image sequences. Desktop edition (TupiTube Desk) for Windows,
macOS and Linux; a separate mobile app exists for Android.

## Harmony comparison

| Harmony does | TupiTube covers | Gap |
|---|---|---|
| Frame-by-frame drawing (vector + raster) | Basic vector/raster drawing, onion skin, tweens | No rigging, no deformers, no node compositing |
| X-sheet / timeline | Simple timeline, scenes | No X-sheet depth, no camera/multiplane |
| Stability / maintenance | **Stale since 2020** (0.2.22) | Prefer Pencil2D (landed, 0.7.2, 2026) for beginners |

**Verdict:** beginner seat only, superseded in this stack by Pencil2D
0.7.2 (already landed on `production-stack-free-20261120`). Doc kept so
the option is on record; no binary chase warranted.

## Licence

GPL-2.0-or-later. Repo integration is legal — document the version pin on
upgrade. Licence never gated the pull; the pull is blocked only on the
form-gated download.
