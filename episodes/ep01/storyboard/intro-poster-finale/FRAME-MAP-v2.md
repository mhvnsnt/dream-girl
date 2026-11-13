# FRAME MAP — Intro Poster Finale v2

**Clip:** `intro-poster-finale-v2.mp4` — 1240×1754 portrait, 24fps, 356 frames, 14.8333s.
**Source poster:** `designs/cast-showcase-v13.png` (1240×1754, the full-cast poster — NOT cover-ep1-default.png, which is Tammy solo).
**Assembly:** `assemble_v2.py` + `geometry_v2.json` (chroma-key flat pink #FFDCE9, scale/position per measured figure bbox, hold each final frame, 10-frame reveal crossfade into the logo ending).
**Tier:** V2 (intro, honest — see GATE-REPORT for the V3 note). **Safety:** PASS — WCAG 2.3.1 + Japan broadcast (`finale-v2-safety.json`).
**Changes vs v1:** TWO beats redone (Ozzie zombie v2, Tammy v3) + a 10-frame reveal crossfade (frames 274–283) replacing v1's hard logo cut. All other beats, slots, timing, masthead, and logo ending are identical to v1.

## Timeline (24fps, sequential entrances, one character at a time)

| Frames | Time | Beat | Clip | Source frames | DPS |
|---|---|---|---|---|---|
| 0–35 | 0.00–1.50s | Quezada slides in from the left edge, arm up pointing | quezada-entrance-v1.mp4 | 36f, 448×632 | 12.0 |
| 36–71 | 1.50–3.00s | Terico walks in, arms crossed (desaturated to B&W in assembly) | terico-entrance.mp4 | 36f, 768×1088 | 12.0 |
| 72–105 | 3.00–4.42s | Ozzie base drops in from the top, lands, settles front-left | ozzie-base-entrance-v4.mp4 | 34f, 448×448 | 12.0 |
| 106–141 | 4.42–5.92s | Ozzie zombie lunges in from the left, center-left (blood desaturated to black in assembly) — **REDONE v2: bearded Ozzie face, reads as Ozzie** | ozzie-zombie-entrance-v2.mp4 | 36f, 448×448 | 12.0 |
| 142–177 | 5.92–7.42s | Boochie steps in, katana, bottom-center-left | boochie-entrance.mp4 | 36f, 768×1088 | 12.0 |
| 178–225 | 7.42–9.42s | Janae walks in, hands on hips, center (thick build held) | janae-finale-entrance.mp4 | 48f, 768×1088 | 12.0 |
| 226–273 | 9.42–11.42s | Tammy runs in + lands + settles, front-right, LAST — **REDONE v3: poster proportions, head ≤1/6, not chibi** | tammy-finale-entrance-v3.mp4 | 48f, 480×852 | 12.0 |
| 274–283 | 11.42–11.83s | **REVEAL CROSSFADE (new)** — last assembled frame blends into the full poster over 10 frames | — | 10f | — |
| 284–355 | 11.83–14.83s | Logo ending — full poster, bunny mark spins (slow, lands upright n=47), sparkles, 24f hold | dream-girl-intro-logo-ending-v1.mp4 | 72f, 1240×1754 | — |

After each beat ends, that character's final frame is HELD for the rest of the assembled part (frames up to 273). The background for the assembled part (frames 0–273) is flat pink #FFDCE9 + the masthead (DREAM GIRL + bunny mark + ドリームガール, from the real masthead files, static upright). The reveal crossfade (274–283) blends that into the full poster. The logo ending (284–355) is the full poster with the sunburst bg, side text, stickers, EP.1 badge, star, vinyl, Ara + Nigi.

## Poster slots (1240×1754 coords; measured from v13 — unchanged from v1)

- Quezada: x 62–372, y 263–789 (top-left, arm up pointing, blue Nigi rings, red Ara swirl)
- Terico: x 930–1240, y 263–789 (top-right, B&W, heavy, beard, plaid, arms crossed)
- Ozzie base: x 62–372, y 614–1315 (front-left, durag, tank, Cuban chain, black blood)
- Ozzie zombie: x 310–620, y 526–877 (center-left, grey, bearded, dreads, lunging)
- Boochie: x 310–558, y 877–1315 (bottom-center-left, glasses, dragon jacket, katana)
- Janae: x 558–1054, y 438–965 (center, thick, black zip, hands on hips)
- Tammy: x 682–1240, y 702–1754 (front-right, largest, tablet, spiked choker, bat-wing pendant)

## Geometry v2 (re-measured from the two new clips; other five identical to v1)

- Ozzie zombie v2: fig 440×421 (v1: 400×441), scale 0.8337 (v1: 0.7959), pos (274.9, 515.2), scaled 367×351. Figure is wider (dreads fanned wider).
- Tammy v3: fig 345×849 (v1: 441×848), scale 1.4621 (v1: 1.4639), pos (597.7, 697.6), scaled 504×1241. Figure is narrower (tighter hair/tablet spread) at the same height — consistent with the proportion fix.

## Not on the poster — NOT in the finale

- **VALERIE** — not on v13. No placement beat. Owner accepted this in v1 (21:07 CT). Body standard: the round-2 clips (owner verdict 20:50 CT Nov 12, "Perfect shape and ass and likeness physique for her").
- **FREAKYT** — not on v13. No placement beat.
- **MONTRAY** — not on v13 (his skate v1 is a separate intro beat). No placement beat. The zombie is OZZIE, not Montray — that was the v1 defect v2 fixes.

## Assembly fixes applied (carried from v1)

- **Terico desaturated to B&W** (his clip drifts B&W → full color; the poster Terico is B&W).
- **Ozzie zombie blood desaturated to black** (his clip's blood read dark red-maroon; canon is BLACK blood, always).
- **Tammy cropped above the feet** (her clip has bare feet throughout; the poster crops her at the thighs — scaled 1.18× so her feet fall below the frame edge).
- **Quezada slid in from the left edge** (his clip marches in place; the slide makes it a real left-edge entry).

## UNUSED cells

None at the assembly level — every delivered beat is used in full. Per-beat UNUSED cells are recorded in each lane's own checkpoint + manifest (Tammy v3: GA all 12 landscape/square, GB all 12 waist-up; zombie v2: none).
