# FRAME MAP — BOOCHIE SWORD SCENE v2-FIXED (48fps, face runs stretched to 42f)

The owner's fix for v2 (11:41 CT Nov 12): "feels like it's on fast forward… his face
and his head is doing so many expressions per second… slideshow on fast forward times ten."
Body/sword speed was GOOD — do not slow the swing; only FACE + EFFECTS needed more frames.
v2-fixed keeps ALL 164 v2 drawings playing 1 frame each (body on ones, 43.9 dps preserved)
and inserts 135 NEW locked-face body drawings so every expression run holds 42f.

Clip: proof/boochie-sword-v2-fixed-48fps.mp4 — 462f / 9.625s @48fps, 1280×1280.
Unique drawings: 433 (154 v2 + 135 new F + 144 DVF). Clip dps 45.0; body dps 47.2.
(The SEQ references 437 file paths, but 4 v2 cells are byte-identical to their
predecessor — honest holds M-131/M-147/M-150/M-154, found in v2's own gate —
and M-095 no longer plays (round 2: replaced by M-096 held 2f at f337–338).)
v1 stays the approved version on main. v3 stays as-is. This makes TWO sword cuts.

## ROUND 2 (quality-loop redo, LAST automatic round — 17:31 CT Nov 12)
- GAP: f337 (M-095, first frame of B FIERCE) was a FULL SMILE, not "slight" —
  B FIERCE was 41f fierce + 1f smile, short of its own 42f face-run gate.
- FIX: f337 now plays M-096 (the f338 fierce drawing) — M-096 held 2f
  (f337–338). M-095 leaves the play order; its file stays on disk as UNUSED
  reference. All other 433 drawings untouched. f11 (slight smile + framing
  pop) NOT touched — out of scope.
- COUNTS: unique 434 → 433, clip dps 45.1 → 45.0, body dps 47.3 → 47.2.
  All face runs still exactly 42f; B FIERCE now 42f fierce.
- HONEST LIMIT (carried): this single-cell swap does NOT reach V3. Pixel-locked
  faces within runs, compositing, and the head-anchoring/easing/rest defects
  (FLOW-DIAGNOSIS.md) require a rebuild — an owner call, not this lane.

## THE FIX (vs v2)
- **FACE RUNS STRETCHED TO 42f.** Every expression run holds exactly 42f @48fps — the
  researched gate minimum (shortest hold measured in real anime anywhere; full-expression
  holds run 58–226f @48fps). v2's runs were 9–38f (longest 38f, most 9–22f) — below the bar.
  v3's 24f holds are also below it — do NOT use v3's numbers here.
- **NEW DRAWINGS, NOT DEAD HOLDS.** Every inserted frame is a UNIQUE drawing (locked face,
  body = the run's natural follow-through: arc continuing, robe/hair settling, stance
  shifting, recovery step). No frozen frames.
- **WRONG CELLS REPLACED.** M-011/M-012 (2f toothy grin in the middle of the wind-up) replaced
  by F-AF-R-01/02 (focused wind-up grip). M-076/M-077/M-078 (BROKEN SPLIT CELLS — each showed
  the bottom half of one panel stacked over the top half of the next; the v2 split mis-cut
  G-A7R rows 3–4) replaced by F-AG-R-01/02/03 (front-facing, hand on hilt, katana sheathed,
  matching M-075).
- **TRUE CLOCKWISE LOGO SPIN.** v2's divider TUMBLED (verified own-eyes: D-001 upright 0°,
  D-006 ~35° clockwise, D-012 ~60° clockwise — not monotonic). v2-fixed builds a computed
  clockwise spin: 360° at 120°/s (37% slower than v2's 190°/s, inside the owner's 25–50%
  range) = 144 unique DVF cells, 2.5°/frame, landing upright on a 24f hold.
- **BODY SPEED UNCHANGED.** All v2 drawings play 1f each. The swing is as fast as v2.

