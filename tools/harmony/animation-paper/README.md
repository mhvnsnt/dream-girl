# Animation Paper — Pencil-Test / Rough Hand-Drawn Animation

**Version:** v5.0 Beta 3 (latest) · **Licence:** proprietary, FREE while in beta
**Upstream:** https://animationpaper.com/
**Status in this repo:** DOC-ONLY — no binary landed. See below for why, and
`BROWSER-QUEUE.md` in the lane workdir for the follow-up.

## Why doc-only (honest gap)

Animation Paper v5.0 Beta 3 is offered free for Linux x86_64 and ARM64 on
https://animationpaper.com/download/ ("Enjoy this beta-release of
Animation Paper for free!"). But the download page exposes NO direct download
link in fetched text (JS buttons), and no direct Linux file URL was found by
web search. A live-browser click-through is needed to capture the file URL —
queued in `BROWSER-QUEUE.md` for the parent/browser lane. This is a
fetch limitation, not a failure of the site.

Licence note (honest): the beta is free now; SourceForge lists a $79
one-time price for the eventual full version, while the site says there will
be one complete version with no separate pro licence. Long-term pricing is
unclear — log it, don't assume. Not open source.

## What it is

Hand-drawn 2D animation software for Windows, macOS and Linux, built around
fast drawing, flipping, a light table and an X-sheet. The pencil-test
purist's tool: super-responsive drawing, real-time smooth rotation/zoom,
light table (onion skinning, advanced and customisable), timing and reuse,
sound wave display. Exports MP4, ProRes MOV, GIF and PNG or OpenEXR frame
stacks with X-sheet data. Colour layers, paint and fill are NOT in the beta
(planned for 5.1/5.2). Requires 64-bit, 4 GB RAM or more, GPU recommended,
drawing tablet/pen recommended.

## Harmony comparison

| Harmony does | Animation Paper covers | Gap |
|---|---|---|
| Frame-by-frame hand drawing | Best-in-class rough/keys/line-test drawing + flipping | No rigging, no tweening, no compositing |
| X-sheet / timing | Native X-sheet, light table, timing + reuse | — |
| Colour / paint / fill | NOT YET (5.1/5.2 planned) | Clean-up/colour stays in Tahoma2D / Krita |
| Camera, multiplane | No | Tahoma2D covers camera |

**Verdict:** the best free pencil-test seat for roughs, keys and line tests
— keep for the rough stage, polish in Tahoma2D. Land the binary when the
browser lane captures the URL.

## Licence

Proprietary, free while in beta. Licence never gated the pull — the pull is
blocked only on the missing direct URL, not on licence.
