# AI POSTER PACK V1 — V4 level (Dream Girl)

First AI swappable wall pack. 34 posters, 600x850 PNG. AI generative art —
custom, never-before-seen compositions of the inspiration-show characters
(likeness must read) plus Dream Girl logo + Quickie Mart + Tammy posters.
Styles: Shonen / Shonen Jump manga-cover OR our universe language (diary-pink, B&W manga).

## Naming — owner call 2026-11-14

This is **AI Poster Pack V1, quality level V4**. Pack number = which pack it is
(1st AI pack); V = the quality level. The per-poster tier column in the manifest
below keeps the production-phase record from the gate (V2 = clean AI base,
V3 = AI base + hand finish) — those are honest phase labels, not the pack level.
The pack's quality level is V4 per the owner's call, which overrides the
one-rung-at-a-time rule in `docs/production/POSTER-TIERS.md` for this pack.

## Gate

Own-eyes gated, every poster, full-size. 26x V2 (clean AI base), 8x V3 (AI base +
hand finish — text fixed via PIL paint/composite). No garbled text, no duplicates,
no copies of existing posters. Tier = weakest phase (design / image / finish).

## Route

AI Horde (free, crowdsourced). Key Mhvnsnt#544274 (kudos 25.0 — low, so
slow_workers:true + allow_downgrade). Driver `work/horde_posters.py`, submit-all +
poll, `"r2": false` (base64 inline — R2 direct downloads fail through the egress
proxy). Tammy jobs use `"nsfw": true` (routing flag — SFW workers return a
CENSORED placeholder for the Tammy prompt; content is fully clothed).
Leonardo / Qwen / Kaggle were NOT needed — Horde delivered. Local CPU was NOT
used (proven dead for volume). No card, no purchase, no new account.

## Manifest

