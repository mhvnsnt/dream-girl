# Arttista — free-equivalents sweep, 2026-11-20

## Verdict
VERIFIED REAL, but BROWSER-GATED and NOT free/open-source — download
not pulled in this lane. Queued for the browser lane (see
`../../BROWSER-QUEUE.md` in the workdir).

## Facts (verified via live page fetch, 2026-11-20)
- Page: https://arttista.itch.io/arttista (author: Helmuth Schmitz)
- Site: https://www.arttista.com.br
- Edition on itch: **"Arttista Evaluation Edition"**. Commercial
  licences sold via Steam and the Microsoft Store; "Purchase Once, Use
  Forever — no subscription."
- The author states (itch community post) the itch demo is **fully
  functional with no time limit** — the sentence is cut off in the
  fetched text ("There are no time limits, disa…"), so the exact
  evaluation limits are UNVERIFIED. Do not claim it is unlimited until
  the browser lane reads the full page / tries the download.
- Platforms: Windows, macOS, **Linux** (author develops on Linux; the
  Linux build is a first-class build per his devlog, not a port).
- Features: vector drawing with a hand-drawn look, custom brushes/pens,
  frame-by-frame + keyframe animation, **bone-based rigs + IK**,
  reusable shapes/assets, spritesheet export.
- Export: PNG/JPEG images; PNG sequences, AVI (Raw/MJPEG), spritesheets.
  Import: JPEG/PNG images, ART + SVG vectors.

## Why not pulled
- itch.io download files sit behind itch download buttons. `curl` to
  itch.io from this VM returns a 0-byte body (attempted 2026-11-20).
  No direct file URL is exposed in the page text. Needs the live browser.
- Licence is proprietary (evaluation edition + paid commercial licence).
  Licence never gates — logged honestly here — but it means Arttista is
  NOT a free-stack member; it is a paid tool with a free evaluation tier.

## Stage it serves
Vector illustration + 2D rigged animation (the Moho-adjacent slot:
bones/IK + spritesheet export for games). If the evaluation edition
proves fully usable, it is a candidate for vector/rig side-work —
alongside Synfig (docs-only, in stack) and Rigby2D (pulled this sweep).

## Honest limits
- Proprietary; evaluation limits unverified. Not open-source.
- Single author (C++, developed over many years).
- Grease Pencil stays the rig/animation core.

## Browser-verified — 2026-11-20
- Evaluation Edition v2.7.2, updated 2026-10-26. Files: Windows "Arttista Offline Installer.exe" 275 MB, Linux arttista_2.7.2.deb 189 MB, macOS pkg 696 MB.
- EVALUATION TERMS: no limits published anywhere checked — full itch description, latest devlog ("How Arttista Became My Creative Platform on Linux", 2026-09-10), Steam page ($34.99, app 1578190). No time limit, watermark, or feature restriction stated. Only wording: download-section heading "Arttista Evaluation Edition" + "Commercial licenses: Steam, Microsoft Store".
- NOTE: arttista.com (linked from the itch page) is an unrelated model-train figurine shop in Newark, DE — not the software's site.
- Linux .deb NOT yet on the release as of 2026-11-20 11:52 EST: browser transfer cannot confirm the 189 MB download (3 rounds); curl 429-blocked 11:18–11:51 EST; direct URL https://arttista.itch.io/arttista/download/19179272 (upload_id 19179272) redirects to the project page in plain navigation. Page loads intermittently (HTTP 200 at 16:39 UTC) — retry later when the 429 clears.
