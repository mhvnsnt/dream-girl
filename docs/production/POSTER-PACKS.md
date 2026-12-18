# Poster Packs — Tammy's Room Wall

Poster packs are **swappable sets**: the room's poster slots take a pack, not a
fixed set. The owner changes the wall by swapping packs. Every pack lives in
`production/backgrounds/textures/` (files) and is named here.

## Pack One — V1 Poster Pack One (flat procedural)

- **Style:** V1 flat procedural — PIL script, flat shapes + title band.
  Generator: `_room-detail-upgrade-20261114/work/posters/make_posters.py`
  (deterministic, re-runnable — more V1-style posters can be made on demand).
- **Count:** 36 posters, 600×850 PNG (`poster_u00.png` … `poster_u35.png`).
- **Contents:** the 8 kept wall designs (FIGHT tower, STARLIGHT lineup, NO.1
  manga page, DREAM crescent, SHINE heart-circle, CURSE stripes, LOVE LIVE
  black rectangle, NIGHT RUN black circle) + 28 new designs (Sailor
  Moon-style crescent, DBZ-style energy burst, Naruto-style swirl, Yu Yu
  Hakusho-style spirit flame, Junji Ito-style spiral, Sanrio bunny, Dream Girl
  logo, POINT! Quezada, BUCKLE Janae, VALERIE, DIARY, SKATE, BOOCHIE, VINYL,
  OZZIE, DEAR DIARY, GALAXY, BERRY, WIGS, DRAW, CALL ME, CHOKER, BOOTS,
  RECORDS, BOWL, QUICKIE MART, DUSK, DREAM GIRL title card).
- **Status:** the wall pack for now (owner order 2026-11-14). Own-eyes verified
  via contact sheet — all 36 visually distinct, no duplicates.
- **Tier:** V1 (flat procedural) — see `POSTER-TIERS.md`.

## AI Poster Pack V1 — V4 level (AI generated)

- **Style:** AI generated — generative art, real characters with likeness,
  Shonen Jump / manga-cover styles or our universe language (diary-pink,
  B&W manga). AI base, own-eyes gated, text checked. **Pack number V1,
  quality level V4** (owner call 2026-11-14).
- **Count:** 34 posters, 600×850 PNG (`v2_*.png`).
- **Contents:** inspiration-show posters — Dragon Ball Z (Goku, Vegeta,
  Piccolo), Naruto (Naruto, Sasuke, Kakashi), Sailor Moon (Sailor Moon, Sailor
  Mars, Luna), Yu Yu Hakusho (Yusuke, Hiei, Kurama), My Hero Academia (Deku,
  Bakugo), JoJo's Bizarre Adventure (Jotaro, Joseph), Junji Ito (spiral,
  Tomie), Sanrio (Hello Kitty, My Melody), Tokyo Ghoul (Kaneki, ghoul mask),
  Psycho-Pass (Akane), Black Clover (Asta, Yuno), Bleach (Ichigo, Rukia) —
  plus Dream Girl logo versions ×3, Quickie Mart sign variants ×2, and Tammy
  diary posters ×2 (img2img from the V4 sheet of record).
- **Route:** AI Horde (free, crowdsourced; WAI-NSFW-illustrious-SDXL primary,
  Nova Anime XL for the two Tammy posters), per-poster route recorded in the
  pack manifest (`PACK-V1.md` in the pack directory).
- **Status:** COMPLETE + own-eyes gated 2026-11-14 (lane
  `_ai-posters-v2-20261114`, branch `posters/ai-pack-v1`, renamed from
  `posters/ai-pack-v2` 2026-11-14). 26x V2 (clean AI base), 8x V3 (AI base +
  hand finish — garbled AI text painted out, correct wordmarks
  PIL-composited). No garbled text, no duplicates, no copies of existing
  posters. Contact sheet: `work/contact-sheet.jpg`.
