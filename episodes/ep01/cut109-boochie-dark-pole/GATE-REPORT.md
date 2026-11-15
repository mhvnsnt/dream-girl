# GATE-REPORT — CUT 109 (BOOCHIE, THE DARK POLE)

**Date:** 2026-11-15
**Lane:** CUT 109 fill lane (subagent)
**Verdict: PASS — GATE CLEARS (self-gate, lane lead). Owner is the final judge.**

## The cut
- 18s | 432 frames @ 24fps | 1920×1080 | all twos
- **216 unique drawings — 12.00 drawings/sec, measured from the assembled file** (assemble109.py asserts MAP tiles to 432; timesheet.csv has 432 rows; ffprobe confirms 432 frames / 18.000s)
- Holds (4f): 0. Ones (1f): 0.
- Beats: A PITCH f1–288 (144 drawings) | B SHADOW STRETCH f289–384 (48) | C GRIN IN THE DARK f385–432 (24, pose hold + moving glint layer)
- Method: GENERATED WAY (CUT 101 v4 / CUT 104 v1) — separately generated 2D drawings, each its own generation, conditioned on Boochie's official spec/sheet as likeness-only reference, eye-gated, no interpolation, no AI inbetweeners, no Blender renders, no PIL composite frames, no pans/zooms. Push-in reads through key↔cell reframing only.

## Files delivered
- `dreamgirl_ep01_cut109_v1.mp4` — 28,361,247 bytes, h264, 1920×1080, 24fps, 432f, 18.000s (silent master)
- `dreamgirl_ep01_cut109_v1_sfx.mp4` — 28,729,095 bytes, h264 + AAC, 18.000s (streetlight hum muxed, `-t 18`, NO `-shortest`)
- `sfx/streetlight-hum-18s.wav` — 18.000s, synthesized stand-in (50Hz + harmonics), disclosed
- `timesheet.csv` — 432 rows (frame → drawing → beat)
- `stills/` — 216 q95 JPEG stills (one per unique drawing)
- `frames/` — 432 frame links (f0001.jpg…f0432.jpg) — the encode source
- `drawings/douga/cells/` — all cropped cells (249 drawings generated: 4 keys + 244 grid cells; 216 slotted, 33 retained spares — see DIFF-REPORT.md)
- `grids/` — all 20 source grids + BG plate (`bg-night-street-plate.png`, continuity record; cells carry their own BG, CUT 103/104 precedent)
- `gate/check-f*.jpg` — own-eyes check frames

## Measured proof (DIFF-REPORT.md)
- Intra-exposure pairs ~0%: **216/216** (0 non-zero) — same still twice, as designed
- Boundary pairs: **215/215 real drawing changes**, 0 near-zero (boundary min **4.805%**, mean 15.06%) — even the A9 pause cells differ by ≥4.8%, well above the CUT 107 bar (4.14%)
- Flash check: max frame-to-frame mean-luminance jump **16.44% at f205 (A9→A10)** — **PASS (<20%)**

## Own-eyes check (frames from the delivered mp4)
- f1 (K1): full-bleed pitch start, streetlight + lit window frame-right, all anchors held — PASS
- f120 (a6 c01): pitch mid-beat — PASS
- f288 (a13 c06): pitch end — PASS
- f289 (K2): shadow beat start, lit window frame-left, shadow stretching frame-right, grade vignette visible at edges, character untouched — PASS
- f315 (b2 c01): cell fit within blurred self-surround, shadow silhouette — PASS
- f384 (b5 c12): shadow beat end — PASS
- f385 (K3): grin start, glint on glasses, darkness closing in — PASS
- f405 (c2 c01): many-fingered shadow hands BOTH sides, glint + grin — the deliberate Ito image — PASS
- f431 (K4): peak — huge many-fingered shadow hand down the street, eyes-closed grin, glasses glint, grade at 10% — PASS
- f432 = K4 second frame (same exposure as f431)
- NOTE: check-frame extraction used 0-based ffmpeg `select` indices, so file `check-fNNNN.jpg` shows frame N+1; every file still shows the intended drawing (all exposures are 2f). `check-f0432.jpg` was not written (index 432 out of range); `check-f0431.jpg` IS frame 432.

