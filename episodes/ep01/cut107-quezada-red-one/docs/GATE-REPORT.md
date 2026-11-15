# CUT 107 — GATE REPORT (QUEZADA, THE RED ONE)

**Verdict: PASS — TIER V3.** First full Stand manifestation in colour, assembled and measured.
Owner tier call (V3 vs V4) remains OPEN with the coordinator.

## Measured (from the assembled file, never guessed)
- File: `dreamgirl_ep01_cut107_v1.mp4` (+ `_sfx` mux) — 1920x1080, 24 fps, 528 frames,
  22.000 s (ffprobe-verified: nb_frames 528, duration 22.000000).
- Unique drawings: **265 / 528 exposures = 12.05 drawings/sec** (floor 12.0 — cleared by 0.05).
- Ones: 48 (flare f361–408, every frame a unique drawing). Holds: 43 (40 threes in Beat B
  per konte + 3 breath holds @4f in Beat C twos, disclosed).
- DIFF (intra-frame vs boundary-frame mean abs diff, 320x180 decode):
  intra max **0.0162%** (compression noise only), boundary min **4.1449%**, boundary mean
  11.27%, 0 of 264 boundaries below 1% — **FLASH PASS** (CUT 106 bar: intra max 0.040%,
  boundary min 2.014%). Every drawing boundary is a real change; no two drawings are
  near-duplicates.
- Audio: synthesized flare-swell (2.0 s, f361–408) + low harmonic shimmer (4.0 s, f409+),
  mixed to one AAC track (amix), `-t 22`, NO `-shortest`. VOX-QUEZADA ("…there you are.")
  is **MISSING_CLIP** — voice ref TBD, no audio claimed.

## Pipeline (no skipping)
Pre-pro pack (PREPRO.md, gated) → genga keys K1–K4 (eye-gated) → douga (twos, ones for the
flare, threes for the hold) → line/color (generated way, v1 sheet likeness-only reference)
→ background (rooftop golden-hour plate + per-panel skies) → effects (flare swell, shimmer,
spectral glow drawn as anatomy) → satsuei (fit-within-1080 over blurred self, JPEG stills,
ffmpeg image2 @24fps, crf 18).

## Method + routes
- GENERATED WAY (CUT 101 v4 / 103 v4 / 104 v1 / 105 v1 / 106 v1): separately generated 2D
  drawings, each its own generation, eye-gated. No interpolation, no AI inbetweeners
  (ToonCrafter/AnimeInbet/EISAI/RIFE banned), no Blender renders in the cut, no PIL
  composite frames, no stills with pans/zooms (push-in via per-grid reframing).
- Horde: ONE real attempt, BLOCKED (2026-11-14, id 31415915-81a4-478a-9ceb-f422c802b439,
  512x512, queue 345→240, timeout 120 s, no file). Route-switching law → built-in
  generation. Gemini 403 — never used.
- Batch 7 (B10/B11/C1/C2) failed on output_write_failed — disk quota wall (Errno 122, ~28G
  free). Those exact requests were NOT repeated; their beats were covered by fresh grids
  (B12, B13-r2, C3–C6, C4-r2, C5-r2) generated to /tmp, which the wall does not block.
  All work was staged in /tmp and is being moved into the workspace once the wall clears.

## Tier drags (why V3, not V4)
1. Side swap at B2→B3 (blue/red sides flip once) + B3 sky-composition reframing.
2. Framing jumps MS↔full-body inside the flare ones (C5/C6 full-body vs C3/C4-r2 MS).
3. Beat C twos: blue form reads as wisp/smoke in C7 cells; 3 breath holds @4f.
4. Beat D: red hand drops out for 8f (f505–506 + f515–520, blue-breath cells).
5. Finger glyphs are illegible marks on every hand (logged UNREADABLE — never invented).
6. K2 re-slotted (too solid for f121); C5 first read miscounted 12 panels, corrected to 8
   by pixel-level border scan.
7. Assembly deviation (transient only): stills rendered at JPEG q85 not q95 because /tmp
   tmpfs (512M) could not hold 265 q95 stills while the quota wall blocked the workspace.
   Stills are NOT staged; the mp4 is crf 18 either way. Re-render at q95 is one command
   (`python3 assemble107.py` in the workspace) if the coordinator wants it.

## Anchors held (own-eyes)
- Quezada light-skinned/pale in every slotted cell; bleached dread tips; septum ring;
  branch mark; full neck tattoo with eye symbol at throat; black gothic eye-print tee
  stays black (except the rejected tint cells, which are NOT slotted).
- Blue form frame-left / red form frame-right from B3 onward (sheet orientation).
- Both spectral forms drawn as BODIES (anatomy), not glow blobs. Red mirrors his point.
- P-026 rhyme lands: K4 + D1/D1-r2 three-hands CU closes the cut on the gesture.

## Check-frames (own-eyes, in `gate/`)
f001 (rise start, arms down), f120, f121 (coalesce start), f240, f361 (K3 flare start,
full-body wide), f384 (C4-r2 peak), f407 (C3 c07 red-form flash), f408, f409 (settle),
f481 (K4 three hands), f528 (close). All gate.

## Known gaps / disclosures
- VOX-QUEZADA missing (voice ref TBD). SFX are synthesized stand-ins, disclosed.
- NIGI/ARA Stand names come from the lane brief only — not found in BIBLE.md/CAST.md/konte.
- Konte internal conflict: hold f481–528 "on threes" vs P-026 "twos" — lane follows P-026
  (twos, 24 unique), disclosed.
- PREPRODUCTION-PIPELINE.md does not exist (verified by CUT 102–106 lanes); pre-pro built
  from CUT-SPEC-TEMPLATE + konte + TIMING-STANDARD.
- "CUT 101 v4" named in the brief does not exist on disk; latest is cut101-v3.
- Quezada s09 rig is OWNER-REJECTED; sheet stats ("AGE 24 | HEIGHT 182CM") void per Stats Law.
