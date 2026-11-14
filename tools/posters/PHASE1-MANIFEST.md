# PHASE 1 MANIFEST — Poster Figure Upgrade (2026-11-14)

Owner order ~13:40 CT: the V2 figures read as "little stick people" —
explain how to upgrade that, then show it. Research first (owner
refinement ~13:41 CT). Phase 2 (V3 Python script pack, 24–36 posters)
follows after these demos prove the method — owner order ~13:45 CT.

## Deliverables (all own-eyes gated, all 600×850 unless noted)

### Explanation
- `docs/production/FIGURE-UPGRADE-EXPLAINED.md` (15,319 bytes) — plain-words
  explanation: why the V2 figures read as stick people, the three upgrade
  paths with honest ceilings, the BO2 emblem-editor lesson, all sources
  cited (Loomis, toushin proportions, Proko gesture/bean, aggdraw, BO2
  emblem editor, repo canon).

### Generators (PIL only, deterministic, no AI, no photos)
- `tools/posters/make_figures_v3.py` — upgraded procedural mannequin:
  7-head proportions, line-of-action C-curve, bean torso, tapered limbs,
  one flowing Catmull-Rom silhouette, layered hair, face built last.
- `tools/posters/make_composites_v3.py` — real-art composites, showcase
  method (background → fills → contact shadow → figure → text last).
- `tools/posters/make_comparison.py` — builds the comparison sheet +
  the Phase 1 contact sheet.

### Upgraded procedural posters (figures_v3/)
| File | Design | Gate |
|---|---|---|
| `figure_v3_tammy.png` | TAMMY — diary girl, tablet, platform boots | PASS (2 fix rounds: bigger eyes, skirt hem, contact shadow) |
| `figure_v3_valerie.png` | VALERIE — goth rival, moon, fangs, no eyes drawn | PASS (3 fix rounds: bg glow, cuff, bangs) |
| `figure_v3_janae.png` | JAE — hands on hips, star buckle belt | PASS (2 fix rounds: hands, hair bottom) |
| `figure_v3_quezada.png` | QUEZADA — dreads, bleached tips, nigi/ara glows | PASS (2 fix rounds: tips as segments, sole lines) |

### Real-art composite posters (composites_v3/)
| File | Design | Source (read-only, never redrawn) |
|---|---|---|
| `composite_v3_tammy.png` | TAMMY on pink sunburst | `designs/tammy-figure-cutout-v2-tablet.png` (3/4 figure — source ends at mid-thigh) |
| `composite_v3_janae.png` | JAE on teal/gold | `designs/cutout-janae-v2.png` (3/4 figure) |
| `composite_v3_quezada.png` | QUEZADA on nigi/ara glows | `designs/cutout-quezada.png` (full body) |
| `composite_v3_valerie.png` | VALERIE framed portrait | `designs/valerie-portraits/valerie-portrait-1-front.jpg` (JPG — framed, not faked as a cutout) |

All composites: likeness held, never slimmed, skin tone held, faces
protected (nothing pasted over a face), contact shadows under feet.

### Comparison
- `tools/posters/comparison-sheet.jpg` (1800×960) — V2 stick Tammy |
  V3 mannequin Tammy | real-art Tammy. The ladder in one picture.
- `tools/posters/contact-sheet-phase1.jpg` (2400×1700) — all 8 demos.

## Gate log
- Procedural pass 1: 4 posters, all read as people (not stick figures),
  defects found: Valerie silhouette soup on dark bg, white cuff read as
  a plate, Quezada bleached tips read as buttons, Jae hands invisible,
  Tammy skirt merged with sweater, Jae hair bottom a straight line.
- Pass 2: glow behind Valerie, cuff shrunk, tips as lock segments, hands
  enlarged, skirt hem line, hair bottom rounded, sole lines, contact
  shadows. Valerie + Tammy re-gated full-size.
- Pass 3: cuff rebuilt as dark ring + white edge. Valerie + Tammy
  re-gated full-size. ALL 4 PASS.
- Composites pass 1: all 4 PASS. One correction: the Tammy cutout is a
  3/4 figure in its source (ends mid-thigh) — kept honestly, not stretched.
- Comparison sheet: PASS — the ladder reads at a glance.

## Honest ceilings (from the explanation doc)
- Procedural mannequin: a much better figure, still a mannequin — it
  cannot hold a real character's likeness.
- Real-art composite: likeness holds because it was never redrawn — but
  every new pose needs new real art.
- AI figure layer: the AI pack's job, named only here.

## Tier call — recorded, not decided here
- The upgraded procedural pack (28 posters, make_posters_v2.py) IS the
  V2 pack — saved as V2.
- The AI pack's tier label is OPEN (POSTER-TIERS.md called it V2; V2 is
  taken now) — owner call.

## Correction owned
- The V2 generator used the simple shapes too simply — kind of lazy.
  Owner is right. V1 and V2 packs are APPROVED and saved — untouched by
  this lane. Phase 2 is the fix: same shapes, used properly.

## Next: Phase 2 (not started — starts after this lands)
- V3 Python script pack, 24–36 posters, 600×850, same PIL/deterministic/
  seeded method, no AI, no photos. Uses the researched methods, especially
  top-tier BO2/BO3 emblem art research (20–32 layers, outline toggle,
  transparency for depth, over-scaling, outside-in). Gate every poster.
  Deliverables: V3 PNGs + contact sheet + manifest + make_posters_v3.py.