- **Color keys:** every color in every poster keyed — `COLOR-KEYS.md` +
  `color-keys.json` + `color-keys/swatches/` + `color-keys/layers/` in the
  pack directory (lane `_poster-color-keys-20261114`). Sailor Moon pink key:
  `#FA00A7`.
- **Tier:** V4 level (owner call 2026-11-14 — pack number V1, quality level
  V4). Per-poster production-phase tiers (V2 base / V3 finish) are recorded
  honestly in the manifest below; the pack level is V4 per the owner's call,
  which overrides the one-rung rule in `POSTER-TIERS.md` for this pack.

## Pack manifest (AI Poster Pack V1 — gated 2026-11-14)

| File | Subject | Show / style | Route | Tier / weakest phase |
|---|---|---|---|---|
| v2_akane.png | Akane Tsunemori | Psycho-Pass | Horde / WAI | V2 / image |
| v2_asta.png | Asta | Black Clover | Horde / WAI | V2 / image |
| v2_bakugo.png | Bakugo | My Hero Academia | Horde / WAI | V2 / image |
| v2_deku.png | Deku / Izuku Midoriya | My Hero Academia | Horde / WAI | V2 / image |
| v2_ghoul-mask.png | Ghoul mask silhouette | Tokyo Ghoul | Horde / WAI | V2 / image |
| v2_goku.png | Goku | Dragon Ball Z | Horde / WAI | V2 / image |
| v2_hello-kitty.png | Hello Kitty | Sanrio / Hello Kitty | Horde / WAI | V2 / image |
| v2_hiei.png | Hiei | Yu Yu Hakusho | Horde / WAI | V3 / finish — garbled JP title painted black |
| v2_ichigo.png | Ichigo Kurosaki | Bleach | Horde / WAI | V2 / image |
| v2_joseph.png | Joseph Joestar | JoJo's Bizarre Adventure | Horde / WAI | V2 / image |
| v2_jotaro.png | Jotaro Kujo | JoJo's Bizarre Adventure | Horde / WAI | V2 / image |
| v2_kakashi.png | Kakashi Hatake | Naruto | Horde / WAI | V2 / image |
| v2_kaneki.png | Ken Kaneki | Tokyo Ghoul | Horde / WAI | V3 / finish — garbled red title painted dark |
| v2_kurama.png | Kurama | Yu Yu Hakusho | Horde / WAI | V2 / image |
| v2_logo-v2.png | Logo — pink bunny mark | Dream Girl | Horde / WAI | V3 / finish — garbled mark painted out, "dream girl" composited |
| v2_logo-v3.png | Logo — B&W bunny mark | Dream Girl | Horde / WAI | V2 / image — accepted from a <30KB-rejected file (real logo, flat white bg) |
| v2_logo-v4.png | Logo — gold emblem | Dream Girl | Horde / WAI | V3 / finish — garbled banner blanked, "dream girl" in serif composited |
| v2_luna.png | Luna | Sailor Moon | Horde / WAI | V2 / image |
| v2_my-melody.png | My Melody | Sanrio | Horde / WAI | V2 / image |
| v2_naruto.png | Naruto Uzumaki | Naruto | Horde / WAI | V2 / image |
| v2_piccolo.png | Piccolo | Dragon Ball Z | Horde / WAI | V2 / image |
| v2_quickie-v2.png | Quickie Mart storefront (dusk) | Dream Girl | Horde / WAI | V3 / finish — signs blanked, "QUICKIE MART" composited |
| v2_quickie-v3.png | Quickie Mart sign tower (sunset) | Dream Girl | Horde / WAI | V3 / finish — sign panels blanked, "QUICKIE MART" title composited |
| v2_rukia.png | Rukia Kuchiki | Bleach | Horde / WAI | V2 / image |
| v2_sailor-mars.png | Sailor Mars | Sailor Moon | Horde / WAI | V2 / image |
| v2_sailor-moon.png | Sailor Moon | Sailor Moon | Horde / WAI | V2 / image |
| v2_sasuke.png | Sasuke Uchiha | Naruto | Horde / WAI | V2 / image |
| v2_spiral.png | Spiral | Junji Ito / Uzumaki | Horde / WAI | V2 / image |
| v2_tammy-diary.png | Tammy — diary / desk | Dream Girl | Horde / Nova Anime XL | V3 / finish — sheet annotations painted out |
| v2_tammy-poster.png | Tammy — room / tablet | Dream Girl | Horde / Nova Anime XL | V3 / finish — sheet annotations painted out |
| v2_tomie.png | Tomie | Junji Ito | Horde / WAI | V2 / image |
| v2_vegeta.png | Vegeta | Dragon Ball Z | Horde / WAI | V2 / image |
| v2_yuno.png | Yuno | Black Clover | Horde / WAI | V2 / image |
| v2_yusuke.png | Yusuke Urameshi | Yu Yu Hakusho | Horde / WAI | V2 / image |

