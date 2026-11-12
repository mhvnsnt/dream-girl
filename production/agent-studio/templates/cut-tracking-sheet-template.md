# CUT TRACKING SHEET TEMPLATE — Dream Girl
<!-- Deep-wire 2026-11-11. Gap-audit §20: no schedule and no shot/cut
tracker existed — one cut order, dated work logs instead of a plan. The
production manager owns this sheet (production/agent-studio/roles/production_manager.yaml).
Updated the moment a verdict lands — a stale tracker is a wrong tracker.
EP1 is three parts (owner 2026-11-11 13:43 CT); track parts separately. -->

## Header
- Episode: EP__ — tracked per part (EP1-P1 / EP1-P2 / EP1-P3)
- Sheet file: `episodes/ep01/cut-tracking-ep01.md` (one sheet per episode; parts are sections, not separate files)
- Last updated: [date + who — the moment a verdict lands]

## Part totals (EP1, from the boarded record)
| Part | Runtime target | Board | Panels | Cuts | Drawings | Board status |
|---|---|---|---|---|---|---|
| EP1-P1 | 11:00 | e-konte v1 | 57 | 41 | 6,192 | BOARDED |
| EP1-P2 | ~11:00 | (next board lane) | — | — | — | NOT YET BOARDED |
| EP1-P3 | ~10:00 | storyboard Acts 1–3 (e-konte v1) | — | 34* | — | BOARDED |

*P3 = Cuts 101–310 (12 + 12 + 10); panel/drawing counts per the e-konte board — not tallied separately here.

## Cut rows (one per cut; cut order comes from the e-konte board for its part)
| Cut # | Part | Duration (s / frames) | Drawings per layer (character / bg / FX) | Rate | Status | Owner verdict |
|---|---|---|---|---|---|---|
| CUT 001R | EP1-P1 | 4 s / 96 f | 48 / 2 plates / on threes | on-twos | puppet build not started (rig fork ruling owed) | — |
| CUT 002 | EP1-P1 | | | | | |

## Status values
`not-started` / `script` / `boarded` / `layout` / `genga` / `douga` / `shiage` / `coloring` / `backgrounds` / `compositing` / `fx` / `sound` / `edit-post` / `qa-pass-to-owner` / `OWNER-APPROVED` / `OWNER-REJECTED` / `shipped+logged`

## Schedule (real dates once the script exists — aspirations are not a schedule)
| Milestone | Date | Depends on | Status |
|---|---|---|---|
| Rig-fork owner ruling (audit §22) | | owner call | OWED — puppet build must not start until it lands |
| EP1-P2 storyboard (board lane) | | EP1-P2 script split | OWED |
| EP1-P3 cold open (~0:30, glowing diary) | | Part 2 closing tag | OWED — staged from the Part 2 closing caption |
| CUT 001R end-to-end (pipeline proof) | | rig fork ruling + layout + plates | NOT STARTED |

## Owner-gate queue (the critical path — no cut waits silently)
| Cut | In gate since | Waiting on | Status |
|---|---|---|---|
| | | | |

## Rules
- One cut at a time; the owner approves each cut before the next starts (PRODUCTION-PLAN.md).
- No rank starts whose inputs are missing (that is how the mask-cut pieces and the filed draft happened).
- Never claim owner approval for creative content. Verdicts are his words, quoted.
