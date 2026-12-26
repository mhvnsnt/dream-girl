# Dream Girl Wave 3 tuning — Muse Fringe, Dec 26

Owner Dec 26 16:19 CST: "Wave 3: chair/cage/pin rigs and tuning" (this lane:
Dream Girl tuning) + stop leaving stuff unused/unfinished/partial.
Repo-side only, no Spawn/Savi, additive, zero deletions, visibility unchanged.
Original code/his material only; no commercial assets/code copied.
Wave 1 + Wave 2 untouched; Wave 3 imports and completes them.

## Wired (all five)
1. **Cutscene completion** (`cutsceneDirector.js`, `tuningApp.js`) — trigger
   (diary/event/equip) -> play -> advance line-by-line -> completed/skipped ->
   return-to-diary, queue chaining, history, save/load of fired+history.
   Dialogue only file-given: Tammy's owner-approved wave2 v7 lines
   "I drew us together again." / "I gave you the good smile this time."
   (`docs/production/mars-wave2-v7-approved-20261220.md`) on the diary-glimpse
   beat; every line must carry speaker (file-given cast) + repo `sourcePath`
   or it is rejected. Other beats keep `dialogue: []` — no lines invented.
2. **Hi-res/sharp art** (`sharpArtHiRes.js`) — DPR-aware render plan on Wave 2
   contain-fit: aspect exact, scaleX === scaleY, never upscaled past natural
   resolution, srcset from provided variants, letterbox + flag when a source
   cannot cover device pixels (never stretch/blur), art audit. All 15 wardrobe
   `artPath`s verified present in repo tree.
3. **Controller input** (`gamepad.js`) — standard mapping: dpad/left stick
   navigate wardrobe grid, A confirm/cutscene-next, B skip/back/cancel-preview,
   X search, Y advance phase, LB/RB save-slot prev/next, Start save, Back load.
   Edge detection + held-repeat, deadzone, focus navigator; polling injected
   (`navigator.getGamepads` in `index.html`), headless-testable.
4. **Save-slot robustness** (`saveSlots.js`) — 3 slots (slot1 key unchanged),
   v3 envelope + FNV checksum, per-slot backup of last good save, corruption
   recovery from backup, Wave 2 v2 -> v3 migration, payload validation,
   slot list metadata (day/phase/entries/savedAt/recovered).
5. **Polish** (`polish.js`, `ui3.js`, `index.html`, `styles.css`) — wardrobe
   search/filter (query/slot/character), diary search, upcoming events +
   reminders (next-phase and now), outfit preview states (try/commit/cancel
   with diff), focused-item highlight, cutscene line display, slot buttons.

## Gate
```
node src/chimera-wave3/diary/tests/wave3.test.mjs
node src/chimera-wave2/diary/tests/wave2.test.mjs
node src/chimera-wave1/diary/tests/diaryCalendarDressup.test.mjs
```
Expected Wave 3: `DREAM GIRL WAVE3 GATE PASS cutscene-director/hi-res-sharp/gamepad/save-slots/polish/ui`

## Playable vs remains (honest)
- Playable repo-side: serve repo root, open `src/chimera-wave3/diary/index.html`
  — diary/calendar/dress-up with search, preview, reminders, cutscenes with
  skip/return, 3 save slots, gamepad navigation.
- Exact remaining unused/unfinished in this system: **0 buildable**.
  Named non-buildable remainders: (a) dialogue lines for the 6 beats other
  than Tammy diary-glimpse — owner writes lines (none invented); (b) owner
  play-test + verdict; (c) Spawn/Savi sync only if owner orders it
  (repo-side-only order); (d) Wave 1 `demoDefs` remains only as the Wave 1
  test fixture, not in any playable path (Wave 2/3 use realDefs).
