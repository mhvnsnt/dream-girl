# Dream Girl diary/calendar/dress-up — Chimera Wave 1 (Dec 26) — Muse Fringe

Original code only. No commercial retail assets/code/art/audio downloaded,
decrypted, extracted, copied or uploaded. His material/look untouched;
this landing is additive only, zero deletions, no overwrites.

## Files
- `diaryCalendarDressup.js` — diary entries (day/phase/mood), calendar day
  cycle (morning → afternoon → evening → night → next day) + dated events,
  outfit slots hair/top/bottom/shoes/accessory, equip/unequip, named outfit
  save/load, full save/load (JSON).
- `tests/diaryCalendarDressup.test.mjs` — gate test. Relative import adjusted
  on landing to `../diaryCalendarDressup.js` for this in-repo path; no other
  change from the staged file.

## Gate
```
node src/chimera-wave1/diary/tests/diaryCalendarDressup.test.mjs
```
Expected: `DREAM GIRL GATE PASS diary/calendar/outfit-slots/equip/save-load`

## Wiring notes / remains
- `demoDefs` events and wardrobe ids are placeholders. Remap them to his
  existing event/wardrobe names and items — do not rename his material to
  fit the demo.
- In-engine wiring remains: connect `DiaryCalendarDressup` to the actual
  diary/calendar/dress-up UI and save slot, then play-test. This module is
  logic only and is not yet wired into a playable scene.
- Any diary/page text shown to the player follows the repo writing rule
  (human, soulful, character-specific; see AGENTS.md).