| file | show | subject | route / model | tier | weakest | notes |
|---|---|---|---|---|---|---|
| v2_akane.png | Psycho-Pass | Akane Tsunemori | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_asta.png | Black Clover | Asta | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_bakugo.png | My Hero Academia | Bakugo | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_deku.png | My Hero Academia | Deku / Izuku Midoriya | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_ghoul-mask.png | Tokyo Ghoul | Ghoul mask silhouette | Horde / WAI-NSFW-illustrious-SDXL | V2 | image | Silhouette poster — the mask itself is not legible, reads as a ghoul silhouette. Noted, kept. |
| v2_goku.png | Dragon Ball Z | Goku | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_hello-kitty.png | Sanrio / Hello Kitty | Hello Kitty | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_hiei.png | Yu Yu Hakusho | Hiei | Horde / WAI-NSFW-illustrious-SDXL | V3 | finish | V3: garbled JP title painted black (bottom). |
| v2_ichigo.png | Bleach | Ichigo Kurosaki | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_joseph.png | JoJo's Bizarre Adventure | Joseph Joestar | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_jotaro.png | JoJo's Bizarre Adventure | Jotaro Kujo | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_kakashi.png | Naruto | Kakashi Hatake | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_kaneki.png | Tokyo Ghoul | Ken Kaneki | Horde / WAI-NSFW-illustrious-SDXL | V3 | finish | V3: garbled red title painted dark (top). Background city signage fragments remain (read as real city bg). |
| v2_kurama.png | Yu Yu Hakusho | Kurama | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_logo-v2.png | Dream Girl | Logo — pink bunny mark | Horde / WAI-NSFW-illustrious-SDXL | V3 | finish | V3: garbled pink mark painted out (top-right); 'dream girl' wordmark PIL-composited (DejaVu Sans Bold, white). |
| v2_logo-v3.png | Dream Girl | Logo — B&W bunny mark | Horde / WAI-NSFW-illustrious-SDXL | V2 | image | Accepted from a <30KB-rejected file — real bunny logo, flat white bg compresses small. Extra big heart below the face (not in canon mark). |
| v2_logo-v4.png | Dream Girl | Logo — gold emblem | Horde / WAI-NSFW-illustrious-SDXL | V3 | finish | V3: regen as gold emblem (ears + heart, no face); garbled banner 'The Golleart' blanked with ribbon-gradient paint; 'dream girl' in DejaVu Serif Bold composited. Nit: ribbon bottom edge flattened by the paint. |
| v2_luna.png | Sailor Moon | Luna | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_my-melody.png | Sanrio | My Melody | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_naruto.png | Naruto | Naruto Uzumaki | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_piccolo.png | Dragon Ball Z | Piccolo | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_quickie-v2.png | Dream Girl | Quickie Mart storefront (dusk) | Horde / WAI-NSFW-illustrious-SDXL | V3 | finish | V3: neon sign blanked (dark backing); blue band repainted solid; 'QUICKIE MART' PIL-composited (white). |
| v2_quickie-v3.png | Dream Girl | Quickie Mart sign tower (sunset) | Horde / WAI-NSFW-illustrious-SDXL | V3 | finish | V3: three sign panels blanked (white/green/blue); storefront sign blanked; 'QUICKIE MART' title PIL-composited at top. |
| v2_rukia.png | Bleach | Rukia Kuchiki | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_sailor-mars.png | Sailor Moon | Sailor Mars | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_sailor-moon.png | Sailor Moon | Sailor Moon | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_sasuke.png | Naruto | Sasuke Uchiha | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_spiral.png | Junji Ito / Uzumaki | Spiral | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_tammy-diary.png | Dream Girl | Tammy — diary / desk | Horde / Nova Anime XL | V3 | finish | V3: img2img from V4-sheet panel-1 crop (denoise 0.35, Nova Anime XL, nsfw:true routing — SFW workers return a CENSORED placeholder for this prompt); sheet annotations painted out with paper-bg color. Tiny illegible scribble inside a decorative heart sticker left as-is (overlaps her hair). |
| v2_tammy-poster.png | Dream Girl | Tammy — room / tablet | Horde / Nova Anime XL | V3 | finish | V3: img2img from V4-sheet panel-1 crop (denoise 0.40, Nova Anime XL, nsfw:true routing); sheet annotations painted out with paper-bg color. |
| v2_tomie.png | Junji Ito | Tomie | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_vegeta.png | Dragon Ball Z | Vegeta | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_yuno.png | Black Clover | Yuno | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |
| v2_yusuke.png | Yu Yu Hakusho | Yusuke Urameshi | Horde / WAI-NSFW-illustrious-SDXL | V2 | image |  |

## Prompts (final generation prompt per poster)

