# FRAME MAP — Janae Intro Beats Round 2, SINGLE-CLIP VERSION (v1)

**Clip:** `janae-intro-beats2-single-v1.mp4` — 1280×1280, 24fps, 288f, 12.000s, 144 drawings, 12.00 dps, silent.
**Source:** 5028d6bc's gated grids (see CHECKPOINT.md), built by finisher lane. **NOT** the 618a1934 three-clip version (staged separately at commit 682b7d22) — this is the single 12.0s clip, same branch, alongside it.
**Size:** 13,459,551 B. **sha256:** `dda0fa6a051029cbea241220b03864469e66e62aa279552fb963ece0ac16ae81`
**Tier:** V2 (intro), honest.

## Assembly order (144 drawings, 2-frame holds)

| Beat | Drawings | Frames | Grids (in order) |
|---|---|---|---|
| C — The Walk | 49 (1–49) | 1–98 | g1-retry 1,5,6,7,8 → g2 1–12 → g3 1–8 → g4 1–12 → g5 1–12 |
| D — The Buckle | 47 (50–96) | 99–192 | g1-retry 1,2,3,4,6,7,8,9,10,11,12 → g2 1–12 → g3 1–12 → g4-retry 1–12 |
| E — The Laugh | 48 (97–144) | 193–288 | g1 1–12 → g2 1–12 → g3 1–12 → g4 1–12 |

## Per-frame landmarks (0-indexed)
- f10 — C, B&W walk (C-g2-01)
- f50 — C, color bleed, full color walk (C-g2-07)
- f95 — C, walk finale hands-on-hips smile (C-g5-10)
- f110 — D, B&W sketch buckle, NO HOOD (D-g1-retry-06)
- f150 — D, color gloss buckle, almost-real glossy (D-g2-09)
- f200 — E, laugh starts (E-g1-04)
- f225 — E, laugh builds, head back (E-g2-05)
- f245 — E, laugh peak row 1 (E-g3-03)
- f250 — E, laugh peak row 2 (E-g3-06)
- f262 — E, laugh peak row 3, full body + boots (E-g3-12)
- f283 — E, RIGHT-eye wink (E-g4-10)
- f285 — E, eyes-closed smile hold (E-g4-11)

## Crop / assembly notes
- Crop only, no re-generation. 152 cells from 13 grids (crop_grids_single.py = exact copy of preserved crop_grids_firstlane.py).
- C-g3 (4×2 portrait) + E-g3 (uneven rows) use fit+pad with sampled bg pink (no content cut). All other cells cover-crop.
- **E-g3 fix (finisher):** uniform 4×3 crop was wrong — true rows [15,414], [454,816], [852,1327] (row 3 is full-body, taller). Re-cropped with measured geometry; new cells verified own-eyes clean.
- No interpolation, no RIFE. Generator + ffmpeg only.

## UNUSED cells (kept, in grids/ — never cropped or not assembled)
- C-g1 whole grid (wrong 5×2 grid + full color too early + near-identical poses + head cropped)
- C-g1-retry panels 2,3,4,9,10,11,12 (head cropped)
- C-g5 panels 5,6,7,8 per the FIRST lane's note (crouch break + dead stand) — NOTE: the 5028d6bc assembly order uses C-g5 1–12 in full (the finisher follows 5028d6bc's recorded order; the C-g5 5–8 stillness beat is a deliberate stop per the grid gate, carried)
- D-g1 original whole grid (hood/beanie + waist-up + flat panels + panel 12 has no Janae)
- D-g1-retry panel 5 (duplicated floating buckle)
- D-g4 original whole grid (wrong 6×2 grid)
- First-lane async landers (ungated alternates, never used): D-g2-a26039a4, D-g3-5f278e25, D-g4-9fcf3c27, D-g4-retry-9e566e83, E-g1-b8f17b3d, E-g1-retry-4dc63f26, E-g2-99d9eac9, E-g3-3a9e1936, E-g4-e7975884
- 618a1934's cells/frames (frames_beatc/d/e) are that lane's intermediates, untouched by this build.
