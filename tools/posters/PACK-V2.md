# PACK TWO — Upgraded Procedural Posters (Python path)

28 posters, 600×850 PNG, procedural PIL only — same method as Pack One
(`make_posters.py`), more detail (`make_posters_v2.py`). No AI, no photos.
Deterministic: every design uses a fixed seed (or fixed geometry), so
re-running the script regenerates byte-identical files.
Verified 2026-11-14: second run md5-identical to the first, all 28.
Generator: `tools/posters/make_posters_v2.py` — `python3 make_posters_v2.py [outdir]`
Contact sheet: `contact-sheet-v2.jpg` (this folder, alongside the PNGs in the repo
the sheet sits next to the pack in `tools/posters/`).

## The pack

| File | Design | Seed | Motifs | More detail vs Pack One |
|---|---|---|---|---|
| poster_v2_00.png | SAKURA — falling petals | 100 | sakura branch, falling petals, JP はなびら | layered gradients (v+h+radial) + spline branch + rotated petal tiles + outline text |
| poster_v2_01.png | TAMMY — diary girl | 101 | Tammy silhouette, blue hair cap + locks, mark under eye | halftone bg + spline locks + bigger face + neck |
| poster_v2_02.png | JANAE — jae | 102 | Janae silhouette + buckle belt | checker borders + noise speckle + spline locks + face fully visible |
| poster_v2_03.png | VALERIE — goth catgirl | 103 | Valerie, hair strands over eyes, fangs hint | halftone stars + fine strand line work + moon |
| poster_v2_04.png | MANGA — six panels | 104 | **REMASTER of u02**: 6 manga panels | real halftone (graded dots) + double borders + burst clipped to its panel |
| poster_v2_05.png | PLUSH — shelf friends | 105 | plush shelf: bunny, cat, star, heart — 5 different toys | halftone bg + varied shapes (plush rule) |
| poster_v2_06.png | BOOMBOX — loud | 106 | boombox, sound arcs, antenna spline | speaker rings + arcs + noise speckle |
| poster_v2_07.png | SIDE B — mixtape | 107 | cassette tape, reels, label | checker top + reel spokes + label lines |
| poster_v2_08.png | TUNES — on repeat | 108 | headphones, music notes | halftone + thick arc headband + notes with flags |
| poster_v2_09.png | NIGHT — 3 a.m. | 109 | night sky, moon, spline clouds, skyline | halftone stars + spline clouds + lit windows |
| poster_v2_10.png | SUNRISE — morning | fixed | layered gradients, sun, rays, birds | vgrad+hgrad+rgrad layered + gull arcs + deeper sun |
| poster_v2_11.png | CHECKER — pink / white | fixed | checkerboard, big outlined heart | checker pattern fill + double heart |
| poster_v2_12.png | RIBBON — tied up | 112 | spline ribbons + bow | true Catmull-Rom curves (v1 ribbons were sine polylines) + halftone |
| poster_v2_13.png | DREAM GIRL — the mark | 113 | **REMASTER of u14**: bunny+heart in circle, EN+JP | double ring + halftone + outline EN+JP |
| poster_v2_14.png | BUCKLE — star face | 114 | buckle, star eyes, studs | hatch on belt + inner outline + star eyes |
| poster_v2_15.png | CHOKER — stacked | 115 | stacked chokers, bat wings, chain, heart pendant | noise speckle + 3 stacked bands + outlined wings |
| poster_v2_16.png | WIGS — long flow | 116 | wig on a stand, 5-colour curtain | radial glow + overlapping spline curtain + stand |
| poster_v2_17.png | OLLIE — air time | 117 | skater mid-air, motion arcs | halftone + arcs + bigger figure |
| poster_v2_18.png | 33 RPM — side a | 118 | record, grooves, tonearm | grooves + halftone label + noise |
| poster_v2_19.png | QUICKIE — open 24 hrs | 119 | neon Quickie Mart sign | glow rings + outline text + double border |
| poster_v2_20.png | DUSK — town lights | 120 | **REMASTER of u34**: town street at dusk | layered gradients + halftone sky + outlined buildings |
| poster_v2_21.png | DEAR DIARY — page two | 121 | diary spread, washi tape | spread + striped tape + halftone |
| poster_v2_22.png | PLATFORMS — tall | 122 | platform boots, laces | criss-cross laces + rounded tops + long toe + chunkier sole |
| poster_v2_23.png | MIRROR — guardian | 123 | guardian mirror, moon | radial glass + scallop edge + double ring frame |
| poster_v2_24.png | SPIRAL — two arms | 124 | double spiral | two arms + halftone + sparkles |
| poster_v2_25.png | SHOCK — zap | 125 | lightning bolts, burst | zigzag bolts with white core + rays |
| poster_v2_26.png | SWEET — cherry | fixed | cherries, candy stripes | diagonal stripes + spline stems + asymmetric layout |
| poster_v2_27.png | DREAM GIRL — title card | 126 | **REMASTER of u35**: EN+JP title card | outline text + halftone + double frame |

