# GATE-REPORT — CUT 110 TERICO, THE SONG (dream girl EP01) — ROUND 1

**Verdict: GATE PASS — Tier V2-fixed (V3 BLOCKED on VOX-TERICO).** Delivered
as `dreamgirl_ep01_cut110_v1.mp4` (+ SFX variant
`dreamgirl_ep01_cut110_v1_sfx.mp4`). 528f / 22.0s / 24fps / 1920x1080 /
yuv420p / crf 18. Round 1 is the quality-loop run-109 improvement lane:
the three fixable gaps are fixed and re-measured below. V3 stays BLOCKED
even after this round because VOX-TERICO cannot be supplied — no Terico
voice reference exists, and no lane may invent a voice. Do NOT call this
cut V3.

## What changed in Round 1 (vs v1 commit b5883a85)

1. DRAWINGS/SEC: 262 -> 264 unique = **12.00/sec**, 0 holds. Two new Beat B
   label-turn drawings (b7-r3 c05 @345deg, c04 @0deg) complete the turn to
   upright; the K2 beat-start hold (4f) and the b1c07 upside-down-peak hold
   (4f) are both removed. The turn now reads U -> R45 -> R90 -> X -> L135
   -> L90 -> L45 -> 345deg -> 0deg (9 steps, ends upright, not mid-turn).
2. SKIN-TONE SLIP: A10 re-generated as a10-r3 — warm brown skin held in all
   12 cells, full color, quiet landing mouths. The v1 near-B&W manga wash
   with pale grey skin is gone (f240 verified own-eyes).
3. FRAMING MATCH: all Beat B cells (b1–b6 + b7-r3) now render FULL-BLEED
   16:9 center-crop to match K2. The v1 f245 key->cell reframing settle is
   gone (f245 luminance jump 22.76% -> 0.42%). A/C MS cells stay
   fit-in-1080 over blurred surround — a 16:9 crop decapitates Terico
   (eye-tested on a9c01: head cut at top, vinyl cut at bottom), so the
   MS-vs-CU framing split remains and is disclosed, not hidden.
4. RENDER FIX (caught by the Round 1 own-eyes gate, not a run-109 gap):
   every cropped cell carries a sliver of its panel border lines (border
   pairs straddle the crop lines). V1's pillarbox render hid them; the
   full-bleed render exposed them as full-height vertical lines (right edge
   at ~97% width, left edge at frame-x ~49 — caught on f243 + f383).
   assemble110.py now trims 14px on all four sides of every cell before
   rendering. The lines are gone from all 11 gate frames (verified).

## Measured numbers (from the delivered mp4)

- Frames: 528 (ffprobe nb_frames 528, duration 22.000s, 24/1 fps)
- Unique drawings used: 264 -> **12.00 unique/sec** (target 12.00/sec floor
  MET on unique drawings, not just exposures)
- Exposures (slots): 264 = 12.00/sec
- Holds (4f): 0
- Intra-exposure pairs ~0%: 264/264 (DIFF-REPORT.md)
- Boundary pairs: 263/263 real drawing changes, 0 near-zero
  (boundary diff min 4.094%, mean 14.34% — every drawing change is a real
  drawing change; no frozen frames passed off as motion)
- Flash check: max luminance jump 25.82% at f241 — **FAIL on the strict
  <20% bar** (see "Flash read" below; not a strobe, not dulled on purpose)
- SFX placement VERIFIED by per-second RMS (silence 0–10s, crackle 10–16s,
  murmur 16–22s — re-verified after the re-mux, identical values to v1)
- SHA256 (silent): `27d92ac9855259d2b6d38e199451e5165cc4dee3d609c7bce09f22bbe8c531d7`
- SHA256 (SFX): `b14074bab7ded98b6045c2f0e029f7dc9b09578e2545ffa8bdeecab2b1e58c0e`

## Own-eyes gate (frames pulled from the DELIVERED mp4, gate/eyes-r1/)

- f001 (K1): PASS. Unchanged from v1 — heavyset, full beard, short fade,
  leather jacket + bow tie, REFINED pendant, vinyl at waist, diary-pink
  wall with notes, audience silhouettes. Warm brown skin held.
- f120 (Beat A mid): PASS-WITH-NOTE. Unchanged from v1 — mid-line mouth,
  skin/jacket/bow tie hold. NOTE: grey HOODIE under the jacket (A5
  wardrobe drift, disclosed v1, untouched by this round).
- f217 (a10-r3 start): PASS. Warm brown skin, full color, soft closed
  smile, stage lights, audience. Framing slightly tighter than a1–a9
  (vinyl half-cut at the bottom edge, label not visible — disclosed).
- f240 (Beat A end, a10-r3 c12): PASS. Warm brown skin HELD — the v1 pale
  wash is gone. Open-mouth landing smile, REFINED pendant, warm stage
  light. The skin-tone slip is FIXED.
