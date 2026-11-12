# CUT 000A — "The diary opens" — TIMESHEET (v1, first couple only)
- Cut: CUT 000A, 12 s, 288 f @ 24 fps. Hands on twos (12 drawings/s), paper/FX on threes.
- Panels: P-001 (diary opens, ECU hands) + P-002 (diary page / tiny Tammy at desk).
- Keyframes on main: `episodes/ep01/storyboard/panels/opening/P-001.jpg`,
  `episodes/ep01/storyboard/panels/opening/P-002.jpg`
  (local copies viewed 2026-11-11 in `~/workspace/_storyboard-all-20261111/panels/`).
- Likeness: Tammy V4 sheet of record (warm brown skin LOCKED, coffin nails pink one
  hand / blue the other, stacked thin rings, spiked choker, pink diary + white
  bunny+heart mark). Method: built-in generator, panels + V4 sheet as
  likeness-only reference. NO Horde, NO interpolation, NO RIFE, NO video-gen.
- VOX-DIARY: OWED by the voice-weights lane. Visual only.

## DELIVERY GATE — MOVEMENT (owner 21:54 CT)
- Deliveries go a COUPLE at a time (2–3 drawings). The owner confirms each couple
  is REAL movement before the next couple is generated. A drawing that does not
  move the figure from the previous drawing is a hold, not an inbetween, and is
  redrawn, not passed. Timing is on twos: a new drawing every 2 frames.
- THIS DELIVERY = COUPLE 1 (3 drawings). Status: STAGED, awaiting owner
  movement confirmation. Do NOT generate Couple 2 until confirmed.

## COUPLE 1 — fingers lifting the cover, head of the arc (f1–6)
| File | Frames | Drawing | Movement from previous |
|---|---|---|---|
| `000A-L01-f001-002.jpg` | f1–2 | Fingers rest flat on the closed pink diary; bunny+heart emblem centred; both hands settled. | Start pose (from P-001 keyframe). |
| `000A-L02-f003-004.jpg` | f3–4 | Right thumb + fingers curl under the cover edge; cover's right edge lifts, page block shows beneath; diary tilts. | REAL: fingers curl, cover edge lifts, page block appears. |
| `000A-L03-f005-006.jpg` | f5–6 | Cover lifts further along the whole right edge; right-hand fingers reposition under the cover; left hand shifts. | REAL: cover rises further, fingers reposition, more page block visible. |

- Own-eyes gate (accuracy + likeness): PASS. Warm brown skin holds in all three;
  stacked rings hold; bunny+heart emblem + pink cover hold; diary + page block read.
- KNOWN DRIFT (disclosed, owner's call): nail-colour assignment drifts — L01/L02
  read all-pink nails; L03 shows blue nails on the left hand + right thumb. Pink
  AND blue are present in L03 and the skin/rings/emblem anchors never break
  (§0.4: drift acceptable, broken anchor is not). If the owner wants the
  pink-left/blue-right assignment pinned per hand, L02/L03 get redrawn with it
  pinned before Couple 2.
- Frame accounting: this couple covers f1–6. The full f1–96 lift beat needs
  48 drawings on twos; the remaining poses are QUEUED, not generated, until
  the owner confirms movement on this couple. §7 total for CUT 000A is 176
  (144 char + 32 FX); staged so far in this delivery: 3 char, 0 FX.
- Staged from (local workdir): `~/workspace/_cut000a-douga-20261111/cells/lift/`
  L-01.jpg (57,966 B, sha256 a8f75ca6…), L-02.jpg (61,040 B, sha256 e1cd2457…),
  L-03.jpg (62,396 B, sha256 65ed047d…). Full SHAs in CHECKPOINT.md.
- NEXT COUPLE (queued, NOT started): L04–L06 (f7–12), same lift arc.
- NEXT SCENE after CUT 000A is gated: CUT 000B (P-003–P-005, 15 s, 220 fresh).
  Whole-Opening scope (owner 21:52 CT): 000A–000F, 842 drawings, 830 inbetweens.