## New primitives in the v2 generator (all PIL, all deterministic)

`spline` (Catmull-Rom smooth curves), `hgrad` (horizontal gradient),
`rgrad` (radial gradient), `halftone` (graded manga screentone dots),
`noise` (speckle texture), `hatch` (clipped diagonal lines),
`checker` (checkerboard fill), `ring` / `arc_seg` (outlined circles, thick arcs),
`border2` (double border), `scallop` (semicircle edge), `band2` (title band as
design: rule line + flanking stars + sub-word), `otxt` (outline text),
`petal` (rotated petal tile), `zigzag` (lightning bolt), `paste_clip`
(paste an art layer clipped to a panel box).

## Own-eyes gate log (2026-11-14, all 28 read)

First pass: 18 pass, 10 needed fixes. Fixed and re-gated until all 28 pass:
- TAMMY (v2_01): hair read as a hood (face inside a blue circle), strands read
  as arms. Fixed twice: first to cap + side locks, then the face still sat
  inside the circle — restructured to hair cap + locks + visible neck. Pass.
- JANAE (v2_02): same hood read + body covered the chin. Fixed to cap + locks
  + neck, face fully visible. Pass.
- MANGA (v2_04): the burst rays spilled over the panel borders. Fixed with
  `paste_clip` (rays on a layer, clipped to the panel). Moon was nearly
  invisible on white — made it pink. Pass.
- SUNRISE (v2_10): sun too pale against the rays. Deepened to gold. Pass.
- CHOKER (v2_15): bat wings invisible on the dark bg. Added pink outlines. Pass.
- WIGS (v2_16): strands read as separate bars / a jellyfish; face made it a
  person, not a wig. Fixed to overlapping curtain + blank head form on a stand,
  no face. Pass.
- OLLIE (v2_17): skater too small, read as a keyhole/pin; ground floated above
  the band. Redrew bigger with clear limbs; ground runs to the band. Pass.
- BOOTS (v2_22): no foot — purple pillars. The toe wedge was there but too
  small to read. Lengthened the toe, rounded the shaft tops, widened the sole. Pass.
- MIRROR (v2_23): `vgrad` spans the full width and painted over the frame,
  killing the oval. Rebuilt the glass as a radial gradient (stays inside the
  oval), frame drawn after. The face-in-the-mirror was removed first (floated
  oddly); reflection is moon + stars. Pass.
- SWEET (v2_26): read as a face twice — first the glow circle made two red
  eyes + heart mouth; then the symmetric cherries + V stems still read as a
  face. Fixed with asymmetric cherries at different heights, separate curving
  stems, heart off-centre. Pass.

Gate rule applied: more detail must read as more detail, not more noise.
No garbled text, no duplicates, no muddy detail in the final 28.

## How it sits against Pack One

Pack One (36, `poster_u00..u35`) stays reproducible via `make_posters.py` —
this pack does not replace it. Four v2 designs are direct remasters of Pack
One designs (u02, u14, u34, u35), rebuilt with v2 detail; the other 24 are
new motifs in the same show language. Both packs are swappable wall packs
for the room's poster slots.

## Tier naming — see TIER-NAMING-NOTE.md

The owner calls this upgraded Python method "V2". The tier doc
(`docs/production/POSTER-TIERS.md`) currently defines V2 as AI-generated.
The label is the owner's call — recorded in `TIER-NAMING-NOTE.md`, not
renamed here.
