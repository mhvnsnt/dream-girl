# NIGHTLIFE LIGHTING DEMOS — Dream Girl

**Lane:** nightlife-demo-20261112. **Branch:** `tools/nightlife-lighting` (no merge, no PR).
**Plate:** Valerie r2 clip1 rooftop (`valerie-007-r2-clip1-rooftop.mp4`, 1280x1280, 24fps, 88 frames, 3.667s).
**Base system:** F-I2 night grade + PROVISIONAL LUT-12 33^3 (template, NOT final, per M11) + AO layer
(rooftop row: band 12px, contact 2px, 18%/25% multiply, + floor-join AO) + pink-sky steady practical +
brights-only bloom (0.72 + 0.88 hot core) + haze (2 parallel shafts, cyan 0.28 + pink 0.12, mask-interrupted)
+ skin-protect + V3 rim. Pipeline code: `demos/nightlife_demo.py`, `demos/build_demos2.py`.

## Demo 1 — Night shot (`night-shot/`)

Full lighting system on the real plate: stills before/after (t=0.5s) + the whole 3.667s clip.

- `night-shot-before.png` (1,372,812) / `night-shot-after.png` (1,700,747)
- `night-shot.mp4` (4,869,463) — 88 frames, 24fps
- `night-shot-safety.json` — **PASS**: WCAG PASS, Japan PASS, general flashes 1/s max (2 total), red 0/s, longest run 0.0s
- `night-shot.json` — layer list + safety

**Own-eyes gate: PASS** (provisional look-dev). Likeness holds; skin patch
(132.6,79.7,61.7) -> (108.8,63.8,73.2) — darker + cooler, never lightened; house pair visible
(hot-pink sky + cyan rim); rim separates her from the dark city; boots grounded.
**Limit:** haze shafts read weakly on this light-sky plate (Screen over a light sky).

## Demo 2 — Beat-synced club colour change (`beat-sync-club/`)

124 BPM, 4-bar groove, 7.75s, 186 frames. PINK bars 1-2 (0-3.87s) -> CYAN bars 3-4 (3.87-7.74s),
0.5s smoothstep crossfade on the bar line. Per-beat pulse +/-15% (intensity only), moving-head beam
sweeping left->right (position only), rim re-colours with the key, AO constant, practicals steady
(pink sky). Source is a ping-pong loop of the 88-frame clip (0..87, 86..1, 0..11) — no hard jump cut;
set + character constant, only the light moves. Colour-change rate 0.129/s (<= 0.5/s spec).
No strobe, no red, no white hit.

- `beat-sync-club.mp4` (9,797,406) — 186 frames, 24fps
- `club-pink-t1.0s.png` / `club-crossfade-t3.87s.png` / `club-cyan-t6.0s.png` (stills)
- `beat-sync-club-safety.json` — **PASS**: WCAG PASS, Japan PASS, general flashes 2/s max (4 total),
  red 0/s, longest run 0.0s
- `beat-sync-club.json` — timeline + invariants

**Own-eyes gate: PASS.** Pink vs cyan read as different LIGHTS on the same set/character;
crossfade shows the blend; character readable through every colour; AO/depth stable while colour moves.
**Limits:** (a) rim at 0.9 gain traces interior mask gaps on close-ups (white squiggles between the
legs under the skirt in the crossfade close-up — rim-light behaviour; build lane should gate
interior-gap rim or lower close-up gain); (b) wash is uniform (no directional falloff) — the
"light not filter" read leans on the rim + beam + steady pink-sky practical; (c) the beam sweep is
subtle in stills, reads in motion.

## The rectangle hunt (fixed, not shipped)

Own-eyes review caught a white rectangle on close-up frames. Root cause: the (~mask)-stencilled
shaft/beam layers turned on/off across the mask's rectangular railing-cut step (the port lane's
cut is tuned for ONE plate frame; the camera moves). Fix: dual masks — `mask_cut` (rim-only) +
`mask_full` (true silhouette) for AO/sky/shafts/beam stencils — plus rim suppression on the cut
edges (verified 0 bright rim pixels in the cut bands). Remaining white lines are real edges
(source rooftop ledge, silhouette rim, inter-leg gap rim), not fake geometry.