Notes: `v2_ghoul-mask` is a silhouette poster (the mask itself is not legible).
`v2_logo-v3` has an extra big heart below the face (not in the canon mark).
`v2_logo-v4` ribbon bottom edge was flattened by the text-removal paint.
The Tammy posters were img2img from the V4-sheet panel-1 crop; the sheet format
is baked into that reference, so the annotations were painted out by hand
(V3 finish). Tammy jobs used `"nsfw": true` routing — SFW Horde workers return
a CENSORED placeholder for this prompt; the content is fully clothed.

## How packs swap on the wall

The room's poster loop (`tools/bg/sets.py`) assigns one poster per wall slot,
unique per slot, with a hard error on overflow. Swapping packs = pointing the
loop at a different pack directory; the slot count stays the same, so any pack
with ≥ the slot count works. V1 is the default; the AI pack swaps in the same way.

**Correction (2026-12-18):** the paragraph above was not true of the code. `tools/bg/sets.py` filled the 37
slots of Tammy's wall with `poster_{k%12}.png`, and `poster_0`–`poster_11` are only 6 designs saved twice, so
the wall showed each design about six times. The owner saw it: "there's too many repeated ones ... Make more
various posters so there's no repeat posters on the wall." Fixed by the wall registry below.

## Pack Four — V1 flat procedural, round 2 (2026-12-18)

`tools/posters/make_posters_v4.py` → `tools/posters/posters_v4/poster_v4_00–23.png` (600x850) + `contact-sheet-v4.jpg`.
24 original designs on 8 layouts (top title, side title, big type, ticket, two bands, versus split, tarot,
full bleed): KAIJU, MECHA, RAMEN, BOO!, NEON alley, WATCHING, VERSUS, MAGICAL, NOIR, FLUTTER, ENCORE,
GAME OVER, SK8, ORBIT, TIDE, CHERRY, RYU, BLADE, SUGAR, THE STAR, BOBA, RAINY DAY, LOVE LETTER, HELLFIRE.
All shapes and text are drawn by the script (no AI, no licensed characters). Seeded: a second run is
byte-identical. Japanese text needs `fonts-noto-cjk`.

## Wall registry — which posters go where (2026-12-18)

`production/backgrounds/textures/POSTER-WALLS.json` is the one list of what hangs where:
- `pool`: every poster allowed on a wall, with its pack, a subject and its motifs (what the eye sees: moon, bunny, heart, skyline…) (65 today).
- `walls`: each location's posters in slot order. Tammy's room 37 (24 Pack Four + 13 Pack One),
  Quezada's room 5, town street 5 (Pack Three), record shop 3.
- `retired`: `poster_0`–`poster_11` with the reason. Kept on disk, never on a wall.

`tools/bg/sets.py` asks `tools/bg/poster_walls.py` for each slot's poster; it stops the build if a wall runs
out or its slot count changes. `python3 tools/posters/wall_gate.py` fails on any repeated file, repeated
subject, shared motif, look-alike pair, retired poster, poster shared between locations, or poster placed by formula.
To swap packs: edit the wall's list in the registry, run the gate, re-render the plates.
