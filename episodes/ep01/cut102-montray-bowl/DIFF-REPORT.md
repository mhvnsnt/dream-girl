# DIFF-REPORT — CUT 102 (all unused / banked cells, SHOW-HIM-EVERYTHING)
Every cell generated for this cut is retained on disk under grids/cells/ and
staged to the branch. Nothing was silently discarded. The owner's call which
cells are rejected, not the lane's. Unused = generated but not in the 480f
assembly. Banked = usable spare, not needed for the 264 count.

## UNUSED — failed the gate for the cut (owner sees with honest read)
| Cell | Reason |
|---|---|
| G03 c01–c02 | BLACK PANTS — trick-look bleed into teacher look; neither canon outfit |
| G-A-r2 c01–c02 | Step-on repeat — board leaning, not under both feet |
| G05 c01–c02 | Step-on repeat (full-grid reference anchor) |
| G07 c01–c02 | Step-on repeat |
| G08 c01–c02 | Step-on repeat |
| G12 c06–c08 | Board MISSING — feet dangling, reads as a jump not a skate trick |
| G13 c05 | Board MISSING |
| G14 c05 | Jumpsuit top CLOSED — wardrobe break (neither canon outfit) |
| G14 c09 | CAP OFF — bare head; gate-check #1 violation |
| G18 c01 | "WHOAH!" text drawn in frame — konte has no on-screen text |
| G22 c11 | BACK VIEW — no face mid-sequence, continuity break |
| G10 c01–c12 | Cap PLAIN WHITE, no CHAMPIONS text (all 12) — text vanishes vs every other Beat B cell; superseded by G-B-r2 |
| G04 c05–c11 | Tight-MS spares — board below frame line for 14 frames + panel-border remnant strip (own-eyes catch on v2 assembly f109); superseded by G-B-r2b |
| G-EF-r2 c12 | CLOSE-UP thumbs-up portrait, no board, no full body — framing break in a twos run (nice still on its own) |

## BANKED SPARES — usable, surplus to the 264 count
| Cells | Notes |
|---|---|
| G-A-r2 c12 | Beat A stance spare |
| G-B-r2 c12 | Beat B stance spare, CHAMPIONS cap legible |
| G-B-r2b c08–c12 (5) | Beat B stance spares, board visible |
| G-C-r2 c05–c12 (8) | Rise/air spares; c05 has tiny gibberish text fragment under board |
| G-D-r2 c04–c12 (9) | Descent spares |
| G-EF-r2 c02–c08 + c10–c11 (9) | Landing-roll + roll-away spares; c05 cap text clipped "CHAMPI" |
| G14 c12 | Air spare — clean (cap on, board under feet); surplus only because CD/EF reports count G14 as 9 of 10 listed cells (see assemble.py note) |

## IN THE CUT — 264 unique drawings
A 48 (G01–G04 + G-A-r2) | B 72 (G-B-r2b + G05–G09 + G-B-r2) |
C 36 (G11–G13 + G-C-r2) | D 36 (G14 + G15–G16 + G-D-r2) |
E 48 on ONES (G17–G20 + G-EF-r2 c01) | F 24 (G21–G22 + G-EF-r2 c09).
Assembly: assemble.py (frame map) → cut102.mp4, 480f @24fps, 20.0s,
264 drawings = 13.2 drawings/sec (measured from the assembled file).
