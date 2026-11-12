# DREAM GIRL — CUT TRACKER (v1, 2026-11-11)

One file, one owner. Every lane reports cut status HERE, not in chat
memory. Status words: `BOARD` (boarded, no drawings yet) · `GENGA`
(keys in progress) · `DOUGA` (inbetweens in progress) · `COMP`
(compositing) · `GATE` (with parent/owner for verdict) · `LANDED`
(on main, pull-back verified) · `FILED` (V1 still-style, not a show
clip) · `BLOCKED` (named blocker). Owner verdict is the only thing
that moves a cut to LANDED as a show clip; parent eye-gate is the
step before it.

EP1 is THREE parts (owner 2026-11-11 13:43 CT): Part 1 = 11:00 (24
spoken lines, ends mid-Scene 5 at the #BEAUWAY -> #DEADBEAU hinge +
TO BE CONTINUED); Part 2 = 11:20 incl. 0:20 PREVIOUSLY ON (32 lines;
total 56); Part 3 = ~10:00 THE MORNING AFTER (storyboard Acts 1–3,
Cuts 101–310 as-is). Total ≈ 32:20.

## Storyboard (manga panels, `episodes/ep01/storyboard/`)

| Block | Panels | Status |
|---|---|---|
| Opening P-001–P-012 | 12/12 | LANDED |
| CUT 001R P-013–P-015 | 3/3 | LANDED |
| Act 1 P-016–P-033 | 1/18 | IN PROGRESS (P-016 only; top-up driver was running) |
| Act 2 P-034–P-047 | 5/14 | IN PROGRESS (retry driver was live) |
| Act 3 P-048–P-057 | 10/10 | LANDED (PR #34 + PR #35) |
| Assembly: 20 manga pages + PAGES.md | 0/20 | OWED (parent's job) |

## Cuts

| Cut | Part | What | Status | Blocker / note |
|---|---|---|---|---|
| CUT 001R — Tammy, colour-reveal (4 s, 96f, 24 fps) | P1 | V2 rebuild (real drawings, Blender/Grease Pencil scene at correct scale; head swappable for PR #9 hair/face redo) | GENGA (v3 lane 6b2873df running) | v2 OWNER-REJECTED 18:15 CT (tablet/boots/poster/window/arm scale). v1 + v2 FILED as V1 still-style (PR #29 merge 672c6b64; v1 merge 6519243c). |
| CUT 101 — Quezada, morning (20 s, 480f) | P3 | v3 (blocky 3D-toon mannequin proxy — passes MOTION, not TV-anime finish) | LANDED (PR #18, merge 998f5c14; 1920×1080 h264+AAC, 17,411,300 B) | v4 real drawings OWED: 8 genga keys on branch `cuts/cut101-v4` (HEAD f38957e4, NOT merged — parent gates first); douga set ~148 drawings OWED; VOX-QUEZADA ("…you're early.") MISSING. |
| CUT 001 — Tammy, weight-shift | P1 | On main (`episodes/ep01/cut001-tammy-weight-shift/`, 76 files) | TBD (status not recorded — lane to confirm) | — |
| CUT 002+ | — | Set by the manga storyboard | BOARD (not yet set — storyboard Acts 1–2 incomplete) | Blocked on storyboard volume. |

## Character sheets / rigs (feeds the cuts)

| Item | Status |
|---|---|
| Tammy base body V4 (sheet of record: v1 eyes, v2 nose+lips, v3 body) | LANDED (owner-approved) |
| Tammy rig v3 (PR #9; hair/face redo) | IN PROGRESS (takeover lane 3d0b826f; v3 WIP be6367f pushed) |
| Tammy wardrobe S6 v3 (witch mesh) | LANDED, owner-accepted 18:25 CT ("good enough for now") |
| Tammy wardrobe S7 v4 (fishnet cap) | LANDED (PR #44, merge 1ac75e4d) + parent-gated PASS 19:30 CT; v3 saved as face-covered variant |
| Sheet 14 v2 REVEALING | LANDED, OWNER-APPROVED ❤️ 14:26 CT |
| Valerie base-body v3 (front/3-4/back heads) | BLOCKED — Gemini API quota 0, HF down, AI Studio refuses, built-in heads PASS but grafts fail; Lightning (Lane B) running |
| Valerie clothed back v4 | WIP on main (PR #45, merge b235c0e3) — PARENT NO-PASS 19:36 CT (43-row cream gap y551–593); generative fix BLOCKED (built-in inpaint refused) |
| Valerie clothed v2 | BLOCKED — built-in edit refused whole-sheet edit; same routes as v3 |
| Janae base body | LANDED (owner-approved); 3D v1 redo running (lane 157a1638) |
| Guy puppets (Quezada B1 FRONT merged; Boochie v3 merged; Ozzie STATIC stand-in merged, rig-ready bar NOT met) | IN PROGRESS (coordinator 7ef0f551) |

## Owner-gate queue (awaiting his verdict)

- S7 v4 side-view black vertical bar over the face (fix or leave).
- CUT 101 v4 genga keys (8, branch `cuts/cut101-v4`) — parent gates first, then owner.
- Spicy full-bodies 12 — owner sees the full 12 only when all 12 are done (0/12 rebuilt, blocked).
- Voices: 0/8 reference clips (donor-clip approval per character).

## How to update this file

A lane that moves a cut updates its row in this file IN THE SAME PR
that lands the work (or in its checkpoint if the work is not landed
yet). Do not leave the tracker stale — a stale tracker is how lanes
plan against a cut that does not exist. If a status is unknown, write
TBD, never invent one.
