# TIMESHEET TEMPLATE — Dream Girl
<!-- Deep-wire 2026-11-11. EXTENDS docs/production/templates/TIMESHEET-NOTES.md —
read that file first; it is the convention, this file is the blank sheet.
Do not duplicate its rules here; this template is the form those rules fill.
The in-betweener owns the timesheet (production/agent-studio/roles/inbetweener.yaml).
One sheet = 144 frames = 6 seconds at 24 fps. Longer cuts use multiple sheets. -->

## Header
- Episode / Part / Cut: EP__ / EP__-P__ / CUT ___
- Timesheet file: `episodes/ep01/timesheets/ep01_p1_cut___timesheet_v1.md`
- Sheet ___ of ___ (144 frames per sheet)
- Rate: on-twos (default) / on-threes / on-ones — framerate modulation inside a cut is allowed; mark it per row.
- Source: layout sheet ___ ; keys from genga list ___

## Columns (per TIMESHEET-NOTES.md)
Frame | Action / Genga (key poses numbered/lettered, dots for in-betweens) | Cell A (character) | Cell B (character/FX) | Cell C (bg/FX) | Camera (pans, tracking, multiplane A→B, book slides) | Dialogue / SFX (lip-sync timing) | Memo (special instructions, influence notes, rate)

## Sheet (one row per frame; holds marked explicitly — no silent long holds)
| Frame | Action/Genga | A | B | C | Camera | Dialogue/SFX | Memo |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| ... | | | | | | | |
| 144 | | | | | | | |

## Count (filled when the cut is drawn — the QA drawing-count check reads this)
- Expected character drawings at this rate: ___ (duration ___ s × rate ___/sec)
- Claimed character drawings: ___ (per layer: character ___ / background plates ___ / FX ___)
- DIFF-REPORT.md: [file path in the cut folder — one row per consecutive drawing pair: pixel-diff % + named change; transform-only pairs FAIL]
- Holds: [frames + reason, listed — no silent long holds]
