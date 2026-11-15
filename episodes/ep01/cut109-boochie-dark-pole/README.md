# CUT 109 — BOOCHIE, THE DARK POLE

**EP01 · 18s · 432f @ 24fps · 1920×1080 · all twos · FIRST DARK-POLE CUT**

Night. Boochie under a streetlight, dragon-pattern jacket catching the light, pitching the same scheme as CUT 104 — but now the lighting is the DARK POLE: Tokyo Ghoul / Psycho-Pass-style 2D darkness, colours swallowed by shadow, hard dramatic light on his glasses and grin. The street behind him goes black except a single lit window. His shadow stretches long and wrong — **too many fingers, a deliberate Junji Ito drawing choice** (konte §9 F-05 / A-07), not a mistake.

## Watch
- `dreamgirl_ep01_cut109_v1.mp4` — silent master (18.000s)
- `dreamgirl_ep01_cut109_v1_sfx.mp4` — with streetlight hum (synthesized stand-in)

## The numbers
- **216 unique drawings — 12.00 drawings/sec (measured from the assembled file)**
- 0 holds, 0 ones
- Diff: intra 216/216 ~0%, boundary 215/215 real changes (min 4.805%), flash 16.44% PASS

## Beats
- **A PITCH f1–288** — fast schemer mouth shapes
- **B SHADOW STRETCH f289–384** — the shadow stretches (twos)
- **C GRIN IN THE DARK f385–432** — pose hold + moving glint layer across the glasses

## Status
- **GATE: PASS** (self-gate, lane lead — owner is the final judge). See GATE-REPORT.md.
- **VOX-BOOCHIE: MISSING_CLIP** — no voice reference exists; the line ("night's when the story sells itself. you just gotta be standing there when it does.") is unvoiced until a voice reference lands.
- SFX hum is synthesized (stand-in, disclosed).

## Files
- `PREPRO.md` — pre-pro pack (konte/layout/color script/timesheet)
- `FRAME-MAP.md` — full slot map + per-grid verdicts
- `GATE-REPORT.md`, `DIFF-REPORT.md`, `NOTES.md`, `PROVENANCE.md`
- `timesheet.csv` — 432 rows (frame → drawing → beat)
- `stills/` — 216 q95 stills, one per unique drawing
- `grids/` — all 20 source grids + BG plate (unused cells retained — SHOW-HIM-EVERYTHING)
- `drawings/douga/cells/` — all cropped cells
- `keys/` — K1–K4
- `sfx/streetlight-hum-18s.wav`
- `gate/check-f*.jpg` — own-eyes check frames from the delivered mp4
- `crop109.py`, `assemble109.py`, `diff_report109.py`, `make_hum.py` — pipeline scripts