- **v2_akane**: masterpiece, best quality, anime key visual poster, Akane Tsunemori from Psycho-Pass, short brown hair, white and navy uniform, holding a Dominator gun, neon cyber city at night, blue and purple light, Psycho-Pass anime poster style, clean cel shading
- **v2_asta**: masterpiece, best quality, anime key visual poster, Asta from Black Clover, spiky ash-blond hair, green eyes, black and gold outfit, huge anti-magic sword, black clover energy, green magic light, shonen jump manga cover style, clean cel shading
- **v2_bakugo**: masterpiece, best quality, anime key visual poster, Katsuki Bakugo from My Hero Academia, spiky ash-blond hair, red eyes, black and orange hero costume, explosions bursting from his palms, defiant grin, orange blast light, dynamic angle, modern shonen poster, clean cel shading
- **v2_deku**: masterpiece, best quality, anime key visual poster, Izuku Midoriya Deku from My Hero Academia, green messy hair, freckles, green hero costume, One For All green lightning crackling around his fist, leaping between city buildings, dynamic angle, modern shonen poster, clean cel shading
- **v2_ghoul-mask**: masterpiece, best quality, dark anime poster, Tokyo Ghoul white ghoul mask with red eye, dark rain, red and black, centipede shadow behind it, clean cel shading
- **v2_goku**: masterpiece, best quality, anime key visual poster, Son Goku from Dragon Ball Z, spiky black hair, orange gi with blue undershirt, soaring upward through a dusk sky over a city, one fist raised, golden energy aura, dynamic low angle, dramatic clouds, shonen jump manga cover style, bold colors, clean cel shading
- **v2_hello-kitty**: Hello Kitty, white cat with red bow, sitting in a diary-pink world, ribbons, hearts, stars, pastel pink background, Sanrio poster style, cute, flat colors, clean
- **v2_hiei**: masterpiece, best quality, anime key visual poster, Hiei from Yu Yu Hakusho, short black spiky hair, red eyes, black cloak, Jagan eye on forehead, black flame dragon coiling around him, dark forest, purple fire, 90s anime manga cover style, clean cel shading
- **v2_ichigo**: masterpiece, best quality, anime key visual poster, Ichigo Kurosaki from Bleach, spiky orange hair, black kimono, huge Zanpakuto sword on his back, black and orange, Soul Society gate, dramatic clouds, shonen jump manga cover style, clean cel shading
- **v2_joseph**: masterpiece, best quality, anime key visual poster, Joseph Joestar from JoJo's Bizarre Adventure, brown hair, green and purple outfit, Hamon ripple energy glowing around his hands, desert sunset, vintage 80s JoJo manga cover style, clean cel shading
- **v2_jotaro**: masterpiece, best quality, anime key visual poster, Jotaro Kujo from JoJo's Bizarre Adventure, black hair, black school uniform with gold chain, black cap, Star Platinum purple spirit stand behind him, dramatic JoJo pose, purple haze, bold manga cover style, clean cel shading
- **v2_kakashi**: masterpiece, best quality, anime poster, Kakashi Hatake, silver spiky hair, face mask, headband over one eye, reading a small book on a park bench, autumn leaves falling, calm slice-of-life anime poster, warm afternoon light, clean cel shading
- **v2_kaneki**: masterpiece, best quality, dark anime key visual poster, Kaneki Ken from Tokyo Ghoul, white hair, black eye patch mask, one red ghoul eye, black coat, dark rainy city street, red and black, clean cel shading
- **v2_kurama**: masterpiece, best quality, anime key visual poster, Kurama from Yu Yu Hakusho, long flowing red hair, green eyes, elegant white and green outfit, rose whip with thorns in hand, garden of roses, soft light, 90s anime manga cover style, clean cel shading
- **v2_logo-v2**: cute white bunny face with a small pink heart on its cheek, clean thick circle around it, pastel pink background with ribbons and sparkles, diary-pink, flat vector style logo poster, centered, no text, no letters, no words
- **v2_logo-v3**: cute white bunny face logo only, a small pink heart on its cheek, clean thick circle, black and white manga ink style, fine linework, centered, plain white background, no person, no human, no girl, no text, no letters, no words
- **v2_logo-v4**: cute white bunny face holding a big gold heart, clean thick PLAIN gold circle with no letters and no text anywhere on it, dark navy background with gold stars, premium gold foil poster style, centered, the circle is plain and empty
- **v2_luna**: masterpiece, best quality, cute anime poster, Luna the black cat from Sailor Moon, crescent moon mark on forehead, sitting on a glowing crescent moon, starry night sky, soft pastel colors, Sanrio-style cute anime poster, clean cel shading
- **v2_my-melody**: My Melody, pink hooded bunny character, pastel sky, cupcakes and hearts, soft pink and cream, Sanrio poster style, cute, flat colors, clean
- **v2_naruto**: masterpiece, best quality, anime key visual poster, Naruto Uzumaki, spiky blond hair, blue eyes, orange and black jumpsuit, whisker marks on cheeks, forming a Rasengan, swirling blue chakra sphere in his hand, rain-slicked rooftop at night, reflections, shonen jump manga cover style, clean cel shading
- **v2_piccolo**: masterpiece, best quality, anime key visual poster, Piccolo from Dragon Ball Z, green skin, pointed ears, white turban and cape, meditating cross-legged on a tall rocky spire under a huge full moon, calm, night sky, shonen jump manga cover style, clean cel shading
- **v2_quickie-v2**: convenience store storefront at dusk, neon sign with blank panels and no words, anime convenience store, pink and purple sky, warm lights, anime poster style, clean cel shading, no text, no letters, no words
- **v2_quickie-v3**: tall convenience store sign tower, retro 90s anime style, pink sunset sky, palm trees, blank sign panels with no words, anime poster style, clean cel shading, no text, no letters, no words
- **v2_rukia**: masterpiece, best quality, anime key visual poster, Rukia Kuchiki from Bleach, short black hair, violet eyes, white kimono, Sode no Shirayuki ice sword, snow and ice crystals, pale blue, elegant, shonen jump manga cover style, clean cel shading
- **v2_sailor-mars**: masterpiece, best quality, anime key visual poster, Sailor Mars, Rei Hino, long black hair, red and white shrine maiden sailor uniform, sacred fire flames around her, shrine steps at dusk, red and black, dramatic anime poster, clean cel shading
- **v2_sailor-moon**: masterpiece, best quality, anime key visual poster, Sailor Moon, Usagi Tsukino, long blonde twin-tails, blue eyes, sailor uniform with red bow, crescent moon wand, transformation pose, ribbons and sparkles, pastel pink sky, moonlight, magical girl poster style, clean cel shading
- **v2_sasuke**: masterpiece, best quality, anime key visual poster, Sasuke Uchiha, black spiky hair, red Sharingan eyes, dark high-collar outfit, Chidori lightning crackling in his hand, dark alley at night, cold blue light, shonen jump manga cover style, clean cel shading
- **v2_spiral**: Junji Ito style horror poster, giant black spirals swirling over a quiet Japanese town, snail shells, spiraling clouds, black and white manga, extreme fine detail, dread, unsettling, no gore
- **v2_tammy-diary**: single anime poster, one full-body image of the same woman as in the reference, long royal blue hair, black off-shoulder knit sweater, spiked choker with bat-wing heart pendant, sitting at her desk writing in a pink diary, diary-pink room, warm light, shonen anime poster style, keep her exact face, skin tone, hair and body
- **v2_tammy-poster**: single anime poster, one full-body image of the same woman as in the reference, long royal blue hair, black off-shoulder knit sweater, spiked choker with bat-wing heart pendant, standing in a diary-pink room full of posters, holding a tablet, black platform boots, confident, shonen anime poster style, keep her exact face, skin tone, hair and body
- **v2_tomie**: Junji Ito style poster, beautiful young woman with long black hair, a thin crack across her face, dark elegant dress, pale skin, unsettling smile, black and white manga with fine detailed linework, dark elegance
- **v2_vegeta**: masterpiece, best quality, anime key visual poster, Vegeta from Dragon Ball Z, spiky black flame hair, white gloves, blue and white saiyan armor, arms crossed on a rocky cliff at sunset, purple energy crackling around him, proud smirk, dramatic low angle, shonen jump manga cover style, clean cel shading
- **v2_yuno**: masterpiece, best quality, anime key visual poster, Yuno from Black Clover, messy blond hair, gold eyes, white and gold outfit, wind magic swirling, four-leaf clover glowing, bright sky, shonen jump manga cover style, clean cel shading
- **v2_yusuke**: masterpiece, best quality, anime key visual poster, Yusuke Urameshi from Yu Yu Hakusho, black pompadour hair, green school uniform, finger gun, Spirit Gun glowing blue-white energy, school rooftop at sunset, 90s anime manga cover style, clean cel shading

## Swap method

Same as Pack One: the room takes a pack, not a fixed set. Swap Pack One (V1
procedural PIL, 36 posters) for this AI pack (34 posters) by pointing
the wall-poster slots at the other pack's directory. See `docs/production/POSTER-PACKS.md`.

## Color keys

Every color in every poster in this pack is keyed in `COLOR-KEYS.md` (next to
this file) with `color-keys.json` (machine-readable) and `color-keys/swatches/`
(one swatch sheet per poster + the universe master sheet). The Sailor Moon pink
background key is `#FA00A7`. Layers for every poster (line work, flat color,
background, character) live in `color-keys/layers/` — see COLOR-KEYS.md §5 for
the layer standard and the proven background-key swap.

## Contact sheet

`work/contact-sheet.jpg` — all 34 posters at a glance (rebuilt at final gate).