## HONEST LIMIT (do not hide)
Within a run, the OLD v2 cells' faces still micro-vary (head jumps position/angle/size
every frame — the v2 face-diff measurement: ZERO face-hold runs except 4 honest holds).
The new locked-face drawings anchor each run and the run is now long enough to read one
expression, but the old portion of a run is not pixel-identical the way a fully rebuilt cut
would be. If the owner wants faces pixel-locked, that is a rebuild, not a fix.
Also: AF1/AF2 open with a 3-panel slight smile (K-01's own face) before settling to flat
focused — the same micro-variation the v2 run already has (M-001 smiles, M-002–010
focused). The run reads one calm focused expression family.

## FACE-EXPRESSION RUNS (each exactly 42f @48fps = 0.875s)
| Beat | Frames | Expression | Composition |
|---|---|---|---|
| A wind-up | f1–42 | FOCUSED | M-001..010 (10) + F-AF-R-01/02 (2) + F-AF-01..30 (30) |
| A slash | f43–84 | FIERCE | M-013..044 (32) + F-AFI-01..10 (10) |
| A settle | f85–126 | GRIN | M-045..075 (31) + F-AG-R-01..03 (3) + M-079..082 (4) + F-AG-01..04 (4) |
| B wind-up | f295–336 | FOCUSED | M-083..094 (12) + F-BFO-01..30 (30) |
| B spin | f337–378 | FIERCE | M-096 held 2f (f337–338, round-2 replacement for the smiling M-095) + M-097..105 (9) + F-BF-01..31 (31) |
| B second slash | f379–420 | GRIN | M-106..142 (37) + F-BG-01..05 (5) |
| B close | f421–462 | SCHEMING | M-143..164 (22) + F-BS-01..20 (20) |

## DIVIDER (f127–294, 168f)
| Frames | Cells | Content |
|---|---|---|
| f127–270 | DVF-001..144 (1f each) | Logo spins TRUE clockwise, 0°→357.5° in 2.5° steps, 120°/s |
| f271–294 | DVF-001 × 24f | Landing hold, upright, 24f |

## BEAT A — THE DRAW (f1–126)
| Frames | Cells | Face | Content |
|---|---|---|---|
| f1–10 | M-001..M-010 | FOCUSED | Wind-up, hand to hilt (M-001 1f smile opens, merges into focused) |
| f11–12 | F-AF-R-01..02 | FOCUSED | Replacements for the wrong-grin M-011/012 — wind-up grip, blade half-drawn |
| f13–42 | F-AF-01..F-AF-30 | FOCUSED | Wind-up deepening, grip tightening, blade drawing further, robe lifting |
| f43–74 | M-013..M-044 | FIERCE | The slash, 32f of v2 fierce |
| f75–84 | F-AFI-01..F-AFI-10 | FIERCE | Follow-through after the slash, arc completing, stance shifting forward |
| f85–115 | M-045..M-075 | GRIN | Settle, 31f of v2 grin (M-075 clean grin hero) |
| f116–118 | F-AG-R-01..03 | GRIN | Replacements for broken split cells M-076/77/78 — hand on hilt, sheathed |
| f119–122 | M-079..M-082 | GRIN | v2 grin continues |
| f123–126 | F-AG-01..F-AG-04 | GRIN | Sheathing the katana, stance easing, grin holding into the divider |

## BEAT B — THE ROBE (f295–462)
| Frames | Cells | Face | Content |
|---|---|---|---|
| f295–306 | M-083..M-094 | FOCUSED | Wind-up, 12f of v2 focused |
| f307–336 | F-BFO-01..F-BFO-30 | FOCUSED | Coil building, robe lifting to full height, hand gripping hilt |
| f337–347 | M-096 ×2 + M-097..M-105 | FIERCE | Spin begins — f337 is the round-2 replacement (M-096 held 2f, fierce); the old M-095 (1f smile) no longer plays |
| f348–378 | F-BF-01..F-BF-31 | FIERCE | Follow-through, charging/lunging slashes, blade lowering, stance squaring |
| f379–415 | M-106..M-142 | GRIN | Second slash, 37f of v2 grin |
| f416–420 | F-BG-01..F-BG-05 | GRIN | Slash settling into standing sheathed, grin holding |
| f421–442 | M-143..M-164 | SCHEMING | Close, 22f of v2 scheming |
| f443–462 | F-BS-01..F-BS-20 | SCHEMING | Settle at rest (f443–456 wide, hand on hilt; f457–462 close-up push-in on his face to end the cut) |

## GENERATION RECORD (17 grids, 135 cells kept)
| Grid | Kept | Rejected / unused (reason) |
|---|---|---|
| BF1 | 9 (F-BF-01..09) | panels 10–12 (face eases to grin) |
| BF2 | 8 (F-BF-10..17) | panels 9–12 (face eases to slight smile) |
| BFO1 | 12 (F-BFO-01..12) | — |
| BFO2 | 12 (F-BFO-13..24) | — |
| BF3 | 6 (F-BF-18..23) | panels 7–12 (face eases + standing reset) |
| BFO3 | 0 | WHOLE GRID — hair drift (small braided cap on shaved head, not K-01) |
| AF1 | 12 (F-AF-R-01/02 + F-AF-01..10) | — |
| AF2 | 12 (F-AF-11..22) | — |
| BFO3R | 6 (F-BFO-25..30) | panels 7–12 (spin swirl already covered by B FIERCE run) |
| AF3 | 8 (F-AF-23..30, panels 5–12) | panels 1–4 (near-static sheathed reset, backward jump) |
| AFI1 | 8 (F-AFI-01..08) | panels 4,7,10,12 (grin/smile leaks) |
| AG1 | 7 (F-AG-R-01..03 + F-AG-01..04) | panels 8–12 (near-static standing repeats) |
| BG1 | 5 (F-BG-01..05, panels 8–12) | panels 1–7 (mid-slash + standing reset, backward jump) |
| BS1 | 12 (F-BS-01..06 + F-BS-15..20) | — (panels 1–6 close-ups used as the cut's final push-in) |
| BS2 | 8 (F-BS-07..14) | panels 1,5 (arms crossed), 4 (close-up), 8 (hand on chest) |
| BF4 | 4 (F-BF-24..27) | panels 5–12 (face eases to calm standing) |
| AFI2 | 2 (F-AFI-09..10) | panels 3–12 (grin/smile leaks) |
| BF5 | 0 | panels 1–2 split then DISCARDED (grid was 1120×2240, cells 348×523 wrong aspect); panels 3–12 (smile leaks) |
| BF6 | 4 (F-BF-28..31) | panel 1 (slight smile), panels 6–12 (unused spares) |

Pattern learned: in "final settle" prompts the generator settles the FACE too — the anti-ease
line does not hold the tail. "Continuing assault" + M-095 anchor (not M-105, which itself
smirks) fixed it in BF6 (11/12 fierce). The generator's grin prior keeps leaking into
FIERCE grids — every fierce grid needs a panel-by-panel gate.
