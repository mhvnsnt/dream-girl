# STATUS: REJECTED + UNUSED (owner 2026-11-13 00:25 CT)

v3.1 is REJECTED and UNUSED. Do not use in the intro. v3 (commit 5db4cfb3) is the approved version of record — "We can just use this one for now" (owner 00:26 CT).

Owner's words on the rejection: "Keep that as rejected ind unused, ur getting sloppy."

What v3.1 was (recorded, not used):
- B went from 6 to 12 drawings, the mane unfurl reads moderate to full to fullest.
- F went from 8 to 12, hat high to hand on the brim to the big grin settle.
- Nothing else moved.
- Honest part, it's 10.0 not 12. B and F only span 48 frames, so they max out at 24 drawings on twos. Getting to 12 overall would mean lifting A and G and C too, that's a separate order if you want it.
- And F is still a medium shot, no full body, the hat needs the room above his head.

---

# Ozzie Transformation v3.1 — Frame Map (single source of truth)

288f @ 24fps, 12.0s, 1280x1280. All 2D, approved grid way. No Blender, no rig, no piece moves, no static hold longer than 12f. v3.1 = v3 + more dps on B and F (owner direction 2026-11-13 00:13 CT). v3 stands approved (❤️); this is a new improvement, not a redo.

| Beat | Frames | Cells | Timing | Source | Notes |
|---|---|---|---|---|---|
| A — B&W base front | f1–36 | grid-a c01–c12 | 3s | KEEP (v3) | B&W base, durag, bare chest |
| B — TQ unfurl | f37–60 | 12 on 2s | 2s | 6 KEEP (B-r2 c07–c12) + 6 NEW (B1 c02, B2 c11, B2 c02, B1 c08, B1 c11, B2 c06) | Interleaved by mane state moderate→full. All 12 full-body, boots visible (full-size gate). View note: 3 of the 6 new cells are FRONT-facing (B1 c08, c11; B2 c06) vs the beat's TQ — the mane unfurl dominates, reads as a slight turn, disclosed. |
| TQ — TQ return | f61–84 | grid-tq-v3 c01–c12 | 2s | KEEP (v3) | Wig settled, walking. Pink-rectangle-inset defect (v3). |
| E — front return | f85–108 | grid-e-r2 (v2) c01–c12 | 2s | KEEP (v3) | Panel-border bleed at bottom (v3). |
| F — hat-in | f109–132 | 12 on 2s | 2s | 8 KEEP (grid-f c01,c02,c03,c06,c09,c10,c11,c12) + 4 NEW (F2 c01, F2 c04, F1 c07, F2 c08) | Interleaved by hat progression high→on→crossed. Medium-shot beat by design (v3 gate 0/8 full-body; owner accepted in v2+v3). NEW: F2 c04 hand-to-brim adjustment (surprised); F2 c08 arms-crossed big grin (settle). All 4 new cells busts, matching the beat's framing, likeness holds. |
| G — Beauway front | f133–168 | grid-g c01–c12 | 3s | KEEP (v3) | Scream tee + hat. Full-size gate 4/12 full-body (v3). |
| Z1 — zombie change 1 | f169–192 | grid-z1-r2 11 cells + turn-1 Z1 c05 | 2s | KEEP (v3) | Greying begins. Full-size gate 6/12 full-body (v3). |
| Z2 — zombie change 2 | f193–216 | grid-z2-v3 c01–c12 | 2s | KEEP (v3) | Greying progresses. Full-size gate 9/12 (v3). |
| Z3 — zombie change 3 | f217–240 | grid-z3-v3 c01–c12 | 2s | KEEP (v3) | Full zombie. Full-size gate 8/12 (v3). |
| C — Grid C zombie motion | f241–276 | grid-c c01–c12 | 3s | KEEP (v3) | The approved ending. Dusty-rose background (Grid C canon, not diary pink). |
| Hold — closing hold | f277–288 | grid-c c12 | 12f | KEEP (v3) | At the 12f limit. |

**B order (12):** B1 c02, B-r2 c07, B2 c11, B-r2 c08, B2 c02, B-r2 c09, B1 c08, B-r2 c10, B1 c11, B-r2 c11, B2 c06, B-r2 c12.
**F order (12):** F c01, F2 c01, F c02, F c03, F c06, F c09, F2 c04, F c10, F1 c07, F c11, F c12, F2 c08.

**Drawings:** 120. **DPS:** 120/12 = 10.0 (B and F now on 2s; was 9.17 in v3). 12 dps overall is NOT reachable from B+F alone — B+F span 48f, max 24 drawings on twos; A/G/C would need upgrading too (on 3s → on 2s), out of scope for this task ("nothing else moves").
**Safety:** PASS (WCAG 2.3.1 + Japan broadcast, 0 red flashes, 0 general flashes).
**Tier:** V2 (honest — not V3, needs 42+ dps for full motion).
**Clip:** ozzie-transformation-v3-1.mp4, 6,914,451 B, sha256 e0e3fd5bd9605769e5339dc5f4133b935c78272a8ffc33ef356db746eed50ae0.
**Assembler:** assemble_v3_1_symlink.py (symlink + image2 — the rawvideo pipe fails under memory pressure, ffmpeg rc=134).

## Gating lesson (carried from v3, re-proven in v3.1)
Grid-scale AND 320px contact-sheet gating OVERCOUNT massively. Only FULL-SIZE (640px+) cropped-cell reads are authoritative. B1 c05 looked full-body at grid scale and is a THIGH-CUT at full size (rejected). Every gate in v3.1 read the cropped cells at full size.
