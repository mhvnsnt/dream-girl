# FRAME MAP — Intro Poster Finale v3

**Clip:** `intro-poster-finale-v3.mp4` — 1240×1754 portrait, 24fps, 356 frames, 14.8333s.
**Source poster:** `designs/cast-showcase-v13.png` (1240×1754, the full-cast poster — NOT cover-ep1-default.png, which is Tammy solo).
**Assembly:** `assemble_v3.py` + `geometry_v3.json` (chroma-key flat pink #FFDCE9, scale/position per measured figure bbox, hold each final frame, 10-frame reveal crossfade into the logo ending).
**Tier:** V2 (intro, honest — see GATE-REPORT for the V3 note). **Safety:** PASS — WCAG 2.3.1 + Japan broadcast (`finale-v3-safety.json`).
**Changes vs v2:** ONE beat redone (Tammy v4 — the freeze-frame hold drawings 13–24, fixing the painterly likeness drift at t=10.50s). v2 is UNUSED (the "Tammy painterly likeness" variant, kept as an extra — use only when the owner says to go for that art style). All other beats, slots, timing, masthead, and logo ending are identical to v2. Geometry re-measured from the v4 beat (Tammy fig 425×845 vs v3's 345×849 — same height, wider hair/tablet spread; scale 1.4691, pos 575.4, 693.2).

## Timeline (24fps, sequential entrances, one character at a time)

| Frames | Time | Beat | Clip | Source frames | DPS |
|---|---|---|---|---|---|
| 0–35 | 0.00–1.50s | Quezada slides in from the left edge, arm up pointing | quezada-entrance-v1.mp4 | 36f, 448×632 | 12.0 |
| 36–71 | 1.50–3.00s | Terico walks in, arms crossed (desaturated to B&W in assembly) | terico-entrance.mp4 | 36f, 768×1088 | 12.0 |
| 72–105 | 3.00–4.42s | Ozzie base drops in from the top, lands, settles front-left | ozzie-base-entrance-v4.mp4 | 34f, 448×448 | 12.0 |
| 106–141 | 4.42–5.92s | Ozzie zombie lunges in from the left, center-left (blood desaturated to black in assembly) — bearded Ozzie face, reads as Ozzie | ozzie-zombie-entrance-v2.mp4 | 36f, 448×448 | 12.0 |
| 142–177 | 5.92–7.42s | Boochie steps in, katana, bottom-center-left | boochie-entrance.mp4 | 36f, 768×1088 | 12.0 |
| 178–225 | 7.42–9.42s | Janae walks in, hands on hips, center (thick build held) | janae-finale-entrance.mp4 | 48f, 768×1088 | 12.0 |
| 226–273 | 9.42–11.42s | Tammy runs in + lands + settles, front-right, LAST — **REDONE v4: freeze-frame hold drawings 13–24 regenerated, likeness held tight to drawing 12, no painterly drift** | tammy-finale-entrance-v4.mp4 | 48f, 480×852 | 12.0 |
| 274–283 | 11.42–11.83s | **REVEAL CROSSFADE** — last assembled frame blends into the full poster over 10 frames | — | 10f | — |
| 284–355 | 11.83–14.83s | Logo ending — full poster, bunny mark spins (slow, lands upright n=47), sparkles, 24f hold | dream-girl-intro-logo-ending-v1.mp4 | 72f, 1240×1754 | — |

After each beat ends, that character's final frame is HELD for the rest of the assembled part (frames up to 273). The background for the assembled part (frames 0–273) is flat pink #FFDCE9 + the masthead (DREAM GIRL + bunny mark + ドリームガール, from the real masthead files, static upright). The reveal crossfade (274–283) blends that into the full poster. The logo ending (284–355) is the full poster with the sunburst bg, side text, stickers, EP.1 badge, star, vinyl, Ara + Nigi.

## The drift fix (v2 → v3)
- **Drift start (measured):** assembled f252, t=10.50s, Tammy beat drawing 13. In v2, drawing 13's face went soft/painterly (bigger rounder eyes, pinker rounder cheeks, smaller/softer nose, looser line work, blended shading). Drawings 1–12 were tight; drawings 13–24 drifted.
- **Fix:** drawings 13–24 regenerated (grid GE), conditioned on drawing 12 first (the last good face) + poster v13 Tammy + V4 sheet + owner portraits. Drawings 1–12 reused from the v3 beat. In v3, Tammy's face at f240/f247/f252/f259/f264 is the SAME face — narrow defined eyes, dark brown irises, defined nose/lips, sharp cel line. No style step at the old boundary.
- **Caveat:** the tiny canon defects (forehead face gem, dangly earrings, two chest crosses) are present in the new drawings 13–24, exactly as in the reused 1–12. Two rounds both re-added them from the reference images; painting them out would be banned hand-tooling. The owner/coordinator judges whether this defect level is acceptable (same class already accepted in v2's drawings 1–12).

## Poster slots (1240×1754 coords; measured from v13 — unchanged from v1/v2)

- Quezada: x 62–372, y 263–789 (top-left, arm up pointing, blue Nigi rings, red Ara swirl)
- Terico: x 930–1240, y 263–789 (top-right, B&W, heavy, beard, plaid, arms crossed)
- Ozzie base: x 62–372, y 614–1315 (front-left, durag, tank, Cuban chain, black blood)
- Ozzie zombie: x 310–620, y 526–877 (center-left, grey, bearded, dreads, lunging)
- Boochie: x 310–558, y 877–1315 (bottom-center-left, glasses, dragon jacket, katana)
- Janae: x 558–1054, y 438–965 (center, thick, black zip, hands on hips)
- Tammy: x 682–1240, y 702–1754 (front-right, largest, tablet, spiked choker, bat-wing pendant)

## Geometry v3 (Tammy re-measured from the v4 beat; other six identical to v2)

- Tammy v4: fig 425×845 (v3: 345×849), scale 1.4691 (v3: 1.4621), pos (575.4, 693.2) (v3: 597.7, 697.6), scaled 624×1241 (v3: 504×1241). Figure is wider (hair/tablet spread in the new hold drawings) at the same height — consistent with the hold redo. She still fits the frame (right edge 1199 < 1240) and overlaps Janae no more than the poster layout already does (Tammy is in front).

## Not on the poster — NOT in the finale

- **VALERIE** — not on v13. No placement beat. Owner accepted this in v1 (21:07 CT). Body standard: the round-2 clips (owner verdict 20:50 CT Nov 12, "Perfect shape and ass and likeness physique for her").
- **FREAKYT** — not on v13. No placement beat.
- **MONTRAY** — not on v13 (his skate v1 is a separate intro beat). No placement beat. The zombie is OZZIE, not Montray.

## Assembly fixes applied (carried from v1/v2)

- **Terico desaturated to B&W** (his clip drifts B&W → full color; the poster Terico is B&W).
- **Ozzie zombie blood desaturated to black** (his clip's blood read dark red-maroon; canon is BLACK blood, always).
- **Tammy cropped above the feet** (her clip has bare feet throughout; the poster crops her at the thighs — scaled 1.18× so her feet fall below the frame edge).
- **Quezada slid in from the left edge** (his clip marches in place; the slide makes it a real left-edge entry).

## UNUSED cells

- **v2 clip (intro-poster-finale-v2.mp4)** — UNUSED for the intro, kept as the "Tammy painterly likeness" variant (owner order 21:36 CT). Stays on branch cuts/intro-poster-finale commit 8c443293.
- None at the assembly level for v3 — every delivered beat is used in full. Per-beat UNUSED cells are recorded in each lane's own checkpoint + manifest (Tammy v4: GF all 12 — the second-round grid that re-added the defects with larger movement; v3 beat GD all 12 — the drifted hold drawings, superseded).
