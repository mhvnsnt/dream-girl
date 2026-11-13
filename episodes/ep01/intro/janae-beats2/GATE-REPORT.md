# Janae Intro Beats Round 2 — GATE REPORT
Lane: successor lane. Date: 2026-11-12 (evening, America/Chicago). Branch: cuts/janae-intro, path episodes/ep01/intro/janae-beats2/
Honest tier: V2 (intro). DPS measured from the files: 12.00 (never below 12). Method: grid + crop only, tweening only, no interpolation.

## Safety gate — PASS (all three clips)
Tool: ~/workspace/_photosensitivity-safety-20261112/check_flash.py (WCAG 2.1 SC 2.3.1 + Japan broadcast limits). Full JSON: proof/safety-janae-beats2.json
- Beat C (74f, 3.083s): general flashes 2 total, max 2/s (limit 3); red flashes 0; WCAG PASS, Japan PASS.
- Beat D (96f, 4.000s): general flashes 2 total, max 1/s; red flashes 0; WCAG PASS, Japan PASS.
- Beat E (96f, 4.000s): general flashes 0; red flashes 0; WCAG PASS, Japan PASS.

## Likeness gate — PASS (own-eyes, zoomed reads vs d45 + v6 + owner base-body sheet)
All three clips read own-eyes from the assembled mp4s (sample frames per beat + grid reads at generation):
- Body: THICK and curvaceous in every frame checked, matching the owner base-body sheet. NO slimming anywhere. Full body head to toe in Beats C and E-g1-retry; Beat D is waist-up by design (the buckle is the subject) and the body shown is thick.
- Face: long straight black hair, winged liner, full glossy lips, gold hoops, nose piercing, face gems, silver stiletto nails, warm brown skin held (no whitewashing).
- Outfit of record held in all three beats: green/black striped long-sleeve crop top with fishnet panels, black leather shorts, belt, platform boots.
- Beat C: B&W manga walk → color bleed → close + hand-on-hip smile. The C-g3 portrait cells (4x2) are fit+pad with the cell's corner pink — full body preserved, pale pink side bars blend with the diary bg; framing narrows for 8 drawings mid-beat, then widens again (noted, not a defect).
- Beat D: buckle arc sketch → color → gloss → sparkle hold. BUCKLE STANDARD MET: the buckle reads almost-real but still 2D, sparkly and glossy, like her real hand-sculpted buckles (round-1 Beat A language).
- Beat E: smile → laugh build → peak → ease + wink. The wink (E-g4 panel 9) is her RIGHT eye, per spec. The pink diary prop in E-g4 panels 10–12 is unprompted but on-language.

## Movement gate — PASS (frame-diff measured from the files)
Mean abs luminance diff between consecutive drawings (first frame of each 2-frame hold); <3.0 would flag a dead duplicate:
- Beat C: min 12.19, mean 35.66, 0 pairs <3.0. PASS.
- Beat D: min 15.96, mean 41.74, 0 pairs <3.0. PASS.
- Beat E: min 20.13, mean 42.10, 0 pairs <3.0. PASS.
Every drawing is a different pose/position. The deliberate ending holds (E-g1-retry panels 9–12 laugh hold; D-g4-retry panels 9–12 starburst hold) still move — her laugh grows through them.

## DPS measured
- Beat C: 37 drawings / 74f / 3.083s = 12.00 dps.
- Beat D: 48 drawings / 96f / 4.000s = 12.00 dps.
- Beat E: 48 drawings / 96f / 4.000s = 12.00 dps.
- Total: 133 drawings / 266f / 11.083s = 12.00 dps. (Brief planned 144/12.0s; actual is 133/11.08s because Beat C is 37 drawings — C-g1 failed, C-g1-retry partial, C-g3 is 8 panels not 12.)

## Defects disclosed (nothing hidden)
1. Beat D — HOOD FLICKER (D-g1 only): the striped pointed hood/beanie appears in all 12 D-g1 panels — wardrobe drift, NOT in the v6 outfit of record. It vanishes at D-g2 and never returns. The beat visibly changes headwear at the g1→g2 boundary (frame 24→25). Disclosed at generation; the buckle content was too good to lose.
2. Beat E — KNEELING JUMP (E-g2 panels 8→9): pose jumps standing/leaning → kneeling between panels 8 and 9; reads as a comic beat, not a smooth transition.
3. Beat E — E-g1-retry panel 1 has minor B&W background clutter (watercolor wash behind her).
4. Beat D — D-g2 panel 1: her hand is slightly awkward holding the buckle.
5. Beat D — D-g3 panels 9–12: her hand is mostly cropped out of frame (minor).
6. Beat C — C-g3's 8 drawings are pillarboxed (pale pink side bars) because the source grid was 4x2 portrait panels; full body is preserved.
7. Beat C — the C-g1-retry B&W panels (frames 1–10) are a slightly different B&W style (halftone dots) than the C-g2 B&W panels (manga screentone) — a subtle style step at frame 10→11.

## What was NOT used (see FRAME-MAP.md for the full list)
C-g1 (FAIL), C-g1-retry panels 02,03,04,09,10,11,12 (head cropped), C-g5 whole grid (PASS-WITH-NOTE, continuity), D-g1-retry (text pollution), D-g4 (title + continuity break + dead hold), E-g1 (wrong 13-panel layout), and the first lane's 8 ungated duplicate grids.

## Staging
Branch cuts/janae-intro, path episodes/ep01/intro/janae-beats2/: the 3 clips + FRAME-MAP.md + GATE-REPORT.md + safety-janae-beats2.json. No merge, no PR.
