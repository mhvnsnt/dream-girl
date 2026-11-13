# DREAM GIRL NIGHT LIGHTING SYSTEM — OVERVIEW

**Date:** 2026-11-12 (night, CST)
**Lane:** Night Lighting System Design — docs + specs only. **NO demos in this lane** (a separate demo lane follows once the Cape Jones port lands). No Cape Jones tools copied here (the port lane owns that).
**Home on branch:** `tools/nightlife-lighting/` on branch `tools/nightlife-lighting` (dream-girl repo). No merge, no PR.

## What this system is

The Dream Girl way of lighting the night — anime style, not a port of Cape Jones lighting with new colours pasted on. It is built from the seven research lanes read first (see `SOURCES.md` in this folder for the full list):

- Nightlife lighting research (terminology, 10 verified animes, Metalocalypse + JoJo's, Cape Jones audit)
- Beat-sync club lighting research (real DMX clubs, BPM → beat grid, safety)
- Anime deep research (Akira per-source colour, GitS colour timing, Durarara shadow layer, Lain glow layer, Blade Runner neon rule, Tokyo Drifter re-lightable club, real club rig layers)
- Paralleling research (vertical/horizontal light placement, parallel Sun light, vertical+horizontal preset delivery, noir stripe)
- M11 LUT approval resolution

## The show's two worlds (standing canon)

| World | Look | When |
|---|---|---|
| **Day** | Diary/pink Sailor Moon × Hello Kitty; B&W manga intro over pink → colour | First few scenes/episodes; the show's home base |
| **Nightlife** | Bright NEON + dark GRUNGY URBAN; deep cinematic atmospheric almost-3D; city nightlife, underworld/Yakuza feel; Junji Ito dark pole; V5/V6 level | EP1 or EP2 gets foreshadowing/insight into it; the night arc after that |

**Nightlife colorways are NON-CANONICAL** (owner order). The night can shift palettes, bathe whole scenes in one hue, and grade locations distinctly — that is licensed by JoJo's Dialect 2 (approved palettes, whole-scene baths, bold named jumps), not by improvisation.

## House rules (the whole system in one page)

1. **House pair: HOT PINK + CYAN.** Pink ties night to daytime pink; cyan is its cold opposite. The classic shot: pink from the left, cyan from the right, hard line down the cheek, skin slightly under-exposed so the colour reads as light, not tint.
2. **Warm amber is the third colour**, reserved for bar interiors and safe/romantic pools of light (the Bebop trick).
3. **One colour key per night location** — club, neon street, alley, bar, rooftop — each a finished coloured painting of the shot in that light, the answer-key the team paints to. **The club is the one exception:** its key shifts per bar/phrase on the beat grid (see `02-beat-sync-club.md`).
4. **Never flood a frame in one even neon colour** — that reads as a filter, not a light. Every night shot is traceable to a practical you can see: "the pink on her left cheek is the bar sign; the cyan on her right is the vending machine." No mystery white light.
5. **Neon rim on every character, always.** Dark character + dark street + neon rim = readable and cinematic. Without it, characters vanish into the background.
6. **AO is the constant, colour is the variable.** Ambient occlusion (painted contact shadows) stays dark in the same places while the colour of the light on top changes. That is what keeps the "almost-3D, deep" feel stable while the club colour moves.
7. **Haze is mandatory for beams.** No haze = no volumetric look, however bright the lights are. Smoke/haze/rain/mist traps the light so beams are visible.
8. **Wet pavement doubles every sign.** Paint the reflection as a vertically smeared, darker, wobblier copy of the sign.
9. **Never pure black night.** Deep blue / purple / green ground (Akira rule), sickly green-grey under the neon (GitS rule).
10. **The pause-frame poster test (Metalocalypse):** every nightlife still must work as a poster. If a paused frame doesn't read as a poster, the lighting isn't done.
11. **Skin stays readable.** One clean-ish key on the face (warm amber or soft white) even in a neon scene, or skin goes sickly green/magenta and the likeness lock breaks. Likeness is a hard rule, not a preference.
12. **Safety is a gate, not polish.** No club render is shown to the owner or posted until it passes the flash check (PEAT free, or Harding FPA) — see `02-beat-sync-club.md` §6.

## File map

| File | Covers | Task item |
|---|---|---|
| `00-system-overview.md` (this file) | Whole system, house rules, file map | — |
| `01-color-keys.md` | One colour key per night location (5 locations) + colour script for the night arc | (a) |
| `02-beat-sync-club.md` | Beat-synced club colour-change system + beat-sync timeline spec | (b) |
| `03-ambient-occlusion.md` | AO method for Dream Girl 2D — painted contact shadows, re-measured from Cape Jones | (c) |
| `04-lighting-pass.md` | The lighting pass over drawings (Metalocalypse technique) — pass order, satsuei stage | (d) |
| `05-jojo-palette-shift.md` | JoJo palette-shift system + the DREAM GIRL NIGHT PALETTES (new, named) | (e) |
| `06-grungy-urban-yakuza.md` | Grungy-urban / Yakuza lighting language + explicit override of the Cape Jones "no dirt" rule | (f) |
| `07-paralleling-build.md` | Paralleling build: vertical + horizontal arrangements, both orientations, noir stripe, parallel Suns | (g) |
| `color-keys.json` | Machine-readable colour keys (palettes, washes, rims, AO, practicals, provisional LUTs) | (a) |
| `beat-sync-timeline.json` | Machine-readable example beat-sync timeline (124 BPM, 32 bars) + hold table | (b) |
| `night-palettes.json` | Machine-readable Dream Girl night palettes | (e) |
| `SOURCES.md` | Source research files + honest limits inherited from them | — |

## What is PROVISIONAL (labelled, never final)

- **All six nightlife LUTs are PROVISIONAL** per M11: 30/30 looks approved 2026-10-31, 0/30 `.cube` files final. Each key below names its LUT as provisional. A per-key final grade still needs: grade Dream Girl reference frames through the template LUT → owner eyes the graded frames per key → lock only on his eye. Record per-key finals in a Dream Girl checklist of the same form as the Cape Jones one, so the contradiction cannot recur.
- **All AO numbers, rim gains, and wash values are Dream Girl re-measurements to be confirmed on a real Dream Girl plate.** Cape Jones values were tuned to Cape Jones's locked palette (suit #FFFFFF, cowl #3E1473, skin #E5B28C, cape #000000). Nothing here has been run on a Dream Girl plate yet (M9). The demo lane proves or corrects every number here.
- **No per-shot compositing has been run** (M5: 0/30 in Cape Jones). This system is a spec; the demo lane is the first per-shot application.

## What this system does NOT do (out of scope, owned elsewhere)

- **No demos, no renders, no plates run** — separate demo lane.
- **No Cape Jones tools copied** — the port lane owns the port (Lighting Levels 0–5, `apply_lighting_levels.py`, 16-layer compositor, dual-light rim mix, living-room LED rig pattern, Natron satsuei wiring). This system *specifies what the ported tools must do on Dream Girl plates*; it does not re-implement them.
- **No club set built, no neon-sign geometry, no true 3D AO, no ACES wiring** — those are build-lane work (gaps M1/M2/M3/M4), specified here, built there.
- **No final LUTs** — see provisional note above.
