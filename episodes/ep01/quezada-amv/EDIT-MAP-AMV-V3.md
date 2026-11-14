# AMV v3 — EDIT MAP (Quezada "ROCKSTARSH!T", the REAL music-video upgrade)

Source: AMV v1 master (assembly/quezada-amv-v1.mp4, 3600f / 150.000s @24fps, 1280x1280, staged cuts/quezada-reel-230 @ d726c02). v1 and v2 stay EXACTLY as-is, untouched. v3 is a NEW file: assembly/quezada-amv-v3.mp4, same 3600f / 150.000s, same audio (song throughout + V2 bed 0:00–0:20 only, song ends ~2:17, silent ~13s tail).

## Why v3 exists
Owner verdict on v2 (2026-11-14 ~09:54 CT): v2 is ~10% of where it needs to be. He is not a fan of the song, so the video has to carry it. v2 barely used transitions or effects, barely used the studied videos, barely used the general research.
Root cause (proven by the dense re-study): the v2 study sampled the 8 reference videos every 45–60s and concluded "long holds, 2–4 cuts/min, no fast cutting." That conclusion is WRONG by 5–15x. Measured (ffmpeg scene detection, verified by eye): SURGERY ~28–30 cuts/min, get a clue! ~34–48, I'm Rotting ~28–37, Forever An Angel ~27–37, JIRACHI ~8–15, Midnight Tokyo ~12–17, ACID RE-FLEX ~8–10, MySPACE ~4–6. The 1–3s shot is the base unit. v2 was built on a false premise.

## Grammar sources (both must be followed)
- **Dense study:** v3-work/MUSIC-VIDEO-STUDY-V3.md (11-point revised grammar + cut-rate targets). Per-video inventories with full cut lists are in that file.
- **General research:** v3-work/GENERAL-MV-GRAMMAR.md (beat-sync on the measured onset grid, effects on 40–60% of clips with 8+ effect types, repeated transition family, speed ramps/freeze frames on hits, match cuts on the point, lyric text over picture, per-section grades, CA as motion trail, brightness dip before drops).

## Song grid (measured, never invented)
Onset spikes from the v1 song map (frames = seconds × 24): 0.05s (f1), 1.86s (f45), 17.67s (f424), 64.33s (f1544), 67.35s (f1616), 77.06s (f1849), 82.14s (f1971), 90.86s (f2181), 95.34s (f2288), 96.76s (f2322), 107.08s (f2570), 130.86s (f3141 — the final hit). BPM estimate was unreliable (detector hit its 240 boundary) — do NOT invent a BPM; cut on these onsets + phrase boundaries.

## v1 segment map (frame-exact, from GATE-REPORT-AMV-V1.md)
seg01 V2 f0–479 | seg02 ramp f480–755 | seg03 douga f756–879 | seg04 Stand AI f880–929 | seg05 Stand Bl f930–977 | seg06 000B f978–1024 | seg07 turnaround f1025–1216 | seg08 M1 f1217–1336 | seg09 M2 f1337–1456 | seg10 M3 f1457–1576 | seg11 Cvar1 f1577–1768 | seg12 Cvar2 f1769–1960 | seg13 shot1 f1961–2200 | seg14 B2 f2201–2440 | seg15 fill f2441–2728 | seg16 beat2 f2729–3016 | seg17 beat3 f3017–3304 | seg18 beat4 f3305–3592 | seg19 hold f3593–3599.

## Worlds + locked grades (grade flips mark sections — JIRACHI/SURGERY model)
- **WORLD 1 — dark mirror room (seg01):** cold blue-black grade (eq sat 0.9, colorbalance bs 0.08).
- **WORLD 2 — white void (seg02–seg07, seg08–seg11, seg15, seg18):** clean bright grade + grain 7 (v2 base: eq sat 0.95 / con 1.02, noise alls=7). The void is itself a flat field.
- **WORLD 3 — flat cold blue poster field (f600–719):** v2's poster, keyed ramp hero on 0x1a3a8f. Kept as-is.
- **WORLD 4 — amber film (f1769–2279):** v2's bridge grade, kept (colorbalance rs=0.25:gs=0.08:bs=-0.18, eq sat 1.15 con 1.04 bright -0.02, noise alls=12).
- **WORLD 5 — hot red fight (f2729–3304, beats 2–3):** red grade (colorbalance rs=0.15, eq sat 1.10 con 1.03) over the fight peak. Ara's flames already read red — the grade intensifies the peak.
- Grades change ONLY at world swaps (hard cut in/out). Never re-grade per shot.