- f241 (K2, CU): PASS. Unchanged — the cut's money shot, full-bleed black
  vinyl, cream label, B&W ink Tammy drawing. The f240→f241 cut reads as a
  cut (luminance jump 25.82%, deliberate, not dulled).
- f243 (b1c01, first cell): PASS. Full-bleed now — vinyl fills the frame,
  label large and centered, NO paper border, NO border-line remnant.
  Framing matches K2 (f243 luminance jump 13.10%, under the bar).
- f245 (b1c02): PASS. Full-bleed, matches K2. The v1 reframing settle is
  GONE (luminance jump 0.42%).
- f312 (Beat B mid, R45 step): PASS. Unchanged from v1 — label tilted,
  turn step reads.
- f381 (b7-r3 c05, 345deg step): PASS. Label tilted ~15deg (top leans
  left), cross under the viewer-RIGHT eye, earring on the right ear,
  bat-wing choker, full-bleed, no border line. The turn's penultimate step.
- f383 (b7-r3 c04, 0deg upright): PASS. Label fully upright, cross right,
  earring right, full-bleed, no border line. The turn ENDS UPRIGHT.
- f385 (K3): PASS-WITH-NOTE. Unchanged from v1 — vinyl up at chest, warm
  satisfied smile, eyes crinkled, stage lights, diary-paper backdrop.
  NOTE: pendant is the silver INGOT here (not K1's rectangular REFINED
  tag); label has garbled pseudo-text, small in frame.
- f528 (cut end): PASS. Unchanged from v1 — softest contented smile,
  half-lidded eyes, vinyl at chest, ingot label, stage lights, audience.
  Warm brown skin holds. No border-line remnant in the surround.

## Flash read (why the bar fails and why the cut still passes)

Only ONE pair is >=20%: f241 at 25.82% (down from v1's 37.88% — the warm
full-color A10-r3 is darker than the v1 pale wash, so the MS→CU step
shrank as a side effect of the skin fix). It is a single step at the Beat
B boundary: a10-r3 warm MS -> K2 black vinyl CU = the konte's CUTAWAY
INSERT, a deliberate editorial cut. It was NOT dulled — dulling it would
mean dulling the cut itself. Every other pair is <20% (next: 15.61% at
f505). There is NO alternating bright/dark pattern anywhere — no strobe.
The strict bar still fails at that one deliberate step, so the tier is
V2-fixed, not V3 — and V3 is blocked on VOX regardless.

## Phase scores (tier = weakest phase)

- Pre-pro: PASS (unchanged v1 PREPRO.md; Round 1 adds a10-r3 + b7-r3 to
  the generation record).
- Genga (keys): PASS — K1/K2/K3 untouched, all eye-gated v1. K2 is the
  strongest single drawing in the cut.
- Douga (cells): PASS — 264 unique drawings, all eye-gated; mouths cycle
  in Beat A, smile arcs in Beat C, label turns in Beat B and now ENDS
  UPRIGHT. Notes: A5 hoodie drift, A8 no-pendant, C1/C5 ingot label, C4
  blank label (all v1 disclosures, untouched).
- Line/color: PASS — ink line holds across grids; skin-tone lock now held
  everywhere (the A10 wash is fixed; the rejected A1 v1 grid stays unused).
- Background: PASS — cells carry their own BG (CUT 103/104/109 precedent);
  BG plate `bg-stage-plate.png` is the continuity record.
- Effects: PASS — none beyond the cutaway insert itself (no fake effects).
- Satsuei (compositing): PASS-WITH-NOTE — image2 fixed-24fps route, no
  concat jitter; Beat B is now full-bleed throughout and matches K2; the
  MS (pillarbox) vs CU (full-bleed) framing split remains by editorial
  cut, disclosed; the panel-border slivers are trimmed out of every cell.
- Sound: SFX STAND-IN ONLY (see below). VOX-TERICO: MISSING_CLIP.
  **This is the phase that blocks V3, and no round can fix it without a
  Terico voice reference.**

## Disclosures (everything the owner should know before judging)

- **VOX-TERICO is MISSING_CLIP.** No held Terico voice reference exists;
  no voice was invented. The thesis line ("this one's for the girl nobody
  knows — and everybody knows.", [ASSUMED] wording per konte) is NOT in
  the audio. Picture + synthesized SFX stand-ins only. V3 stays BLOCKED
  on this until a Terico voice reference lands.
- **SFX are synthesized stand-ins, disclosed:** vinyl crackle (6s,
  brown-noise + pops, f241–384) and audience murmur/walla (6s, band-passed
  noise voices, no words, f385–528). Placement VERIFIED by per-second RMS
  (silence 0–10s, crackle 10–16s, murmur 16–22s) on the re-muxed file.
- **Unique drawings 12.00/sec, 0 holds.** Beat B is 72 drawings for 72
  slots; the turn completes to upright (345deg + 0deg steps added).
- **Beat B turn is STEPPED, not a smooth spin.** Angle-ordered (U -> R45
  -> R90 -> X -> L135 -> L90 -> L45 -> 345deg -> 0deg, 0deg -> 360deg
  clockwise in 9 steps over 6s). The generated angle pool clusters at
  upright/upside-down and has no 135deg intermediates; a smooth 360deg
  turn would jump. Ends upright now; Beat C cuts back to MS.
- **A10-r3 framing note:** slightly tighter than a1–a9 — the vinyl is
  half-cut at the bottom edge and its label is not visible in the 12
  beat-end cells. The label CU is Beat B's job; the beat-end landing reads
  on Terico's face. The r2 alternate (rows 1–2 vinyl half-cut, row 3 full
  vinyl) had a framing pop at f233 and was rejected for consistency.
