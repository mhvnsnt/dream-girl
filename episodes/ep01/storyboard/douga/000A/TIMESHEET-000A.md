# CUT 000A — "The diary opens" — TIMESHEET (v3 — aligned to FRAME-MAP-000A.md)
- Cut: CUT 000A, 12 s, 288 f @ 24 fps. Hands on twos (a new drawing every 2 frames).
- Panels: P-001 + P-002 on main at `episodes/ep01/storyboard/panels/opening/`.
- SINGLE SOURCE OF TRUTH: `FRAME-MAP-000A.md` (kept by the parent). This timesheet
  reports against the map's play order; frames below are derived from map
  positions (position N = frames 2N-1–2N). If this file and the map ever disagree,
  THE MAP WINS.
- Likeness: Tammy V4 sheet of record (warm brown skin LOCKED, coffin nails, stacked
  thin rings, pink diary + white bunny+heart mark). Method: built-in generator,
  V4 sheet + konte text as likeness-only reference. NO Horde, NO interpolation,
  NO RIFE, NO video-gen. VOX-DIARY is owed by the voice-weights lane.

## STANDING OWNER DECISIONS
- MOVEMENT GATE (21:54 CT): every drawing must be a different pose/position —
  real frame-to-frame movement, no 4–5 s holds. The owner is the judge.
- GO-AHEAD (21:59 CT): "Alright, good. Yeah, keep going." L-01–L-03 STAND.
  CUT 000A keeps the SAME look as L-01–L-03 (full-colour style). Do NOT switch
  styles mid-cut. The real-panel re-anchor applies to 000B onward, not here.
- NAIL ALTERNATION = ACCEPTED PATTERN (22:00 CT): blue↔pink in the intro is fun,
  not a defect. Do NOT "fix" the nails. General consistency gate (skin, rings,
  likeness) still stands for other details.
- ROTATION FIX (22:01 CT): L-07 → L-08 jumped 180° with no turn shown. Fix =
  EXACTLY 3 rotation frames R-01/R-02/R-03 inserted BETWEEN L-07 and L-08.
  No R-04 (the grid's 4th cell duplicates L-08's pose — RETIRED, not staged).
- FRAME BOOKKEEPING (22:02 CT): the map is the single source of truth. Resume
  after the rotation is confirmed = L-10. Do NOT re-show L-01–L-09 unless the
  owner asks. Do NOT skip past the resume point. Do NOT lose the insertion.

## COUPLES (map positions, frames, status)
| Couple | Drawings (map #) | Frames | Movement | Status |
|---|---|---|---|---|
| 1 | L-01 (#1), L-02 (#2), L-03 (#3) | f1–6 | Fingers rest → curl under cover → cover lifts. | SHOWN — owner-confirmed 21:59 CT |
| 2 | L-04 (#4), L-05 (#5), L-06 (#6) | f7–12 | Cover swings open; handwritten page revealed. | SHOWN — owner-confirmed 21:59 CT |
| 3 | L-07 (#7), L-08 (#11), L-09 (#12) | f13–14, f21–24 | L-07 front open flat; L-08 back fanned (rotation sits between them — see below). | L-07/L-09 SHOWN — owner-confirmed 21:59 CT; L-08 REPLACED 22:05 CT (see below) |
| R-1 | R-01 (#8), R-02 (#9) | f15–18 | Turn begins: front tilting away → mid-turn ~90°, spine edge-on. | STAGED — lane-gated, awaiting owner |
| R-2 | R-03 (#10) | f19–20 | Turn nearly complete: back cover coming into view, pages fanning. | STAGED — lane-gated, awaiting owner |
| 4 | L-10 (#13), L-11 (#14), L-12 (#15) | f25–30 | Lift closes: fan → open spread, hands settle. NOTE: L-11→L-12 is a settle (small thumb move only). | NOT YET SHOWN — lane-gated, local only |
| 5 | S-01 (#16), S-02 (#17), S-03 (#18) | f31–36 | Settle: pages flutter → page drops → thumb strokes edge. | NOT YET SHOWN — lane-gated, local only |

## ROTATION GATE (lane own-eyes, 22:03 CT)
- R-01: front open spread, book tilted, pages starting to angle away — small first
  step from L-07, reads as the turn beginning. PASS.
- R-02: book edge-on, spine vertical centre, pages fanning up-left, pink covers
  both sides, bunny emblem on the right cover — the clear ~90° mid-turn. PASS.
- R-03: back cover angled into view (3/4), bunny emblem, pages fanned — lands just
  short of L-08's straight-on back view. PASS. The turn now reads
  L-07 → R-01 → R-02 → R-03 → L-08 with no teleport.
- R-04: RETIRED — near-duplicate of R-03 and of L-08. Not in the map, not staged.
  Local file kept only: `cells/rotation/R-04.jpg` (197,522 B, unused).

## L-08 REPLACEMENT GATE (owner correction 22:05 CT, lane own-eyes 22:06 CT)
- Problem: old L-08's spine was the big pink vertical band dominating the centre;
  pages fanned up from it like a peacock tail; the spine read as pages, not a turn.
- Fix: new L-08 is a 3/4 FRONT view — front cover at an angle with the bunny+heart
  emblem, pages fanned up, spine a THIN edge at the side (centre-bottom), back
  mostly turned away. Two variants generated; variant A REJECTED (spine still a
  wide diagonal band — same defect class); variant B CHOSEN.
- Variant B gate: PASS. Front visible at an angle with emblem; spine thin, does not
  dominate, does not read as pages; hands/rings/skin hold; nail alternation per the
  accepted intro pattern. Continuity: R-03 (back cover coming in) → new L-08
  (3/4 front, fan up) → L-09 (back fan) — fan stays up, hands stay, book stays.
- Files: new `cells/lift/L-08.jpg` (694,016 B, sha256 c7be055e7d7eb7041ea755f22a7768569c80c0f57784544ddc71fc1caed9dc1e);
  old kept as `cells/lift/L-08-OLD-REPLACED.jpg` (71,366 B); variant A unused as
  `cells/lift/L-08-v2-A-UNUSED.jpg` (610,340 B). Branch path unchanged:
  `episodes/ep01/storyboard/douga/000A/000A-L08-f021-022.jpg` (same slot, map #11).

## COUNTS
- Usable 26/176 + 3 rotation = 29/176 for CUT 000A (§7: 144 char + 32 FX).
  Do NOT claim 176 individually generated frames.
- Staged on branch `cuts/cut000a-douga` after this delivery: L-01–L-09 + R-01–R-03
  (12 drawings) + FRAME-MAP-000A.md + this TIMESHEET-000A.md.
- Local cell inventory: lift 12, rotation 3 (+1 retired), settle 12, draw-on 8
  (D-01–D-04 usable; D-05–D-08 excluded — black-hair drift), FX 12, heroes/plates 5.
- RESUME POINT: L-10 (map #13). Next after that: L-11, L-12, then settle S-01–S-12,
  then draw-on + FX. Next scene after CUT 000A: CUT 000B (220 fresh), anchored on
  the real panels from the start.
