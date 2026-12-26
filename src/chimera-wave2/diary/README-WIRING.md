# Dream Girl Wave 2 wiring — Muse Fringe, Dec 26

Owner Dec 26 15:23: wire all four. Repo-side only, no Spawn/Savi, additive,
zero deletions, visibility unchanged. Original code/his material only; no
commercial assets/code copied. Wave 1 (`src/chimera-wave1/diary/`) untouched.

## The four, wired
1. **Real remap** (`realDefs.js`) — demo events/wardrobe replaced in Wave 2
   defs by file-given cast/items only: Tammy Fudo, Janae Vanenburg II,
   Quezada Christopher, OZZIE BLACKHEART, Montray Brooks, Boochie Boo,
   Terico Vega, FREAKYT (README.md); wardrobe ids/labels/artPaths from his
   file names (e.g. `tammy-wardrobe3-pinkhair-bunnyhat`,
   `DG_MONTRAY_PROP_SKATEBOARD_PINK`, `akafuyu-legwarmers-boots-v1`);
   events from `episodes/ep01/cut101-quezada-morning`,
   `episodes/ep01/cut001r-tammy-puppet`, README cast notes. Day/phase
   scheduling is a labelled game mapping (`canonNote`), not new canon.
2. **Real UI + save slot** (`diaryApp.js`, `ui.js`, `index.html`,
   `styles.css`) — `DiaryApp` wraps Wave 1 logic; `SaveSlot` writes a
   versioned envelope to injected storage (browser `localStorage` in
   `index.html`, key `dream-girl:diary-calendar-dressup:slot1`);
   `mountDiaryUI` renders diary/calendar/wardrobe/cutscene banner with
   textContent only. Serve from repo root so `artPath` values resolve.
   Spawn diary-hub (`spawn/diary-hub/spawn-world/`, shader book, no save
   slot) was inspected read-only and not touched — syncing this UI into
   Spawn remains a Savi/owner step, by the repo-side-only order.
3. **Sharp art** (`sharpArt.js` + CSS) — contain-fit only, scaleX === scaleY,
   aspect preserved exactly, render size capped at natural resolution
   (never upscaled/blurry, never squeezed), `pickSharpSource` chooses a
   source covering device pixels or flags `coversNeed:false` to letterbox.
4. **Persona/anime quality target + cutscene hooks** (`narrativeHooks.js`,
   `PRESENTATION` in `realDefs.js`) — quality bar stated in his universe
   (pink diary/ribbons, manga black-and-white into full color, detailed
   linework, side characters carry, Tammy mystery glimpse; README.md +
   docs/VISION.md). Hooks queue skippable cutscene beats after
   diary/calendar/equip mechanics; no mechanic removed or blocked, no
   dialogue invented (owner writes lines, per LAWS.md writing rule).

## Gate
```
node src/chimera-wave2/diary/tests/wave2.test.mjs
node src/chimera-wave1/diary/tests/diaryCalendarDressup.test.mjs
```
Expected Wave 2: `DREAM GIRL WAVE2 GATE PASS real-remap/sharp-art/cutscene-hooks/ui-save-slot`

## Playable vs remains (honest)
- Playable repo-side: open/serve `src/chimera-wave2/diary/index.html` from
  repo root — write diary, advance day/phase, equip real wardrobe, save/load
  slot 1, cutscene banner queues/skips.
- Remains: owner play-test + verdict; dialogue lines for cutscene beats;
  Spawn/Savi sync if owner orders it; in-engine 3D/world integration is not
  claimed here.