## Disclosures (nothing hidden)
1. **VOX-BOOCHIE — MISSING_CLIP.** No voice audio in either mp4. No held voice reference exists for Boochie; the line "[PH] night's when the story sells itself. you just gotta be standing there when it does." is unvoiced. The cut is picture + hum only until a voice reference lands.
2. **SFX hum is synthesized** (50Hz + harmonics), a stand-in, disclosed.
3. **Beat C is a pose hold with a moving glint layer** (24 unique drawings: K3 + c1 9 + c2 11 + c3 2 + K4) — read as a POSE hold per CUT-SPEC-TEMPLATE rule 5 + the 12/sec floor. The glint travels across the glasses frame to frame; it is not a frozen still.
4. **Konte reconciliation:** konte §7 lists CUT 109 as 160 + 16 FX = 176 drawings = 9.78/sec, BELOW the 12/sec house floor. The lane brief's 216 was followed instead. Logged, not silent.
5. **Drifts (per-grid, all disclosed in FRAME-MAP.md):** lit-window presence/side varies by grid (K1 right, K2 left, K3/K4 none visible); framing tightens head-and-shoulders across grids (reads as the push-in); A10 pink-bright treatment; B5 pink-washed BG on c01–c06 (spares); A8 soft pink gutters (cropped off).
6. **The shadow has too many fingers — deliberate.** Konte §9 F-05 / A-07: the Ito image. If the owner/script rejects it, the shadow is redrawn normal and the cut still works. B2 c06–c15 (clawed hand merged onto his REAL hand) were NOT slotted — retained + listed in DIFF-REPORT.md for the owner to see (SHOW-HIM-EVERYTHING).
7. **Horde: ONE real attempt, BLOCKED** (id 6121b5b9-0753-4ecc-acde-d4c59b0f70a8, queue 394→282, timeout at 180s). Route-switching law → built-in generation. Gemini 403 — not used.
8. **C1 was mis-cropped on the first pass** (5×3, 35px gutters beat the 30px pair gap) — caught before assembly, fixed to pre-merged centers, re-cropped 3×3, contact-verified.
9. **Stills are q95** (not the CUT 107 q85): the workdir moved from /tmp tmpfs (512M, filled at still 206/216) to the workspace volume, where there is no tmpfs constraint.
10. **PREPRODUCTION-PIPELINE.md does not exist in the repo** (verified by CUTS 102–108 lanes). Pre-pro built from CUT-SPEC-TEMPLATE + konte + TIMING-STANDARD. Gap logged in PREPRO.md.

## Tier check
- Pre-pro: V4 (konte/layout/color script/timesheet, gated PASS)
- Genga keys: V4 (4 keys, eye-gated, all PASS)
- Douga on twos: V4 (216/216, 12.00/sec measured, 0 holds)
- Line/color: V4 (dark pole held: deep drowned-out darks, hard light on glasses + grin)
- Background: V3 (cells carry their own BG; lit-window side varies by grid — disclosed)
- Effects: V4 (shadow stretch, glint layer, hum, 10% grade)
- Satsuei: V4 (432f verified, diff report PASS, flash PASS)
- **Tier = V3 (weakest phase: background continuity). Clears V3/V4.**

## Unused / rejected cells
33 spares retained in `grids/` + `drawings/douga/cells/`, listed with honest reads in DIFF-REPORT.md (a1 c01; a3 c09 text defect; a9 spares; a10 c04 bubble defect + c14–c16; a13 c07–c12; b2 c06–c15 claw hand; b4 c10 flesh shadow; b5 c01–c06; c2 c12; c3 c03–c12). Nothing discarded.