## Internal-cut rules (how 60–90 cuts come out of 19 single-angle segments)
Each long segment is re-cut into 2–4s pieces, alternating crops — wide (1.0x, full frame) / medium (1.5x, crop 853×853) / close (2.0x, crop 640×640), upscaled back to 1280×1280. The crop IS the angle change (SURGERY's jump cuts within one setup are the model). Crop center rule: face for talking/point shots, action center (hands/guardians/fists) for fight shots. The build lane verifies every close crop's framing own-eyes on one sample frame before the master build. Cut intervals per section are in the timeline below. Total: ~54 pieces / ~53 cuts + 6 glitch-burst cuts + flashes (see §Timeline). The build lane measures the final cut count and reports it against the study's 60–90 target — if a section feels slow on the gate reads, tighten its interval by one step (never loosen).

## Timeline (frame-exact; f = frame number, 24fps)

### Section A — Opening, dark room (f0–479, seg01 V2, 0:00–0:20, verse, WORLD 1)
- 5 pieces, every 96f (4s): f0–95 wide / f96–191 medium on mirror / f192–287 close on face / f288–383 wide / f384–479 medium.
- Accent: none on the first two onsets (f1, f45 — too early). Flash 1f white at f424 (17.67s onset, the mirror/Nigi moment).
- No logo card at the start — V2 opens per carry-forward (flagged, see §Flags).

### Section B — Void opening (f480–1216, seg02–seg07, 0:20–0:50.71, WORLD 2)
- Ramp f480–599 (120f): 2 pieces, every 60f — f480–539 wide / f540–599 close on the point. Match-cut note: the ramp point hand must sit in the same screen position as the 000B point hand (f978) — verify own-eyes.
- POSTER f600–719 (120f, 5.0s): v2's poster, REUSED as-is (keyed ramp hero on cold blue 0x1a3a8f, WORLD 3). Glitch G1 f700–704 inside the poster (v2's filter: format=gbrp, RGB split R+6/B-6, vertical tear, noise alls=25, 5f).
- CARD 1 f720–755 (36f, 1.5s): black card, ONE line **ROCKSTARSH!T**, DejaVu Sans Bold, PLAIN WHITE — NO chromatic aberration (study correction: JIRACHI's card is plain white). No watermark on the card.
- Douga f756–879 (124f): 2 pieces, every 62f — f756–817 wide / f818–879 medium.
- Stand AI f880–929 (50f): 1 piece, wide. Stand Bl f930–977 (48f): 1 piece, wide. 000B f978–1024 (47f): 1 piece, close on the point (match-cut partner to the ramp point).
- Turnaround f1025–1216 (192f): 3 pieces, every 64f — f1025–1088 wide / f1089–1152 medium / f1153–1216 close. Glitch G6 f1100–1104 (inside the medium piece, on a cut boundary).
- Flash 1f white at f1025 (turnaround/section start).

### Section C — Guardians, hook entrance (f1217–1768, seg08–seg11, 0:50.71–1:13.71, WORLD 2, hook rate 25–35/min)
- M1 f1217–1336 (120f): 3 pieces, every 48f (2s) — f1217–1264 wide / f1265–1312 medium / f1313–1336 close (24f tail).
- M2 f1337–1456 (120f): 3 pieces — f1337–1384 wide / f1385–1432 medium / f1433–1456 close. MIRROR MOMENT on the LAST piece (f1433–1456, 24f): 2-way horizontal mirror — left half original, right half hflip, hstacked to 1280×1280 (crop 640×1280 halves). Study model: SURGERY doubled artist ~36s.
- M3 f1457–1576 (120f): 3 pieces, every 48f — wide / medium / close.
- Cvar1 f1577–1768 (192f): 4 pieces, every 48f — wide / medium / close / medium.
- Flash 1f white at f1544 (64.33s onset). Glitch G2 f1616–1620 (67.35s onset, v2's G2 kept).

### Section D — Bridge (f1769–2440, seg12–seg14, 1:13.71–1:41.71, WORLD 4 amber)
- Cvar2 f1769–1960 (192f): 2 pieces, every 96f — f1769–1864 wide / f1865–1960 medium. Amber grade throughout.
- Shot1 f1961–2200 (240f): 3 pieces, every 80f — f1961–2040 wide / f2041–2120 medium / f2121–2200 close. Shot-1 wrong subtitle stays covered with the black bar (full 10s, as v1/v2).
- B2 f2201–2440 (240f): CARD 2 f2280–2315 (36f, replaces B2 f79–114) — black card, **ROCKSTARSH!T**, plain white, no CA, no watermark. ZOOM f2316–2327 (12f, clean zoompan 1.0→1.5, no tmix — v2's proven zoom). Remaining B2: f2201–2279 (79f, 1 piece, wide) + f2328–2440 (113f, 2 pieces every 56f — medium / close).
- LYRIC CAPTIONS over held shots (ACID RE-FLEX model): yellow italic, bottom, 1 line, NEW LINE every 2–4s, over shot1 (f1961–2200) and B2 (f2201–2440). Lines come ONLY from v2-work/song-transcription-small.json (real transcribed lines, never invented). The build lane lists every caption line + its source timestamp in the gate report.
- Flash 1f white at f1971 (82.14s onset, shot1 start). Glitch G3 f2180–2184 (90.86s onset, v2's G3 kept).
- FREEZE/STUTTER: 2-frame freeze at f2278–2279 (hold the frame right before card 2) — primes the hook (general grammar: 2-frame stutter before the chorus).

### Section E — Fill + fight peak (f2441–3304, seg15–seg17, 1:41.71–2:17.71, WORLD 2 → WORLD 5)
- Fill f2441–2728 (288f): 6 pieces, every 48f — wide / medium / close / medium / wide / close.
- Beat2 head f2729–2759 (31f): 1 piece, wide, HOT RED grade starts here (WORLD 5).
- SPLIT f2760–3120 (361f): v2's 3-band split, REUSED with its safety-fixed parameters (wide 1x / medium 1.5x / close 2x, grain alls=4, contrast 0.90, hue s=0.88) — covers beat2 tail (f2760–3016) + beat3 head (f3017–3120). The split is the density device for this stretch; it carries the hold (study #10).
- FULL-FRAME beat3 f3121–3304 (184f): 4 pieces, every 48f — wide / medium / close / medium. The final hit lands FULL-FRAME here, not in a split band.
- FINAL HIT: brightness dip 2f (f3139–3140, brightness −0.15) then WHITE FLASH 1f at f3141 (130.86s onset, the final hit). Then continue full-frame.
- Glitch G4 f2600–2605 (fill, near the 107.08s onset f2570). Glitch G5 f3150–3155 (right after the final-hit flash, full-frame beat3).
- Flash 1f white at f2570 (107.08s onset).
- Note: the split is SHORTER than v2's (ends f3120, not f3304) — the build lane must re-run the section safety check on the shortened split before the master build.

### Section F — Closing (f3305–3599, seg18–seg19, 2:17.71–2:30, WORLD 2)
- Beat4 f3305–3592 (288f): 3-PANEL SPLIT (MySPACE ~126–136s model) — three vertical panels of the same moment at 3 zooms (wide / medium / close), numbered 1/2/3 small in each panel corner, headline **ROCKSTARSH!T** in pixel font across the top. Same safety-fixed parameters as the section-E split (close 2x, grain alls=4, contrast 0.90, hue 0.88). Section-test this split for safety BEFORE the master build.
- Hold f3593–3599 (7f): 1 piece (part of the end card, below).
- END CARD f3576–3599 (24f, 1.0s): **ROCKSTARSH!T** in pixel font, plain white on black, hard cut in, NO fade-out. (Replaces v2's pure-black end; the logo card IS the end card per the study. The last 7f of beat4 + the hold are covered by it.)

## Effects inventory (v3 total — the 8+ types the general grammar demands)
1. Internal re-cut / crop-angle changes (throughout, ~53 cuts).
2. World swap + locked grade flips (5 worlds).
3. Flash frames (1–2f, white): f424, f1025, f1544, f1971, f2570, f3141 = 6 total.
4. Glitch bursts as cuts (3–6f, RGB split + tear + noise): G1 f700, G2 f1616, G3 f2180, G4 f2600, G5 f3150, G6 f1100 = 6 total.
5. Poster composite (keyed hero on flat blue): f600–719.
6. Lyric cards (plain white on black): f720–755, f2280–2315.
7. Lyric captions over picture (yellow italic, 2–4s): shot1 + B2.
8. Mirror (2-way): f1433–1456.
9. Split screens: 3-band f2760–3120; 3-panel f3305–3592.
10. Fast zoom (zoompan, no tmix): f2316–2327.
11. Freeze/stutter (2f hold): f2278–2279.
12. Brightness dip before the drop: f3139–3140.
13. Grain + base grade throughout (v2 base, except cards/end card).
14. Watermark badge (see §Flags).

## Reused v2 pieces (do not rebuild what is proven)
- Poster (f600–719), card frames (rebuild text WITHOUT chromatic aberration), bridge amber grade, glitch filter recipe, clean zoompan, split-screen parameters, watermark badge (v2-work/look/wm-badge.png), build_v2.py patterns (resume-safe pieces + concat), song-transcription-small.json (caption source).

## Hard bans (do not do these — measured failures from v2)
- NO `geq` (broken in this ffmpeg build — magenta/green garbage). NO `tmix` (ghosted double face). NO frame interpolation / blending (douga is on twos; never blend frames). NO "cat" tokens anywhere (Valerie rule, irrelevant here but standing). NO dissolves (not in the references). NO watermark on cards or the end card.
- NO fully dark dreads as a "fix": the bleached/faded dread tips are CANON (owner 2026-11-14 ~08:22 CT). Do NOT flag bleached tips as a defect, do NOT try to "fix" them. Fully dark dreads are the drift.

## Safety strategy (v2's lesson: the split needed 3 fix rounds because it was only tested at the end)
1. Build pieces first. Section-test EACH new effect section in isolation with check_flash.py (~/workspace/_photosensitivity-safety-20261112/check_flash.py) BEFORE the master build: the beat4 3-panel split, the shortened section-E split, the glitch bursts, the flash frames. Fix hotspots at the section level (close 3x→2x, grain down, hue/contrast down — the v2 fix chain).
2. Assemble the master, then run the FULL-master safety check (WCAG 2.3.1 + Japan). Must PASS.
3. Encode the DELIVERABLE (CRF 24, target <98MB for Muse storage) and run safety on THE DELIVERABLE — v2 proved a CRF 24 re-encode can ADD red flashes the CRF 18 master didn't have. If the deliverable fails, desaturate reds at the source section and re-encode; do not ship a failing deliverable.
4. Own-eyes gate: boundary + midpoint reads on the deliverable (every section midpoint + every effect moment), watermark static, exact 3600f/150.000s, audio MD5 = v1's (fa41d23d...).

## Carry-forward rules (owner — NOT broken)
- V2 opens (0:00–0:20). NO V4 anywhere. No beat 1 anywhere. V2-at-end NOT done. Ramp "...you're early." subtitle stays. Shot-1 wrong subtitle stays barred. Song tail silent ~13s as v1. v1 and v2 untouched.

## Flags (for the parent — do NOT decide these in the build)
1. **Watermark:** the dense study found NO watermark (no eye, no pink star, no yellow circle) in any of the 604 sampled frames — the watermark is not from the references. The v3 brief's gates still say "watermark present and static." The build KEEPS the small static Dream Girl bunny badge (the show's own mark, not a reference element). Parent to rule if he wants it gone.
2. **Logo card at 0:00:** the study's grammar puts a logo card at 0:00–0:02. NOT done — V2 must open (carry-forward). The logo card appears only as the end card (f3576–3599).
3. **Cut count:** ~53 cuts + 6 glitch cuts is below the study's 60–90 aspiration. The build lane measures the final count and reports it; if the gate reads say a section drags, tighten that section's interval by one step.

## Build method
- Pieces + concat (v2-work/build_v2.py pattern, resume-safe — skip cached pieces by frame count). New script: v3-work/build_v3.py. Pieces in assembly/v3-pieces/. Master CRF 18, deliverable CRF 24.
- Write GATE-REPORT-AMV-V3.md (own-eyes reads, safety numbers, defects, caption-line sources) and update this edit map if the build deviates (with reasons).
- Stage v3 + both reports to branch cuts/quezada-reel-230, NO MERGE. Update CHECKPOINT.md incrementally.

## As-built deviations (2026-11-14 — see GATE-REPORT-AMV-V3.md for full detail)

1. Pixel font → DejaVu Sans Bold (split-F headline + cards + end card): no pixel
   font exists on the build box.
2. Preset medium → veryfast (piece + deliverable encodes): box load 7.4–17.45;
   CRF 18/24 unchanged; safety verified on the actual outputs.
3. Split E/F keep v2's proven params EXACTLY (SPLIT_STD + hue s=0.88); no extra
   red colorbalance on the splits. WORLD 5 red grade on beat2 head + full-frame
   beat3 only.
4. a3 crop override `crop=640:640:640:240` (center close caught empty room);
   t3 crop override `crop=640:640:320:160` (center close decapitated the
   turnaround). Both re-verified own-eyes on the deliverable (f240, f1185).
5. Freeze plan entry 77–78 → 77–79 (held piece is 2f; plan total 3600f, 80 pieces).
6. Mirror grade fix (safety, 3 attempts): the 10 mirror pieces (m1a–m3c) run
   STD + hue s=0.70, noise alls=0, instead of plain STD. The first master
   failed Japan broadcast on a 3.625s red run at f1490–1577 (mirror section);
   attempt 1 (hue 0.88) → 2.167s; attempt 2 (hue 0.88 + no noise) passed the
   master but the CRF 24 deliverable re-formed a 2.25s run; attempt 3
   (hue 0.70 + no noise) passes BOTH master and deliverable (runs 0.0s).
   As-built cut count: 80 pieces → 79 cuts (inside the 60–90 target), so
   flag 3 in §Flags resolves itself.
