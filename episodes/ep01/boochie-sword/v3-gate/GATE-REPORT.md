# CLIP GATE REPORT — BOOCHIE SWORD v3 (48fps, face-locked)

Clip: proof/boochie-sword-v3-48fps.mp4 — 346f / 7.208s / 1280x1280 / 48fps /
10,881,987 B / sha256 0a0779662557944ad49041b5b15fa9394c154f992892329bfcf0cfdeb9079704.
Verified: ffprobe 346f, 48fps, 7.208333s; ffmpeg full decode exit 0, no errors.
Assembly: assemble-sword-v3.py (play order per FRAME-MAP-BOOCHIE-SWORD-V3.md,
repaired Beat B numbers). 15 gate frames read own-eyes (proof/v3-gate/).

## GATE VERDICT: 15/15 PASS

### Beat A — THE DRAW
- f25 SNAP PASS: blade out, flash sparkle, speed lines. Fierce face. Hair tight
  compact curly/dreaded mohawk, short sides. Glasses, cross earring, chains +
  cross, dragon jacket pattern, striped shirt, pouch. No drift.
- f44 ARC PEAK PASS: blade raised high, robe billows wide with dragon pattern,
  hair stays tight compact — the SW-07 equivalent, hair CORRECT. Fierce face.
  Glasses, cross pendant, chains, striped shirt, pouch. Robe flows, hair does not.
- f67 SWEEP PASS: sweep down, blade diagonal with motion lines, impact burst at
  bottom. GRIN face (changed at the f66→f67 boundary, correct). Hair tight
  compact. Glasses, cross earring, chains + cross, dragon jacket, striped shirt.
  Both hands on katana.
- f91/f100/f132 HERO HOLD A PASS: scheming smirk (closed-lip, sly, half-lidded,
  looking at viewer), front-facing, hand on hilt, katana sheathed diagonal. Hair
  big curly mass in-family with K-01 (ears visible, defined clumps). The
  fallback picture reads as the hero hold and is consistent with the B hero.
  f91 = f132 pixel-identical — a TRUE 42f hold. Disclosed: the small crossbody
  bag is present (a v2 drawing accessory, not in the sheet).

### Divider — LOGO SPIN
- f157 MID-SPIN PASS: bunny+heart logo tilted mid-swing, clean pink field, no
  white line, no seam, no diagonal.
- f181 LANDING HOLD PASS: logo upright, centered, readable, clean pink field.
  The logo LANDED and sits still.
- Spin numbers (from the computed construction, build_divider_v3.py): 100°/s
  average = 47% slower than v2's 190°/s (owner range 25–50%, at the 50% end);
  peak step 6.83°/drawing = 3.41°/frame (v2 worst 22.5°/drawing = 11.25°/frame);
  landing hold 24f (0.5s, top of the owner's 12–24f range). Gate: 25–50% slower
  AND smoother AND a landing hold — all three met.

### Beat B — THE ROBE
- f237 SPIN SNAP PASS: robe flares wide both sides like wings, dragon pattern
  visible in the flare, hair tight compact (slight sweep with the spin — wind,
  not drift). Fierce face. Glasses, cross pendant, chains, striped shirt, pouch,
  katana sheathed at waist with tassels. Speed lines radiating.
- f259 SLASH PASS: big circular slash arc, blade sweeping across, fierce face,
  hair tight compact, robe flowing, dragon pattern, speed lines.
- f271 BILLOW PASS: katana high in right hand, robe at full billow both sides,
  swirl lines around him. GRIN face (changed at the f270→f271 boundary,
  correct). Hair tight compact. Glasses, cross pendant, chains, striped shirt,
  pouch.
- f298 STANCE PASS: front-facing medium shot, grin face, blade SHEATHED at waist
  (hilt at pouch, no blade out), hand on hilt. Hair tight compact. Glasses,
  cross earrings, chains + cross, dragon jacket, striped shirt, pouch.
- f299 SHEATH START PASS — WATCH ITEM CLEARED: hand grips the hilt, blade
  sliding INTO the sheath mouth. At 48fps it reads as the sheathing hand motion,
  not a pop from f298. Grin face locked across both. The blade reads sheathed in
  f298 and entering in f299 — the sheathing action, as designed.
- f305/f346 HERO HOLD B PASS: arms crossed, robe flaring, sly closed-lip smirk,
  half-lidded, katana sheathed diagonal with tassels, front-facing. Portrait
  framing (narrower cell, wider pink side bars) reads as a portrait hero shot,
  as designed. f305 = f346 pixel-identical — a TRUE 42f hold.

## Disclosed minors (not defects)
- (a) The drawn blade + the sheathed katana at the waist are both visible in
  several action frames (f44, f259, f271) — reads busy but consistent with the
  sheet (katana worn at waist); v1 and v2 had the same property and were approved.
- (b) f44/f271 framing wider/full-body — dynamic action language, same as v1.
- (c) The fallback hero hold carries the small crossbody bag (v2 drawing
  accessory). The owner judges it in motion.
- (d) The face-run summary table in FRAME-MAP-BOOCHIE-SWORD-V3.md lists Beat B
  runs with pre-shift frame numbers (f157–298); the actual runs are f205–346.
  The play-order table is correct; only the summary table is stale.

## Numbers (measured from the actual files)
- Unique drawings: 129 (141 cell files − 12 divider return-leg repeats).
  DPS: 129 / 7.208s = **17.9 dps** (forecast was 19.6 — counted all 24 divider
  cells as unique; the honest number is 17.9, see DPS-REPORT-v3.md).
- Face holds: A 24/42/24/42f, B 24/42/34/42f — all ≥24f, keys 42f.
  All 10 holds verified pixel-identical. Face changes ONLY at the six beat
  boundaries (verified by frame hash). See FACE-LOCK-REPORT-v3.md.
- Effects: E1 14f, E2 6f, E3 22f, E4 22f, E5 14f, E6 72f — all ≥6f.
- Logo spin: 100°/s (47% slower than v2), peak step 3.41°/frame, landing hold 24f.
