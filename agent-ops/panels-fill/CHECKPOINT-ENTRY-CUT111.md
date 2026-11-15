# CUT 111 — CHECKPOINT ENTRY (P-032, Ozzie, The Poster Moves)

**Status: DONE — gated + pushed, NO MERGE. Owner approval NOT YET.**
Branch `cuts/panels-fill`, HEAD `3ec47b3` (main commit `d43f81b` + SHA256SUMS fix `3ec47b3`).
Workdir: `~/workspace/_cut111-fill-20261115/` (CHECKPOINT.md, PREPRO.md, GATE-REPORT.md, DIFF-REPORT.md, FRAME-MAP.md, framemap.py, timesheet.csv).
Repo path: `episodes/ep01/cut111-ozzie-poster/` (376 files, 153 MB).

## Measured (from files)
- 250 unique drawings / 20.0s = **12.50 unique/sec** (floor 12.00). 480f, 1920x1080, 24fps.
- Beats: A walk f001–192 (96, twos) · B notice f193–288 (47 unique, twos) · C double-take f289–312 (24, ONES) · D grin f313–480 (83 unique, twos).
- Holds: 2 (f217 b1-r3c3 4f; f387 d3-r4c3 4f).
- Boundary diff mean 8.38% (CUT 110 R1: 14.34%), max 33.56% at f289 (deliberate snap cut).
- 15 pairs >20%, all grid-boundary reframes. Flash PASS (true A-B-A test; zero strobe triples).
- Audio: silence 0–8s, rustle 8–9s (RMS 0.0233, peak 0.175), silence after. Silent version video-only.

## Files (verified by API read-back on the branch)
- `dreamgirl_ep01_cut111_v1.mp4` (SFX) — 17,570,844 B, sha256 8de27fc8e5852d01b0799bf76c7e6fb19cb2152b82e0469fe7652927bd70e88f, blob 920cee17.
- `dreamgirl_ep01_cut111_v1_silent.mp4` — 17,539,624 B, sha256 d1cbccb65a4ec177314eefc20a6bea646e127d8d9fd1850ecef00c7a3fb17d47. NOT on the branch (repo .gitignore:46 `*_silent.mp4`); lives in the workdir + coordinator worktree; hash in GATE-REPORT.md.
- `assembly/rustle-f193-216.wav` — 3,840,044 B, sha256 b4f17f01b0e8538218db36342f0346f92945e4f08a0fba1f5eb092121b316d8b.
- SHA256SUMS (root + assembly/) both verify with `sha256sum -c`.

## Gate: PASS, self-grade V3. Weakest phase: SOUND (VOX-OZZIE missing).
- Keys K2-r2 f193, K3-r2 f289 (money shot), K4-r2 f313. A1-r1c1 = f001 (K1 slot).
- Poster face locked with eyes in every key/grid; eye shift f215–216 (forward through f214, locked on him from f217).
- Own-eyes: walk/notice/snap/grin all read; no text on posters; canon held (deep-brown skin, durag, piercings, chain, black tee, cargo pants).

## Disclosed defects / carry-overs
1. f067 (A5-r3c4, 2f): background briefly a DOORWAY/street, not the wall.
2. f479 (last frame): poster half out of frame at the right edge.
3. Poster face angle: FRONT in K2/K3/B/C; PROFILE in K4/D (beat-boundary change; eyes on him in all).
4. Portrait cells pillarboxed on black (fit-in-1080, panels-fill method).
5. 15 grid-boundary reframes 20–34% (method, not strobe).
6. VOX-OZZIE MISSING_CLIP — line NOT in the audio. No Ozzie voice reference exists.
7. Rustle SFX is a SYNTHESIZED stand-in.
8. A5 durag-tail cells (r1c4, r2c3) excluded as spares.
9. BG plate REFERENCE ONLY (wrong poster face), NOT composited.
10. K1 key request refused (integrity_check_failed), NOT re-issued in any form; f001 = A1-c01 (CUT 105 K4 precedent).
11. Horde attempt 1 timed out (job 1a24b733, never executed) — not chased, not re-issued.
12. Keys K2/K3/K4 v1 (no-face poster) retained in keys/, never slotted.

## Method notes (for the next lane)
- Crop: even division, 12px inset (gutter-blackness detection FAILED on 9 grids — Ozzie's black clothing makes false gutter bands; A8 is 3x3=9, not 12).
- Assembly: fit-within-1080 on black, 480-frame symlink sequence, ffmpeg libx264 CRF 18, -vsync cfr -r 24.
- Flash check: use the TRUE A-B-A test (diff_check.py) — the luminance-sign detector false-positives on beat-boundary reframing clusters.
- Sparse checkout: this worktree is sparse — new cut dirs need `git sparse-checkout add <path>` before `git add`.
- `*_silent.mp4` is gitignored — do not force-add it; the SFX mp4 is the deliverable.
- Next in episode order: CUT 112 (P-033 The Phone Screen — Act 1 button, 20s | 480f).
