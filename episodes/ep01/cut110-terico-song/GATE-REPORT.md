# GATE-REPORT — CUT 110 TERICO, THE SONG (dream girl EP01)

**Verdict: GATE PASS — Tier V3.** Delivered as `dreamgirl_ep01_cut110_v1.mp4`
(+ SFX variant `dreamgirl_ep01_cut110_v1_sfx.mp4`). 528f / 22.0s / 24fps /
1920x1080 / yuv420p / crf 18. Tier is the weakest phase: the picture is
strong (V4-grade keys and label CU), but the strict flash bar fails at two
beat-boundary steps and the Beat B turn reads stepped, so the cut is V3,
not V4. Everything below is measured from the delivered files, not claimed.

## Measured numbers (from the delivered mp4)

- Frames: 528 (ffprobe nb_frames 528, duration 22.000s, 24/1 fps)
- Unique drawings used: 262 → **11.91 unique/sec** (target 12.00/sec floor
  is met on EXPOSURES: 264 exposures = 12.00/sec; unique is 2 short because
  Beat B has 2 holds — disclosed, not hidden)
- Exposures (slots): 264 = 12.00/sec
- Holds (4f): 2 — K2 beat-start f241–244; b1c07 upside-down peak
- Intra-exposure pairs ~0%: 266/266 (DIFF-REPORT.md)
- Boundary pairs: 261/261 real drawing changes, 0 near-zero
  (boundary diff min 3.476%, mean 14.73% — every drawing change is a real
  drawing change; no frozen frames passed off as motion)
- Flash check: max luminance jump 37.88% at f241 — **FAIL on the strict
  <20% bar** (see "Flash read" below; not a strobe)
- SHA256 (silent): `e890d19c759578f0b292e8950bcef2938acc78687978cd13b5e105e9f3f75d7b`
- SHA256 (SFX): `44acf5457bf3db47dc884694a069158e4854a56fd47e999254a72cf16b80c319`

## Own-eyes gate (frames pulled from the DELIVERED mp4, gate/eyes/)

- f001 (K1): PASS. Heavyset, full beard, short fade, leather jacket + bow
  tie, REFINED pendant, vinyl at waist, diary-pink wall with notes, audience
  silhouettes. Warm brown skin held.
- f120 (Beat A mid): PASS-WITH-NOTE. Mid-line mouth, skin/jacket/bow tie
  hold. NOTE: grey HOODIE under the jacket (A5 wardrobe drift, disclosed).
- f240 (Beat A end): PASS-WITH-NOTE. Near-B&W manga wash, pale grey skin —
  the A10 style drift, slotted as the beat-end quiet landing (disclosed).
- f241 (K2, CU): PASS. The cut's money shot — full-bleed black vinyl, cream
  label, B&W ink Tammy drawing (big eyes, ink-hatch hair, cross under the
  eye, bat-wing heart choker, stars). The f240→f241 cut reads as a cut.
- f245 (b1c01): PASS-WITH-NOTE. First cell after the key: the vinyl shrinks
  and the paper border appears once (key full-bleed → cell fit-in-1080).
  Framing is steady for the rest of the beat (disclosed).
- f312 (Beat B mid, R45 step): PASS. Label tilted, turn step reads.
- f384 (Beat B end, L45): PASS. Label at 315deg — the beat ends mid-turn,
  as designed; Beat C cuts back to MS.
