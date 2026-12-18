# DREAM GIRL EP01 — Location Bible (美術設定 index)

Location list taken from `episodes/ep01/script-part1-v1.md`, `script-part2-v1.md` and
`storyboard-e-konte-v1.md` (where script and e-konte disagree the e-konte cut is built and the script scene is
also given a camera — see e-konte §10 mapping D-05…D-16). Every location is a reusable Blender set in
`tools/bg/sets.py`; sheets live in `production/backgrounds/locations/<loc>/` (`<loc>_DESIGN_SHEET.jpg`,
`<loc>_plan.png`, `<loc>_tod_<tod>.jpg`, `cameras.json`). Units metres; character eye height ≈ 1.55 m.

| Location (set id) | Script scenes | E-konte cuts | TOD variants | Size (m) | Key dressing |
|---|---|---|---|---|---|
| **Tammy's room** `tammy_room` | Sc.1 morning, Sc.10 night (P2) | 000D, 000E, 001R, 212, 307 | interior_morning, interior_night | 5.2 × 4.2 × 2.7 | floor-to-ceiling poster wall (STAND-IN generic posters), shelf of her real items from her photos (bear-hood plush, pink bunny, strawberry plush, chibi doll, three figures, tan bear, heart box, tin lunchbox, crochet flowers, pink cat; `ROOM-ITEMS.json`, no repeats), whale and white bunny plush on the bed, mobile of white kitty heads and pink hearts, galaxy projector + ceiling stars, string lights ×2, flower/strawberry garland, desk with tablet + Hello-Kitty-pink flip phone + pink diary + pen cup + arm lamp, empty chair pushed back, 4 wigs on stands (blue / black / pink / red RARE), bed + pillows, left window with curtains, lilac rug. BOOK: hanging garland + ribbon + near plush shelf (e-konte 2.1 BG-2). |
| **Quezada's room** `quezada_room` | — (e-konte only, D-05) | 101 | morning | 4.4 × 3.8 × 2.6 | gothic dark violet walls, full-length black-framed mirror (glass painted empty — reflection + Stand are char/FX layers), dark posters, chains on a hook, dresser + boombox, window w/ blind. BOOK: bed + crossbody pouch + strap. |
| **Quickie Mart + lot** `quickie_mart` | Sc.2 morning; Sc.7–8 showcase in the lot (P2) | (M-102 lesson) | morning, night (showcase dressing) | lot 60 × 50, mall 36 × 8 × 4.6 | strip mall ×6 bays, hand-painted QUICKIE MART sign, pink awning + fascia, shutters, register, trash can, utility box, security light, curb + little curb ramp, parking stalls, AC units, power lines (3 wires, transformers), far buildings, trees, clouds. Night: string lights over the lot, plywood stage + ramp, lot/stage lights, stars. |
| **Skate park / bowl** `skate_park` | Sc.3 late morning | 102, 108 | morning, late_afternoon | bowl R 5.5 / depth 2.2; deck R 16 | revolved concrete bowl (flat → transition → vertical), coping, 2 quarter pipes, funbox + rail, graffiti wall (4 tags), fence, 7 anime trees, benches, light poles, city skyline. |
| **Alley / rooftop** `alley_rooftop` | Sc.4 afternoon (dark pole), Sc.9 rooftop after (P2) | 107 (rooftop golden) | golden, dark_pole, day | alley 5 wide, blocks 13 m / 15 m | brick blocks with window grids, 2 fire escapes (CC0), AC units, pipes, dumpster, trash bags, boxes/crates, street lamp, overhead wires; rooftop: parapets, water tank on legs, door shed, AC units, antenna, skyline ring. BOOK (107): near AC unit + vent pipe. |
| **Town street** `town_street` | Sc.5a Ozzie's doorway/street, Sc.6 phone call (P2) | 104, 105, 109, 111, 112 | day, late_afternoon, evening, night, dark_pole | road 120 × 10 + 2 walks | two rows of 2–3 storey buildings (window grids, lit windows by TOD), Ozzie's stoop + door, poster wall with **#BEAUWAY** poster (graphic STAND-IN, face blank) + 5 posters, 3 cast-iron street lamps (CC0), utility box, trash can, hydrant, crosswalk, power lines, trees. BOOK (104/109): parked car mass. |
| **Record shop** `record_shop` | — (e-konte only, D-15) | 103, 110 | day, evening (stage) | 8 × 6 × 3.2 | 4-tier record wall (≈ 900 individual spines — the Ito-density set), 2 browsing bins with LPs, counter + register + arm lamp + turntable, hosting corner → small stage with speakers, mic, string lights (evening), storefront window, posters. BOOK: near record crate. |
| **Diary space** `diary_space` (2D) | opening / transitions | 000A–000C, 000F, 106 | — | — | pink diary paper (ruled, margin line, hearts, sparkles) — `textures/diary_paper_*.jpg`; the B&W manga panels sit on it (cut lane). |

**Not built as sets in v1 (flagged):** Ozzie's *interior* room (Sc.5a is played at his doorway → `town_street`);
the showcase stage as its own venue (it is the lot behind Quickie Mart per script Sc.7–8 → `quickie_mart` night);
the buckle-shop window for the P2 preview (Janae tease, objects only — SECONDARY buckle-art language, belongs with
the props/logo lane).
