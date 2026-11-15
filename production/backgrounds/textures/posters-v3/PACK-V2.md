# AI POSTER PACK V2 — Dream Girl cast + motifs + scenes

Second AI swappable wall pack. 30 posters, 600x850 PNG. AI generative art —
the Dream Girl cast (Tammy, Quezada, Janae, Valerie), the show logo, universe
motifs (moon + stars, star buddy, diary book, boombox, sakura, night town,
mirror oval) and two scene plates (diary open, mirror room). All in the
universe language: diary-pink (#FA00A7), B&W manga, dark guardian rooms.

## Naming — pack number vs quality level

This is **AI Poster Pack V2** (2nd AI pack). Per-poster tiers below are the
honest production-phase record (V2 = clean AI base, V3 = AI base + hand
finish). The pack level is **V3 (finished AI)** — the cast posters are V3,
and the pack's most-finished work is V3. No V4 claim is made for this pack
(the owner's V4 call applied to Pack V1 only). Tier = weakest phase
(design / image / finish); see `docs/production/POSTER-TIERS.md`.

## Gate

Own-eyes gated, every poster, full-size. 22x V2 (clean AI base), 8x V3 (AI base
+ hand finish — garbled AI text painted out, tee graphics fixed, eye prints
drawn, composites built). No garbled text, no duplicates, no copies of
existing posters. Full-size reads are mandatory — the contact sheet hid 5
defects in an earlier gate (dark rectangles, stray shapes, garbled titles),
all caught on full-size re-reads.

## Route

AI Horde (free, crowdsourced). Key Mhvnsnt#544274 (kudos 25.0 — low, so
slow_workers:true + allow_downgrade). Driver `work/horde_posters_v3.py`
(submit-all + poll, `"r2": false` — base64 inline, R2 direct downloads fail
through the egress proxy). Tammy + Janae + Valerie jobs use `"nsfw": true`
(routing flag — SFW workers return a CENSORED placeholder for these prompts;
content is fully clothed). Models: WAI-NSFW-illustrious-SDXL (Quezada, logos,
motifs, scenes) and Nova Anime XL (Tammy, Janae, Valerie). Gemini 403
key-wide — never used. Leonardo / Kaggle not needed. Local CPU proven dead.
No card, no purchase, no new account.

Two generation lessons, hard-won: (1) the word "poster" in a txt2img prompt
makes Illustrious add a fake garbled title — scene/motif txt2img uses
"background art" phrasing + a no-text negative. (2) img2img from a face
close-up reference stays a close-up — a waist buckle can never appear in a
close-up, which is why Janae gold took 6 rolls.

## V3 finishes in this pack

- **Sunrise bottom strip:** garbled text line at the very bottom edge painted
  out by column-wise extension (each column's tone extended down 16px).
- **Quezada portrait tee:** garbled "NEEE"/"KEE" letters + red-fringed gothic
  shape above the eye print inpainted out (cv2 Telea, dilated mask, radius 4).
  The eye-print pupil symbol stays (owner accepted the "$" glyph in AMV
  round-2 clips).
- **Quezada mirror + stage (composites):** img2img figures could not invent a
  scene (flat pink bg, wrong tee graphics), so the figures were finished and
  composited onto txt2img backgrounds. Tee graphics (girl-face + "EEPP",
  demon-face + garbled text) removed by threshold inpaint (bright/colored
  pixels only — a full-bbox inpaint bleeds the pink bg into the tee); a bold
  pink eye print was drawn on each tee (pink iris #FA00A7, black pupil, white
  highlight, white arcs, pink lash spikes). Figures chroma-keyed from their
  flat pink bg (corner-median color, distance-ramp alpha) and pasted onto
  the backgrounds (mirror: 62% at x102 y293; stage: 60% at x120 y320).
- **Moon + stars:** accepted from a <30KB-rejected file; garbled pink title +
  vertical white text + tiny corner text inpainted out (3 Telea passes).
- **Star buddy:** accepted from a <30KB-rejected file (plain star, no face);
  a cute face was painted on the star (eyes + smile + rosy cheeks).
- **Mirror oval:** garbled text on the bottom strip painted out (bright-pixel
  count 4379 → 0).
- **Diary open:** garbled pink cursive title inpainted out (Telea).
- **Diary book (paint saga, abandoned):** three paint/inpaint attempts to
  remove garbled text from the diary cover all failed (text near cover
  color; flat paint erased the white heart). Regenerated instead (txt2img,
  "background art" phrasing). Lesson: when text is nearly the same color as
  its background, painting will not cleanly remove it — regen.

## Manifest

| file | subject | route / model | tier | notes |
|---|---|---|---|---|
| v3_tammy-portrait.png | Tammy — portrait | Horde / Nova Anime XL | V2 |  |
| v3_tammy-diary-pink.png | Tammy — diary at her desk | Horde / Nova Anime XL | V2 | 3rd roll finally landed the closed pink diary book in her left hand. |
| v3_tammy-sunrise.png | Tammy — sunrise | Horde / Nova Anime XL | V3 | V3: garbled text line at the very bottom edge painted out (column-wise extension). Nit: tiny light patch at bottom-left corner. |
| v3_tammy-mirror.png | Tammy — vanity mirror | Horde / Nova Anime XL | V2 | Twin-tail variant nit. |
| v3_tammy-rain.png | Tammy — rainy window | Horde / Nova Anime XL | V2 |  |
| v3_tammy-tablet.png | Tammy — tablet | Horde / Nova Anime XL | V2 |  |
| v3_tammy-moon.png | Tammy — balcony moon | Horde / Nova Anime XL | V2 |  |
| v3_tammy-library.png | Tammy — library | Horde / Nova Anime XL | V2 | Book title "KEEP THE" legible but cut off at frame edge (nit, not garbled). |
| v3_tammy-plush.png | Tammy — bed + plushie | Horde / Nova Anime XL | V2 |  |
| v3_tammy-stars.png | Tammy — rooftop stars | Horde / Nova Anime XL | V2 |  |
| v3_quezada-portrait.png | Quezada — portrait | Horde / WAI-NSFW-illustrious-SDXL | V3 | V3: garbled "NEEE"/"KEE" letters + red-fringed gothic shape above the eye print inpainted out (Telea). Eye-print pupil symbol stays. |
| v3_quezada-mirror.png | Quezada — mirror room | Horde / WAI (figure + bg) | V3 | V3 composite: regen6 @0.4 figure (girl-face tee + "EEPP" inpainted out, bold pink eye print drawn) chroma-keyed onto a txt2img dark mirror room (blue Nigi / red Ara light). |
| v3_quezada-stage.png | Quezada — stage | Horde / WAI (figure + bg) | V3 | V3 composite: fresh @0.4 figure (demon-face tee + garbled text inpainted out, bold pink eye print drawn, clean strapped pants) chroma-keyed onto a txt2img arena stage. |
| v3_janae-portrait.png | Janae — portrait | Horde / Nova Anime XL | V2 |  |
| v3_janae-buckles.png | Janae — buckles | Horde / Nova Anime XL | V2 |  |
| v3_janae-gold.png | Janae — gold buckle | Horde / Nova Anime XL | V2 | 6th roll; close-up holding a large gold buckle. Nit: the buckle's design is a spiral, not a cartoon face. |
| v3_valerie-portrait.png | Valerie — portrait | Horde / Nova Anime XL | V2 | Accepted from a <30KB-rejected file (real portrait, flat bg compresses small). |
| v3_valerie-moon.png | Valerie — moon | Horde / Nova Anime XL | V2 | Accepted from a <30KB-rejected file. |
| v3_valerie-stage.png | Valerie — stage | Horde / Nova Anime XL | V2 | Accepted from a <30KB-rejected file. |
| v3_logo-bunny.png | Logo — bunny mark | Horde / WAI-NSFW-illustrious-SDXL | V2 | Accepted from a <30KB-rejected file (real logo, flat bg). |
| v3_logo-lockup.png | Logo — lockup | Horde / WAI-NSFW-illustrious-SDXL | V2 |  |
| v3_motif-moon-stars.png | Motif — moon + stars + diary | Horde / WAI-NSFW-illustrious-SDXL | V3 | V3: accepted from a <30KB-rejected file; garbled pink title + vertical white text + tiny corner text inpainted out (3 Telea passes). |
| v3_motif-star-buddy.png | Motif — star buddy | Horde / WAI-NSFW-illustrious-SDXL | V3 | V3: accepted from a <30KB-rejected file (plain star, no face); cute face painted on the star (eyes + smile + cheeks). |
| v3_motif-diary-book.png | Motif — diary book | Horde / WAI-NSFW-illustrious-SDXL | V2 | Girl asleep on the desk (the model added her; not a cast member — owner veto on the contact sheet if wanted). |
| v3_motif-boombox.png | Motif — boombox | Horde / WAI-NSFW-illustrious-SDXL | V2 | Nit: big blank gray top panel reads as an empty display. |
| v3_motif-sakura.png | Motif — sakura | Horde / WAI-NSFW-illustrious-SDXL | V2 |  |
| v3_motif-night-town.png | Motif — night town | Horde / WAI-NSFW-illustrious-SDXL | V2 | Accepted from a <30KB-rejected file (real image, flat bg). |
| v3_motif-mirror-oval.png | Motif — mirror oval | Horde / WAI-NSFW-illustrious-SDXL | V3 | V3: garbled text on the bottom strip painted out (bright-pixel count 4379 → 0). |
| v3_scene-diary-open.png | Scene — diary open | Horde / WAI-NSFW-illustrious-SDXL | V3 | V3: garbled pink cursive title inpainted out. Nit: soft blur left at the top of the upper page. |
| v3_scene-mirror-room.png | Scene — mirror room | Horde / WAI-NSFW-illustrious-SDXL | V2 | Girl in red coat before a glowing gothic window (reads as a guardian mirror room; it is a window, not a mirror — nit). |

## Swap method

Same as Pack One and Pack V1: the room takes a pack, not a fixed set. Swap by
pointing the wall-poster slots at this pack's directory
(`production/backgrounds/textures/posters-v3/`). See
`docs/production/POSTER-PACKS.md`.

## Contact sheet

`contact-sheet-v3.jpg` in the lane workdir
(`~/workspace/_ai-posters-v2-20261114/work/`) — all 30 posters at a glance
(rebuilt at final gate). The owner verdicts on this sheet.
