# CUT 112 — P-033, Ozzie, The Phone Screen

20s | 480f | 24fps | 1920x1080. 240 unique drawings = 12.00/sec (floor 12.00).
GATE PASS, self-grade V3. Owner approval NOT YET.

Ozzie holds his phone on an evening street. The screen shows Tammy's post —
blue hair, off-shoulder knit, drawing tablet, caption "death sonata" — and the
like count ticks up, drawn, on twos (1,000 → ~1,153). The screen glow lights
his grin from below. Then a slow tilt up to his face (f289–432), and his face
in phone light, grin arriving and holding (f433–480). Act 1 button: the whole
town is looking at the same girl through the same screen.

## Files
- `dreamgirl_ep01_cut112_v1.mp4` — SFX version (phone blips f96–288, synthesized stand-in).
- `dreamgirl_ep01_cut112_v1_silent.mp4` — silent version.
- `GATE-REPORT.md` — verdict, measured numbers, own-eyes notes, disclosed defects.
- `DIFF-REPORT.md` — boundary / luminance / flash numbers.
- `FRAME-MAP.md` + `timesheet.csv` + `framemap.py` — the frame map (source of truth).
- `PREPRO.md` — pre-production decisions (konte, count mapping, stepped tilt, SFX).
- `CHECKPOINT.md` — lane checkpoint.
- `cells/` — 285 cropped cells (240 slotted, 45 spares). `grids/` — 26 source grids.
  `keys/` — K1/K2/K3 (all slotted).
- `gate/` — own-eyes contact sheet (12 frames) + extracted frames.
- `assembly/` — blips wav + SHA256SUMS. (`frames_unique/` + `frames/` NOT staged:
  rendered 1080p frames are reproducible from cells/ via assemble.py.)
- `SHA256SUMS` — deliverable hashes.

## Audio
- Voice: NONE — the post is read, not spoken. No VOX slot.
- Phone blips f96–288 on threes (65 blips): synthesized stand-in (1200 Hz sine,
  0.05s, quick decay). No real phone-blip recording.

## Disclosed (see GATE-REPORT.md for the full list)
Digit drift (count stalls/swaps inside grids; climbs overall); STEPPED tilt
(phone+chin → closer → face looking down → face forward; no smooth intermediate
framing ever landed); hand pops in/out at grid boundaries (A1, A3+A4, A9);
framing varies grid to grid (worst f91 22.63%, f219 22.86%); tablet chibi drifts
blonde in A3/A4/A5/A10; C1 grin escalates to a laugh (rows 2–3); C2 is 3/4 angle
vs C1/K3 front-on; B3 r2c2 tablet-zoom excluded; B5 (16 face-forward cells)
not slotted (spare).
