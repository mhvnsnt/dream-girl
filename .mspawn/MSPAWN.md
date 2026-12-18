# M Spawn in this repo

This repo builds itself the M Spawn way. Every agent working here follows these rules. The full method is in Bannon-game `m-spawn/SPAWN_METHOD.md`; the builders it draws on are in Bannon-game `m-spawn/vendor/`.

1. **Main is the live build.** Every change lands on main the same turn and runs. Nothing is left on a branch, in a PR or on an agent's computer.
2. **One system per change.** Build, test and land one system, then the next.
3. **Still-works list first.** Before landing, run `bash .mspawn/scripts/still_works.sh`. Every line in `.mspawn/still_works.txt` must still pass. Add a line for each thing that starts working.
4. **Check assets at the door.** Run `python3 .mspawn/scripts/check_assets.py` on new models. A character without a skeleton is refused there, not at runtime.
5. **Test in the real thing, with the hard case,** and report numbers and a screenshot or clip from the running build.
6. **Small files, one per thing.** One file per system or object, so one change can't break the others.
7. **Shared state in one place, randomness seeded.**
8. **Say the plan in one line, do it, say what's next.**
9. **Log the owner's words verbatim** in the repo's dev log or handoff, with secrets, emails and sign-in details left out.
10. **Add, don't replace.** Originals stay; new work goes beside them.
11. **Blinks are measured, not eyeballed.** Any cut with a blink gets a `blink.json` and goes through `tools/blink/` (find the eyes, redraw from her own pixels, check). `python3 tools/blink/gate.py` runs in the still-works list and must pass before anything is shown to the owner. The lid comes down from above the top lashes and covers the whole eye; the owner never has to measure it.
12. **Drawings per second are counted, not claimed.** Scenes animate on ones (24 real drawings a second at 24 fps); 12 only where the study supports a hold. Every cut has a `drawings.json`; `python3 tools/drawings/gate.py` runs in the still-works list. A cut below its target stays in production and is reported with how many drawings it's missing. See AGENTS.md DRAWING-RATE LAW.

Settings for this repo are in `.mspawn/mspawn.json`.
13. **No poster twice on a wall.** Posters go up only through `tools/bg/poster_walls.py` from `production/backgrounds/textures/POSTER-WALLS.json`. `python3 tools/posters/wall_gate.py` fails any wall with a repeated poster, subject or look-alike.
15. **Missing drawings are drawn by the repo, not by the owner or a hire.** `tools/douga/douga_redraw.py` traces the locked art into shapes and draws each frame fresh on a tween curve (`docs/production/DOUGA-METHOD.md`); `python3 tools/douga/douga_gate.py <cut>/drawings.json` proves every claimed drawing really changed.
16. **Real items, never repeated.** Room props come from the character's own photos through `production/backgrounds/textures/ROOM-ITEMS.json` and `tools/bg/tammy_items.py`; `python3 tools/bg/room_items_gate.py` fails a repeat.
14. **Standards only go up.** Every standard lives in `docs/production/STANDARDS-LEDGER.json` with the owner's words and its gate; `python3 tools/standards/ratchet.py` fails if a gate is missing from this list or CI, a locked standard disappears, or a number drops below its floor. After raising a standard, run it with `--lock`. How each piece is made: `docs/production/HOW-WE-MADE-IT.md`.
