# Ozzie Transformation v3 — Frame Map (single source of truth)

288f @ 24fps, 12.0s, 1280x1280. All 2D, approved grid way. No Blender, no rig, no piece moves, no static hold longer than 12f.

| Beat | Frames | Cells | Timing | Source | Notes |
|---|---|---|---|---|---|
| A — B&W base front | f1–36 | grid-a c01–c12 | 3s | KEEP (v2) | B&W base, durag, bare chest |
| B — TQ unfurl | f37–60 | grid-b-r2 c07–c12 | 4s | KEEP (v2) | Mane moderate → full |
| TQ — TQ return | f61–84 | grid-tq-v3 c01–c12 | 2s | FRESH (v3 lane) | Wig settled, walking |
| E — front return | f85–108 | grid-e-r2 (v2) c01–c12 | 2s | DECISION | v2 E-r2 PASS 12/12 for this exact beat; grid cells, not a pasted clip segment |
| F — hat-in | f109–132 | grid-f (turn-1) c01,c02,c03,c06,c09,c10,c11,c12 | 3s | KEEP (v2) | 8 usable of 12 (c04,c05,c07,c08 busts, UNUSED). **Full-size gate: 0/8 full-body — all busts/thigh/shin-cuts.** Same F beat from v2; owner saw it, said 5–7s was good. Medium-shot hat-in beat, disclosed. |
| G — Beauway front | f133–168 | grid-g c01–c12 | 3s | KEEP (v2) | Scream tee + hat. **Full-size gate: 4/12 full-body (c01, c10, c11, c12); 8 shin-cuts (c02–c09).** Same G beat from v2; owner saw it, said 5–7s was good. Disclosed. |
| Z1 — zombie change 1 | f169–192 | grid-z1-r2 11 cells + turn-1 Z1 c05 | 2s | FRESH (v3) | Greying begins. Z1-r2 c04 is a THIGH-CUT (REJECTED, UNUSED); turn-1 Z1 c05 fills the slot. **Full-size gate: 6/12 clearly full-body (c01,c02,c03,c10,c11,c12), 1 borderline (turn-1 c05), 5 shin-cuts (c05,c06,c07,c08,c09 — middle of beat).** Disclosed. |
| Z2 — zombie change 2 | f193–216 | grid-z2-v3 c01–c12 | 2s | FRESH (v3) | Greying progresses. **Full-size gate: 9/12 full-body, 3 shin-cuts (c03,c05,c06).** Disclosed. |
| Z3 — zombie change 3 | f217–240 | grid-z3-v3 c01–c12 | 2s | FRESH (v3) | Full zombie. **Full-size gate: 8/12 full-body, 4 shin-cuts (c01,c03,c05,c06).** Disclosed. |
| C — Grid C zombie motion | f241–276 | grid-c c01–c12 | 3s | KEEP (v1) | The approved ending. Ghostface mask face (canon). Dusty-rose background (Grid C canon, not diary pink). |
| Hold — closing hold | f277–288 | grid-c c12 | 12f | KEEP (v1) | At the 12f limit. |

**Drawings:** 110. **DPS:** 110/12 = 9.17 (below the 12 floor — B has 6, F has 8, structural, disclosed).
**Safety:** PASS (WCAG 2.3.1 + Japan broadcast, 0 red flashes). **Tier:** V2 (honest).
**Clip:** ozzie-transformation-v3.mp4, 6,240,669 B, sha256 8ff17c5a25cc04fb721c4d5758d6fa8bad92d772014c94d5844e412285a368c6.
**Assembler:** assemble_v3_symlink.py (symlink + image2 — the rawvideo pipe fails under memory pressure, ffmpeg rc=134).

## Gating lesson (hard, re-learned in v3)
Grid-scale AND 320px contact-sheet gating OVERCOUNT massively. 320px thumbnails cannot distinguish "boots visible" from "dark cargos ending at the frame edge." Only FULL-SIZE (640px+) cropped-cell reads are authoritative. Z1-r2 went from "11/12" (320px) to 6/12 (640px). G went from "PASS 12/12" to 4/12. F went from "8 usable" to 0/8. Every future gate must read cells at full size.