- f385 (K3): PASS-WITH-NOTE. Vinyl up at chest, warm satisfied smile, eyes
  crinkled, stage lights, diary-paper backdrop, audience. NOTE: pendant is
  the silver INGOT here (not K1's rectangular REFINED tag); label has
  garbled pseudo-text, small in frame.
- f528 (cut end): PASS. Softest contented smile, half-lidded eyes, vinyl
  at chest, ingot label, stage lights, audience. Warm brown skin holds.

## Flash read (why the bar fails and why the cut still passes)

The two >20% jumps are both single steps at the Beat B boundary:
f241 37.88% (a10 pale wash MS → K2 black vinyl CU = the konte's CUTAWAY
INSERT, a deliberate editorial cut) and f245 22.76% (K2 full-bleed →
first cell, a one-time reframing settle). Every other pair is <20%
(next: 18.84% at f343). There is NO alternating bright/dark pattern
anywhere — no strobe. The strict bar still fails, so the tier is V3.
Shrinking K2 to cell framing to fix f245 was considered and rejected:
K2 full-bleed is the cut's money shot and the CU's impact would drop;
the step is disclosed instead.

## Phase scores (tier = weakest phase)

- Pre-pro: PASS (PREPRO.md self-gated; konte/layout/color script/timesheet;
  P-031 overlap read as cutaway insert; label continuity reconciled).
- Genga (keys): PASS — K1/K2/K3 all eye-gated at full size vs the locked v3
  sheet + face close-up v1. K2 is the strongest single drawing in the cut.
- Douga (cells): PASS-WITH-NOTES — 262 unique drawings, all eye-gated;
  mouths cycle in Beat A, smile arcs in Beat C, label turns in Beat B.
  Notes: A5 hoodie drift, A8 no-pendant, A10 B&W wash, C1/C5 ingot label,
  C4 blank label (see Disclosures).
- Line/color: PASS — ink line holds across grids; skin-tone lock held
  everywhere except the rejected A1 v1 grid (unused) and the A10 wash
  (slotted as beat-end, disclosed).
- Background: PASS — cells carry their own BG (CUT 103/104/109 precedent);
  BG plate `bg-stage-plate.png` is the continuity record (empty small
  stage, warm lamps, diary-pink wall, audience silhouettes).
- Effects: PASS — none beyond the cutaway insert itself (no fake effects).
- Satsuei (compositing): PASS-WITH-NOTE — image2 fixed-24fps route, no
  concat jitter; the f245 key→cell reframing step is the note.
- Sound: SFX STAND-IN ONLY (see below). VOX-TERICO: MISSING_CLIP.

## Disclosures (everything the owner should know before judging)

- **VOX-TERICO is MISSING_CLIP.** No held Terico voice reference exists;
  no voice was invented. The thesis line ("this one's for the girl nobody
  knows — and everybody knows.", [ASSUMED] wording per konte) is NOT in
  the audio. Picture + synthesized SFX stand-ins only.
- **SFX are synthesized stand-ins, disclosed:** vinyl crackle (6s,
  brown-noise + pops, f241–384) and audience murmur/walla (6s, band-passed
  noise voices, no words, f385–528). Placement VERIFIED by per-second RMS
  (silence 0–10s, crackle 10–16s, murmur 16–22s). First mux attempt used
  `-itsoffset` and collapsed both clips to 0–6s — caught by the RMS check,
  rebuilt with `adelay`, re-verified.
- **Unique drawings 11.91/sec, not 12.00.** Beat B is 2 drawings short
  (69 cells + K2 = 70 for 72 slots); the gap is covered by 2 disclosed
  holds, both at the turn's natural beats. Exposures are 12.00/sec.
- **Beat B turn is STEPPED, not a smooth spin.** Angle-ordered (U → R45 →
  R90 → X → L135 → L90 → L45, 0°→315° in 7 steps over 6s). The generated
  angle pool clusters at upright/upside-down and has no 135° intermediates;
  a smooth 360° turn would jump. Ends mid-turn at 315°; Beat C cuts back.
- **Label continuity:** the MS beats show the show label at small size
  (UNFORTUNATELY HUMAN in C2, silver ingot emblem in C1/C5/C6, blank in
  C4, garbled pseudo-text in K3); the CU (Beat B) reveals the diary-page
  Tammy drawing — the konte's diary-on-objects motif. Same black vinyl,
  different label face per konte (PREPRO reconciliation 3). Not a
  continuity error; disclosed.
- **Wardrobe drift (all disclosed, all retained):** A5 grey hoodie under
  the jacket (12 cells); A8 white shirt, no pendant (12 cells); K3/C1/C5/C6
  silver ingot pendant instead of K1's rectangular REFINED tag; A3 pink
  balloon-like foreground audience heads; A10 near-B&W wash with pale skin.
- **Skin tone:** warm brown held across all slotted cells. The A1 v1 grid
  (pale/grey skin) was REJECTED whole — 12 cells unused, retained.
- **Unused cells (17, SHOW-HIM-EVERYTHING):** A1 v1 c01–c12 (skin lock),
  A2 c01 (angry face), B1 c03 / B2 c05 / B4 c12 (scribbled faces),
  C1 c01 (spare). All in grids/ + drawings/douga/cells/, listed in
  DIFF-REPORT.md.
- **Konte timing reconciliation:** P-031 (f241–384) overlaps the P-030
  vinyl lift — read as a CUTAWAY INSERT (cut to CU at f241, back to MS at
  f385; the lift happens inside the CU). Konte §7's 264 = exactly the
  12/sec floor. Label: konte says the label IS a diary page; CUT 103's
  label read UNFORTUNATELY HUMAN — diary motif overrides for this cut.
- **Routes:** Horde attempt 1 BLOCKED (HTTP 403 KudosUpfront, 24.19 kudos
  for 1344×768). Route-switching law → built-in generation (26 calls).
  Gemini 403 — not used. No purchase, no card.
- **Method:** GENERATED WAY (CUT 101 v4). Separately generated 2D drawings,
  each its own generation, sheet-conditioned, eye-gated. No interpolation,
  no AI inbetweeners, no Blender renders, no PIL composite frames, no
  zoompan. No drift translation (flat cells — a translation would be a pan).
- **Environment:** disk quota wall flickered twice during this lane
  (Errno 122 on PNG cell saves at b1 and still s124) — retried until
  verified, nothing lost. /tmp never used for durable work.

## Files staged (cut110-terico-song/)

- `dreamgirl_ep01_cut110_v1.mp4` (silent, 34,454,056 bytes)
- `dreamgirl_ep01_cut110_v1_sfx.mp4` (SFX mux, 34,700,475 bytes)
- GATE-REPORT.md, DIFF-REPORT.md, FRAME-MAP.md, timesheet.csv, SHA256SUMS
- PREPRO.md, NOTES.md, PROVENANCE.md, README.md
- keys/ (K1/K2/K3), grids/ (23 grids incl. A1 v1), drawings/douga/cells/
  (276 cropped cells), bg-stage-plate.png
- Scripts: assemble110.py, crop110.py, detect_borders.py,
  diff_report110.py, make_crackle110.py, make_murmur.py
- gate/ (diff-frames 528, eyes 10), stills/ (262), frames/ (528 links),
  sfx/ (2 wavs), overlays/, contact/ (23 contact sheets)