- **Label continuity:** the MS beats show the show label at small size
  (UNFORTUNATELY HUMAN in C2, silver ingot emblem in C1/C5/C6, blank in
  C4, garbled pseudo-text in K3); the CU (Beat B) reveals the diary-page
  Tammy drawing — the konte's diary-on-objects motif. Same black vinyl,
  different label face per konte (PREPRO reconciliation 3). Not a
  continuity error; disclosed.
- **Wardrobe drift (all disclosed v1, all retained):** A5 grey hoodie under
  the jacket (12 cells); A8 white shirt, no pendant (12 cells); K3/C1/C5/C6
  silver ingot pendant instead of K1's rectangular REFINED tag; A3 pink
  balloon-like foreground audience heads.
- **Skin tone:** warm brown held across all slotted cells, including the
  re-generated A10. The A1 v1 grid (pale/grey skin) stays REJECTED whole.
- **Unused cells (75, SHOW-HIM-EVERYTHING):** v1 17 (A1 v1 c01–c12 skin
  lock, A2 c01 angry face, B1 c03 / B2 c05 / B4 c12 scribbled faces,
  C1 c01 spare) + Round 1 58 (A10 v1 c01–c12 replaced by r3; A10-r2 c01–c12
  vinyl framing pop; B7 c01–c12 label drawing MIRRORED; B7-r2 c01–c12
  label drawn too large for the full-bleed crop; B7-r3 c01–c03, c06–c12
  not picked — c03 is a scribbled/melted face). All in grids/ +
  drawings/douga/cells/, listed in DIFF-REPORT.md.
- **Konte timing reconciliation:** P-031 (f241–384) overlaps the P-030
  vinyl lift — read as a CUTAWAY INSERT (cut to CU at f241, back to MS at
  f385; the lift happens inside the CU). Konte §7's 264 = exactly the
  12/sec house floor. Label: konte says the label IS a diary page; CUT 103's
  label read UNFORTUNATELY HUMAN — diary motif overrides for this cut.
- **Routes (Round 1):** built-in generation, 5 calls (a10-r2, a10-r3,
  b7, b7-r2, b7-r3). No Horde attempt this round (Horde 403 in v1; the
  built-in route is the proven fallback). No purchase, no card.
- **Method:** GENERATED WAY (CUT 101 v4). Separately generated 2D drawings,
  each its own generation, sheet-conditioned, eye-gated. No interpolation,
  no AI inbetweeners, no Blender renders, no PIL composite frames, no
  zoompan. No drift translation (flat cells — a translation would be a pan).
- **Environment:** disk quota wall was LIVE for the whole round (all
  writes to /home/hatch failed "Disk quota exceeded" 02:32–~08:55 CT).
  The round was built in /var/tmp/cut110r1/stage/ (full copy of the cut
  dir) with intermediates in /tmp; nothing was deleted to make room. The
  quota cleared at ~09:00 CT and staging proceeded. Original generation
  files (media-generation-*.png) are in /var/tmp/cut110r1/gen/ and backed
  up to /opt/cut110r1/gen/.

## Files staged (cut110-terico-song/)

- `dreamgirl_ep01_cut110_v1.mp4` (silent, 34,882,841 bytes)
- `dreamgirl_ep01_cut110_v1_sfx.mp4` (SFX mux, 35,002,118 bytes)
- GATE-REPORT.md, DIFF-REPORT.md, FRAME-MAP.md, timesheet.csv, SHA256SUMS
- PREPRO.md, NOTES.md, PROVENANCE.md, README.md
- keys/ (K1/K2/K3), grids/ (28 grids incl. v1 23 + Round 1 5),
  drawings/douga/cells/ (336 cropped cells), bg-stage-plate.png
- Scripts: assemble110.py, crop110.py, detect_borders.py,
  diff_report110.py, frame_map110.py, make_crackle110.py, make_murmur.py
- gate/ (diff-frames 528, eyes 10 v1, eyes-r1 12), stills/ (264),
  frames/ (528 links), sfx/ (2 wavs), overlays/, contact/ (28 sheets)
