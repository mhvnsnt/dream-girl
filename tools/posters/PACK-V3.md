# PACK THREE — V3 Python Script Pack (30 posters, 600×850 PNG)

Phase 2 of the Poster Figure Upgrade lane (owner order 2026-11-14 ~13:45 CT).
Same PIL/deterministic/seeded method as Pack One and Pack Two — no AI,
no photos. Same shapes, used PROPERLY: the BO2/BO3 emblem-art techniques.
Generator: `tools/posters/make_posters_v3.py` — `python3 make_posters_v3.py [outdir]`
(figure posters import the mannequin builder from `make_figures_v3.py`,
same directory — one source of truth for the figure).
Contact sheet: `contact-sheet-v3.jpg` (this folder, alongside the PNGs).
Verified 2026-11-14: second run md5-identical to the first, all 30.

## The method — what "used properly" means

The V2 generator used the simple shapes too simply — the owner called it
lazy, and he was right. The fix is not new shapes. It is the emblem
artists' discipline, applied in code:

- **MANY LAYERS** — 17–74 shapes per poster (avg 38), 1,147 layers across
  the pack. A BO2 emblem caps at 32 layers, BO3 at 64; our figure posters
  run 48–74, our motif posters 17–31 — the same budget the best emblem
  artists work inside.
- **OUTLINE TOGGLE** — key shapes drawn filled AND as a thin outline
  (the cel-shading trick that makes flat shapes read like anime/comic).
- **TRANSPARENCY FOR DEPTH** — see-through layers for shading, glow,
  blush, rain, spotlight cones, neon.
- **OVER-SCALING** — shapes run past the canvas edge and get cut by it:
  a giant moon, a cropped close-up figure, rays, washi tape.
- **NEGATIVE SPACE** — background-coloured shapes cut holes in the
  foreground (crescent moons).
- **OUTSIDE-IN** — big forms first, silhouette, focal feature last,
  shading last. If it doesn't read before the last details, rebuild the
  big forms instead of adding texture.

## The pack

| File | Design | Seed | Layers | Emblem technique | Motifs |
|---|---|---|---|---|---|
| poster_v3_00.png | TAMMY — night diary | 300 | 57 | many-layers + outside-in | moon, stars, tablet, dark blue |
| poster_v3_01.png | TAMMY — spotlight | 301 | 64 | over-scaling (rays past the edge) | stage rays, arms out |
| poster_v3_02.png | TAMMY — rainy day | 302 | 74 | transparency (rain, puddle) | rain streaks, puddle |
| poster_v3_03.png | VALERIE — moonlight | 303 | 56 | over-scaling (giant moon) + negative space (crescent) | crescent dome, glow |
| poster_v3_04.png | VALERIE — red stage | 304 | 55 | transparency (spotlight cone) | curtain stripes, cone |
| poster_v3_05.png | VALERIE — mirror | 305 | 63 | many-layers (scalloped frame) | scallops, moon, glow |
| poster_v3_06.png | JAE — gold rush | 306 | 57 | many-layers + outside-in | gold bg, stars, hands on hips |
| poster_v3_07.png | JAE — neon night | 307 | 53 | outline-toggle (neon frame) | neon double frame, glow |
| poster_v3_08.png | JAE — close-up | 308 | 48 | over-scaling (figure cropped past the edge) | portrait crop, big face |
| poster_v3_09.png | QUEZADA — nigi blue | 309 | 54 | transparency (spirit glows) | blue glows |
| poster_v3_10.png | QUEZADA — ara red | 310 | 54 | transparency (spirit glows) | red glows |
| poster_v3_11.png | QUEZADA — guardian | 311 | 55 | many-layers + outside-in | moon, stars, arms out |
| poster_v3_12.png | BUNNY MARK | 312 | 23 | outline-toggle (every shape) | ring, ears, heart cheek |
| poster_v3_13.png | STAR BUDDY | 313 | 21 | BO2 guide method (glossy eyes, rosy cheeks) | star mascot, smile |
| poster_v3_14.png | BUCKLE FACE | 314 | 29 | outline-toggle + many-layers (studs) | star face, belt, studs |
| poster_v3_15.png | BOOMBOX II | 315 | 29 | many-layers (speakers, buttons, arcs) | speakers, antenna, arcs |
| poster_v3_16.png | CASSETTE II | 316 | 27 | BO2 Retro Cassette method, taken further | label, reels, window |
| poster_v3_17.png | HEADPHONES II | 317 | 22 | outline-toggle (band + cups) | band, cups, notes |
| poster_v3_18.png | VINYL II | 318 | 20 | many-layers (grooves, tonearm) | record, grooves, label |
| poster_v3_19.png | SAKURA II | 319 | 24 | many-layers (branch + 12 petals) | branch, petals, JP はなびら |
| poster_v3_20.png | MOON II | 320 | 29 | negative space (crescent cut) + many-layers | crescent, clouds, skyline |
| poster_v3_21.png | DUSK II | 321 | 31 | transparency (layered dusk) | sun, buildings, windows |
| poster_v3_22.png | SUNRISE II | 322 | 28 | over-scaling (rays past the edge) | sun, rays, birds |
| poster_v3_23.png | DIARY II | 323 | 25 | over-scaling (washi tape past the page) | spread, tape, lines |
| poster_v3_24.png | CHOKER II | 324 | 29 | outline-toggle (bands + wings) | stacked bands, bat wings |
| poster_v3_25.png | PLATFORMS II | 325 | 27 | outline-toggle (boot silhouettes) | boots, laces, stars |
| poster_v3_26.png | MIRROR II | 326 | 28 | many-layers (scallops, clipped glass) | frame, glass, moon |
| poster_v3_27.png | TITLE CARD II | 327 | 22 | outline-toggle (type) + over-scaling (rays) | EN + JP title |
| poster_v3_28.png | LOGO LOCKUP II | 328 | 26 | outline-toggle (mark + type) | bunny mark, EN + JP |
| poster_v3_29.png | QUICKIE II | 329 | 17 | transparency (neon glow) + outline-toggle | neon sign, glow |

