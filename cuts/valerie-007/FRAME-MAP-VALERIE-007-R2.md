# FRAME MAP — Valerie 007 ROUND 2

**Method:** douga grid method — 12-drawing 4×3 grids conditioned on the 3 approved Valerie portraits (P1 front + P2 closeup as identity refs on every call), cropped to cells, assembled at 12 drawings/sec, 2-frame holds, 24fps, 1280×1280, silent (no audio stream). Tier V2 (intro).

## Clip 1 — ROOFTOP SILHOUETTE (`valerie-007-r2-clip1-rooftop.mp4`)
- 44 drawings, 88 frames, 3.667s, 12.00 dps. Size 4,832,458 B.
- sha256 `47f785d127861924fdfae7fb28cb80f5a13597681a5b92ac52d2568cdad081c2`
- Beat: B&W manga city rooftop at dusk, pink sky. She stands at the edge in full color (selective color), hair blowing, turns toward camera, fang-tip smirk.
- Frame order (drawings → frames):
  - `clip1-g1-01..12` → frames 1–24 (stand at the edge, back 3/4, hair blowing)
  - `clip1-g2-01..12` → frames 25–48 (mid-turn, slow push-in)
  - `clip1-g3-05..12` → frames 49–64 (turn continues, clean panels only)
  - `clip1-g4-01..12` → frames 65–88 (smirk, defined white upper teeth + two pointed yaeba fangs in every panel — THE MONEY GRID)

## Clip 2 — MISSION BRIEF (`valerie-007-r2-clip2-mission.mp4`)
- 48 drawings, 96 frames, 4.000s, 12.00 dps. Size 4,729,036 B.
- sha256 `385d6a79216498b60105f738c9e6fcc910ba1a3c9ff0a2fb222937774f791882`
- Beat: diary-pink briefing. She leans over a B&W manga map, pink diary page slides in, taps it with a stiletto nail, looks up, smirk with fang tips.
- Frame order:
  - `clip2-g1-01..12` → frames 1–24 (leaning over the map, pink diary room)
  - `clip2-g2-01..12` → frames 25–48 (diary tap; pink diary came out as an open book, tap front-loaded then hold)
  - `clip2-g3-01..12` → frames 49–72 (look up, smirk grows, fangs appear progressively)
  - `clip2-g4r-01..12` → frames 73–96 (head level, hair fully covering eyes, glowing diary, smirk + fangs — the redo; see gate report)

## Clip 3 — WALK-AWAY (`valerie-007-r2-clip3-walkaway.mp4`)
- 30 drawings, 60 frames, 2.500s, 12.00 dps. Size 2,742,960 B.
- sha256 `ced9259d4a5f1e6650397af01265af60d467cac96fe5f90f24ccd2bf910153d5`
- Beat: full-body walk away from camera down a pink-lit corridor, hair swaying, platform boots, turns back once over her shoulder (fang-tip smirk, hair still over eyes), keeps walking.
- Frame order:
  - `clip3-g1-01..12` → frames 1–24 (walk away, back view; panel 12 is a far long shot — deliberate walk-away ending)
  - `clip3-g3r-01,02,03,06,08,11` → frames 25–36 (over-shoulder turn, fang-tip smirk; only the 6 correct panels of the redo grid)
  - `clip3-g4-01..12` → frames 37–60 (walk on, back view, she walks farther away down the pink neon corridor)

## Totals
- 122 drawings, 244 frames, 10.167s across 3 clips. All 12.00 dps measured from the files. All 1280×1280, 24fps, h264, yuv420p, video-only (no audio stream — silent by construction, verified by ffprobe).

## UNUSED (kept on file, never shipped)
- `clip1-g3-01..04` — white smoke/vapor wisp at her mouth in panels 1–4 (reads as cigarette smoke — invented, unapproved). Panels 05–12 shipped.
- `clip1-g3r` (all 12) — smoke persists in panels 3, 5, 10 despite an explicit no-smoke guard; full-body framing would also jump against g3-orig/g4 waist-up. Not re-rolled again.
- `clip2-g4` (all 12) — EYES VISIBLE in panels 3, 4, 6, 7 (binding lock break: "look up" head tilt parts the bangs); background break (gothic candle/skull room vs pink diary room). Superseded by g4r. Clean panels 1, 5, 8, 9, 10, 11, 12 unused.
- `clip3-g2` — REFUSED by the generator (see gate report). No file exists. Never reworded, retried, or bypassed.
- `clip3-g3` (all 12) — mixed framings: only panels 03, 04, 05, 08 are the correct over-shoulder turn; the other 8 flip to a front walk toward camera. Kept on file.
- `clip3-g3r-04,05,09,12` — back-view walk panels from the redo grid; not needed (g1 + g4 carry the walk). `clip3-g3r-07,10` — front walk toward camera (wrong direction for a walk-away clip).
- Round 1 pillarboxing NOT repeated: every frame fills the full 1280×1280 square.

## Grid files (workdir `grids/`)
- clip1-g1 `media-generation-clip1-g1-0-f3ae6797…webp` PASS 12/12
- clip1-g2 `media-generation-clip1-g2-0-829754a7…webp` PASS 12/12
- clip1-g3 `media-generation-clip1-g3-0-c2a74c9c…webp` PARTIAL (05–12 shipped)
- clip1-g3r `media-generation-clip1-g3r-0-fde59669…webp` PARTIAL, UNUSED
- clip1-g4 `media-generation-clip1-g4-0-8553c7e3…webp` PASS 12/12
- clip2-g1 `media-generation-clip2-g1-0-f06b7236…webp` PASS 12/12
- clip2-g2 `media-generation-clip2-g2-0-5fcfeb2d…webp` PASS 12/12
- clip2-g3 `media-generation-clip2-g3-0-5329a909…webp` PASS 12/12
- clip2-g4 `media-generation-clip2-g4-0-f28c32ab…webp` FAIL, UNUSED
- clip2-g4r `media-generation-clip2-g4r-0-20f6a252…webp` PASS 12/12
- clip3-g1 `media-generation-clip3-g1-0-248eeabc…webp` PASS 12/12
- clip3-g3 `media-generation-clip3-g3-0-baa7648b…webp` FAIL as a grid (4 usable panels kept on file)
- clip3-g3r `media-generation-clip3-g3r-0-fe413920…webp` PARTIAL (6 turn panels shipped)
- clip3-g4 `media-generation-clip3-g4-0-a8cab805…webp` PASS 12/12
