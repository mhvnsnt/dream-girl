# GATE REPORT — BOOCHIE SWORD v2-FIXED (48fps)

Clip: proof/boochie-sword-v2-fixed-48fps.mp4 — 462f / 9.625s / 1280x1280 / 48fps /
27,225,117 B / sha256 f3ed6532958477fe1dd84bb66923390729d01241241b9c9e28f275c6ae7dfc4d.

## Verdict: PASS — GATE 15/15

The clip meets every gate item. It is the v2 cut with the face flicker fixed:
the same swing the owner liked, faces held long enough to read, logo spinning
slower clockwise and landing upright. By the tier system it is V2 (45.1 dps is
over the 42 bar, but the old v2 cells' faces still micro-vary inside runs —
the weakest phase is the old drawings, not the new ones).

## Mechanical gate (gate_v2fixed.py — ALL CHECKS PASS)
1. ffprobe: 462f, 48fps, 1280x1280, 9.625s. PASS.
2. Unique drawings from source files (byte hashes): 434 (155 v2 + 135 F + 144
   DVF). Clip dps 45.1, body dps 47.3 — both over the 42 bar. PASS.
3. DVF-001 landing hold f271–294: 24 frames, one perceptual hash. PASS.
4. Face runs: all seven exactly 42f (f1–42, f43–84, f85–126, f295–336,
   f337–378, f379–420, f421–462). Divider f127–294 = 144f spin + 24f hold. PASS.
5. Clip-hash collisions explained, none a dead hold: [151,152] DVF 2.5° step
   below the coarse hash's resolution; [403,404], [424,425], [427,428] are
   v2's own honest holds (M-131, M-147, M-150 byte-identical to predecessor).
   The 4th honest hold (M-154) did not collide in the clip hash because of
   compression noise, but the source-file check confirms it. PASS.

## Own-eyes gate (20 frames read from the assembled clip)
- Divider spin: DVF-001 0° upright, DVF-037 90° (ears right), DVF-073 180°
  (upside-down), DVF-109 270° (ears left) — true monotonic clockwise, no
  tumbling, no seams. PASS.
- Logo lands upright at f127 and f294, holds 24f. PASS.
- Every run change reads as a real expression change (focused→fierce,
  fierce→grin, grin→scheming). PASS.
- Grin flicker gone: the 2 wrong-expression wind-up cells replaced, the 1f
  opening smile folded into the focused run. PASS.
- Broken split cells fixed: the three replacements read as clean front-facing
  hand-on-hilt drawings matching the hero cell. PASS.
- Hair tight compact in every frame checked. PASS.
- Final close-up (f460–462): clean after the split-strip fix. PASS.

## Notes (recorded, not hidden)
1. f10→f11 framing pop: the first new cell opens as a medium shot after the
   old cell's close-up. The old cells' own framing language — the expression
   holds, the framing jumps. Same family of jump v2 already has throughout.
2. The first fierce cell of Beat B opens with a slight smile for 1 frame
   (the old spin-start cell) before the run goes fierce. The new portion is
   locked fierce.
3. HONEST LIMIT: the old v2 cells' faces still micro-vary inside runs (head
   jumps). The new drawings anchor each run; the old portion is not
   pixel-identical the way a fully rebuilt cut would be. A pixel-locked face
   is a rebuild, not a fix.
4. Two assembly failures on the way here, both fixed and recorded:
   (a) first assembly died on disk quota writing PNG frames — cleared the
   regenerable v3 frame intermediates and switched the assembler to JPEG
   frames; (b) the frame-cache OOM-killed the second run (438 unique
   1280×1280 frames ≈ 2.1GB) — the assembler now streams without caching.
5. The grid-split strip in the first assembly (white band + next-row sliver
   at the bottom of the last 3 frames) was a split defect in the source
   cells, found by the own-eyes gate, cropped out of the three cells at
   their panel border, and the clip re-assembled and re-gated.

## Gate frames
proof/v2fixed-gate/ — the 20 frames read for this gate (f010, f011, f042,
f043, f084, f085, f115, f116, f126, f127, f294, f295, f336, f337, f378, f379,
f420, f421, f441, f462), plus divider checks DVF-001/037/073/109.

## Staging
Branch cuts/boochie-sword-v2-fixed. NO merge, no PR. v1 stays the approved
version on main; v3 stays as-is. This makes TWO sword cuts for the owner to
judge.