**TOTAL: 1,147 layers across 30 posters (avg 38 per poster).**

## Own-eyes gate log (2026-11-14, all 30 read)

First pass: 21 pass, 9 needed fixes. Fixed and re-gated until all 30 pass:
- MOONLIGHT (v3_03): the over-scaled moon read as a white blob intruding
  from the corner. Resized/repositioned so the crescent dome reads.
- MIRROR / VALERIE (v3_05): the moon collided with the scallop row.
  Moved down-left, clear of the frame.
- CLOSE-UP (v3_08): the figure was cropped so hard the head was entirely
  off-canvas — only a torso showed. Recomputed the crop (top=110) so the
  head and shoulders fill the frame. Re-gated full-size: the face fills
  the frame, exactly the over-scaling trick working.
- BUCKLE (v3_14): the black field was empty above and below the belt.
  Added a radial glow behind the star + sparkles.
- BOOMBOX (v3_15): the sound arcs read as a rainbow over the box.
  Rebuilt as two white arcs hugging the box top.
- CASSETTE (v3_16): the band said SIDE B while the label said SIDE A.
  Band corrected to SIDE A.
- HEADPHONES (v3_17): the cups floated, disconnected from the band.
  Added connector lines, moved the cups up to meet the band.
- CHOKER (v3_24): the bat wings were invisible (dark on dark). Lightened
  the fill, thickened the pink outline.
- MIRROR (v3_26): the glass was too dark to read as a mirror, the moon
  inside it a tiny blob. Lightened the glass, enlarged the moon.

Gate rule applied: more layers must read as more detail, not more noise.
No stick figures, no garbled text, no duplicates, no muddy detail.

## Research — top-tier BO2/BO3 emblem art

Correction recorded: the viral 63-layer timelapses (Venom, Leatherface,
Chucky, shuriken, Grievous) are BO3, NOT BO2 — BO2 caps at 32 layers,
BO3 at 64 (emblem editor + Weapon Paint Shop, 64 layers per side,
3 sides). Same techniques, different budget.

- Venom (BO3, 63 layers): black silhouette → red mouth + tongue →
  cyan teeth outlines → yellow highlights → red/pink depth.
- Leatherface (BO3, 64): silhouette → profile → stitched mask, eye hole,
  hair → stitches + shading → chainsaw prop → blood streaks.
- Shuriken (BO3, 64): V-shape star outline → blue circles cutting holes
  → big blue triangles → black/yellow shading.
- Grievous (BO3, 63): triangles/circles/curves/gradients → two-tone
  portrait, glowing eyes, hood.
- Chucky (BO3, 64): peach base → eyes/brows/mouth/teeth/nose/hair →
  scars → slash frame → starburst.
- BO2 build guides (bo2emblem.online/build-guides): 38 verified guides,
  9–32 layers each, every layer a documented shape + transform + order.
  Star Buddy 15, Panic Channel 24, Ember Drake 32, Mint Menace 32,
  Nova Heroine 16, Cyber Eye 11, Friendly Ghost 11, Retro Cassette 11.
- Layer-budget rule from the guides: simple mark 9–16 layers,
  mascot/face 15–24, complex character the full 32 (BO2) / 64 (BO3).
  Every guide builds outside-in: silhouette → forms → focal feature →
  accents → shading last.

Sources:
- https://www.shacknews.com/article/75950/black-ops-2-customization-and-the-quest-for-prestige?id=28955078
- https://mp1st.com/news/new-black-ops-2-multiplayer-details-game-modes-challenges-player-card-theater-and-prestige
- https://manualdobruxo.com.br/why-emblems-on-call-of-duty-black-ops-2-became-the-games-real-identity-1r31
- https://www.bo2emblem.online/guides/bo2-emblem-converter
- https://www.bo2emblem.online/build-guides
- https://github.com/totalling/black-ops-2-emblem-swapper/blob/HEAD/README.md
- https://blog.activision.com/ca/en/call-of-duty/archives/getting-started-with-the-call-of-duty-black-ops-3-multiplayer-beta
- https://blog.activision.com/content/atvi/activision/atvi-touchui/web/pt/blog/call-of-duty/archives/10-ways-black-ops-3-will-change-the-way-you-play-call-of-duty
- https://cogconnected.com/2015/11/call-of-duty-black-ops-3-launches-today-review-scores-up-compared-to-advanced-warfare/
- https://www.gameskinny.com/opinion/5-reasons-to-be-excited-for-black-ops-3/
- https://robots.net/how-to-guide/how-to-download-emblems-bo3/

## How it sits against Pack One / Pack Two

Pack One (36, V1) and Pack Two (28, V2) stay reproducible and untouched —
this pack does not replace them. Pack Three is the same method used
properly: more layers per poster, outline-toggle, transparency, over-
scaling, negative space, outside-in order. All three packs are swappable
wall packs for the room's poster slots. The figure posters in this pack
reuse the Phase 1 mannequin (make_figures_v3.py) — the demos proved the
method, the pack uses it.

## Tier naming — see TIER-NAMING-NOTE.md (V2 lane) + Phase 1 manifest

The owner calls the upgraded Python method "V2". The tier doc
(`docs/production/POSTER-TIERS.md`) currently defines V2 as AI-generated.
The AI pack's tier label is the owner's call — recorded, not renamed here.
This pack is the V3 Python script pack by construction (third Python pack),
not a tier claim.
