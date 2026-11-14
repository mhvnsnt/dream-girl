# V4 Figure Upgrade — Phase 1 manifest

Owner order 2026-11-14 ~14:05 CT: upgrade the figure to V4. V4 = Tammy's
NEXT self-portrait style (see FIGURE-UPGRADE-V4.md for the framing and
the research). The V3 mannequin is the base, imported, never rewritten.

## What V4 adds vs V3 (per figure, counted in make_figures_v4.py)

| Figure | V4 detail elements added | V3 base (documented, PACK-V3.md) |
|---|---|---|
| TAMMY | 64 | 40 |
| VALERIE | 48 | 40 |
| JANAE | 64 | 40 |
| QUEZADA | 57 | 40 |

"Elements" = visual shapes (a variable-width outline counts as one
element, a hand counts as palm + fingers + thumb). The 8 passes, in
order: stronger line of action (sway 16, was 10–12), cel shading
(light from the upper left, partner tone hue-shifted toward purple,
hard edges, contact shadows), rim light (one thin warm stroke on the
far silhouette), outline weight (varies 3→7 along the line), face
detail (eye stack: lid shadow band, iris rim + pool, second highlight,
tapering lash, lower lid; shaped brows; nose bridge; expressive mouth;
defined blush), hands with fingers (palm box, knuckle arc, three-segment
fingers, staggered curl, thumb), feet with shape (toe cap, sole
highlight, laces/straps/buckle, ankle highlight), hair detail (extra
strands, shine streaks, strand tips), clothing folds (fold lines, hem
shading, seams, zipper, pocket).

## Demos (600×850 PNG, same backgrounds + poses as the V3 demos)

| File | Label | Wall flag |
|---|---|---|
| figures_v4/figure_v4_tammy.png | TAMMY — dear diary | WALL |
| figures_v4/figure_v4_valerie.png | VALERIE — the rival | WALL |
| figures_v4/figure_v4_janae.png | JANAE — buckle up | WALL |
| figures_v4/figure_v4_quezada.png | QUEZADA — nigi · ara | WALL |

All four are Python-script posters, so all four are wall-safe (owner
wall rule 2026-11-14 ~14:09 CT: Python posters of anybody are fine on
the wall; real-art posters on Tammy's wall are herself only).

## Canon corrections applied in V4

- **JANAE, not Jae.** Label says JANAE (V3 used JAE). "Jae" is only a
  nickname — never the primary name. (Owner correction 2026-11-14
  ~14:07 CT.)
- **Quezada is light-skinned.** V4 skin (208, 172, 140) — pale like his
  original art. The V3 figure's (132, 88, 60) was too dark. (Owner
  correction 2026-11-14 ~13:54 CT, binding.)
- Tammy/Janae thick, never slimmed, skin tone held. Valerie: eyes
  covered by her hair, yaeba fangs where the mouth shows, thick, never
  slimmed. Bleached dread tips canon.

## Own-eyes gate — PASS (1 fix round)

First pass: 4/4 read as people with the V4 detail visible (faces,
fingers, laces, shading). 3 real defects found and fixed, not waived:
1. Dark-hair outline shell — the full hair-mass outline on Janae and
   Valerie (black hair + black clothes) read as a dark shell around
   the whole body. Fixed: dark hair gets only the top arc outlined;
   the long sides hang over the torso and need none. Light hair
   (Tammy blue) keeps the full loop.
2. Whole-leg shading — the far-leg cel shadow covered the entire leg,
   so Tammy's far leg read as a different skin tone and Quezada's as
   a different trouser colour. Fixed: a narrow strip down the leg's
   outer edge instead.
3. Torso highlight panel — the lit-side highlight on dark torsos was
   a wide band that read as a different garment panel. Fixed: a
   narrow strip along the edge (inset 0.55 → 0.78).

Re-gated after the fix: all 4 PASS. Faces verified close-up (Tammy,
Quezada): eye stack, brows, blush, nose, mouth all read. Comparison
sheet label fixed (V4 title was clipped at font 36 → 32).

## Files

- make_figures_v4.py — the V4 generator (imports make_figures_v3.py)
- figures_v4/figure_v4_{tammy,valerie,janae,quezada}.png
- figures_v4/contact-sheet-v4-demos.jpg
- comparison-sheet-v4.jpg — V2 stick | V3 mannequin | V4 | real-art cutout
- make_comparison_v4.py — builds the comparison sheet
- FIGURE-UPGRADE-V4.md — the research + framing doc
- PHASE1-MANIFEST.md — this file

## Wall flags for the V3 real-art composites (recorded here per the wall rule)

- composites_v3/composite_v3_tammy.png — WALL (her own real art)
- composites_v3/composite_v3_janae.png — EXAMPLE-ONLY (not a wall poster)
- composites_v3/composite_v3_quezada.png — EXAMPLE-ONLY
- composites_v3/composite_v3_valerie.png — EXAMPLE-ONLY
- Exception: if a cast member becomes famous in-universe, a real-art
  poster of them makes sense — the only exception.

## Next: Phase 2 — the V4 pack (30 posters, 600×850, PIL only)

Same 12 figure designs as the V3 pack, V4 figures; 18 motifs with V4
detail; PACK-V4.md with a wall flag per poster; contact sheet;
determinism verified (re-run md5-identical). Quezada's foreshortened
point lands in the pack as a figure poster (arms_out + pointing hand
toward the viewer) — the demo keeps V3's relaxed pose so the
comparison is direct.
