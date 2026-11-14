# V4 Python Script Pack — manifest (PACK-V4)

30 posters, 600×850 PNG, PIL only, deterministic (re-run md5-identical,
verified 2026-11-14). Generator: `tools/posters/make_posters_v4.py`.
V4 figures come from `make_figures_v4.py` (V3 mannequin base + 8 detail
passes). V3 motif bodies are imported from `make_posters_v3.py`, never
copied. V1/V2/V3 packs and the AI pack untouched.

Framing (owner canon): Tammy is an artist in the show; these poster
figure styles are HER self-portraits. V4 = her next art style — same
family as the V3 mannequin, drawn with more care (see
FIGURE-UPGRADE-V4.md).

## Wall flags (owner wall rule 2026-11-14 ~14:09 CT)

Every poster in this pack is a Python-script poster, so every poster is
**WALL** — Python posters of anybody are fine on Tammy's wall (sneaky,
you have to look closely to see who it is). Real-art posters on her
wall are herself only; real-art composites of the other cast are
EXAMPLE-ONLY (see PHASE1-MANIFEST-V4.md).

## Layer counts

"Layers" = visual elements (shapes). V3 base counts are the documented
PACK-V3.md numbers; V4 reports base + V4 additions. Figure posters:
V4 adds 64 (Tammy), 48 (Valerie), 64 (Janae), 57 (Quezada) detail
elements — 50 + 5 point-hand on the guardian. Motif posters: V4 adds
3 per motif (cel shadow + highlight + rim), 5 on sakura/choker/platforms.
Pack total: **1,904 layers, avg 63 per poster** (V3 pack: 1,147, avg 38).

## Figure posters (12) — V3 designs, V4 figures

| File | Design | Seed | Layers | Technique | Wall |
|---|---|---|---|---|---|
| poster_v4_00 | TAMMY — night diary | 400 | 121 | V4 figure (cel shade + rim + line weight + fingers) | WALL |
| poster_v4_01 | TAMMY — spotlight | 401 | 128 | V4 figure, arms out | WALL |
| poster_v4_02 | TAMMY — rainy day | 402 | 138 | V4 figure | WALL |
| poster_v4_03 | VALERIE — moonlight | 403 | 104 | V4 figure | WALL |
| poster_v4_04 | VALERIE — red stage | 404 | 103 | V4 figure | WALL |
| poster_v4_05 | VALERIE — mirror | 405 | 111 | V4 figure | WALL |
| poster_v4_06 | JANAE — gold rush | 406 | 121 | V4 figure, label JANAE | WALL |
| poster_v4_07 | JANAE — neon night | 407 | 117 | V4 figure, label JANAE | WALL |
| poster_v4_08 | JANAE — close-up | 408 | 112 | V4 figure, over-scaled, label JANAE | WALL |
| poster_v4_09 | QUEZADA — nigi blue | 409 | 111 | V4 figure, PALE skin | WALL |
| poster_v4_10 | QUEZADA — ara red | 410 | 111 | V4 figure, PALE skin | WALL |
| poster_v4_11 | QUEZADA — guardian | 411 | 110 | V4 figure + foreshortened point, PALE skin | WALL |

## Motif posters (18) — V3 motifs + V4 detail

| File | Design | Seed | Layers | Technique | Wall |
|---|---|---|---|---|---|
| poster_v4_12 | BUNNY MARK | 412 | 26 | cel shade + highlight + rim on the ring | WALL |
| poster_v4_13 | STAR BUDDY | 413 | 24 | cel shade + highlight + rim on the star | WALL |
| poster_v4_14 | BUCKLE FACE | 414 | 32 | cel shade + highlight + rim on the star | WALL |
| poster_v4_15 | BOOMBOX II | 415 | 32 | cel shade + highlight + rim on the box | WALL |
| poster_v4_16 | CASSETTE II | 416 | 30 | cel shade + highlight + rim on the body | WALL |
| poster_v4_17 | HEADPHONES II | 417 | 25 | cel shade + highlight + rim on the cups | WALL |
| poster_v4_18 | VINYL II | 418 | 23 | cel shade + highlight + rim on the record | WALL |
| poster_v4_19 | SAKURA II | 419 | 29 | branch shadow + highlight petals + branch highlight | WALL |
| poster_v4_20 | MOON II | 420 | 32 | shadow band + highlight + rim on the moon | WALL |
| poster_v4_21 | DUSK II | 421 | 34 | building shadow + highlight + rim on the sun | WALL |
| poster_v4_22 | SUNRISE II | 422 | 31 | shadow under sun + highlight + rim | WALL |
| poster_v4_23 | DIARY II | 423 | 28 | page shadow + highlight + rim | WALL |
| poster_v4_24 | CHOKER II | 424 | 34 | band shadows + highlight + rim | WALL |
| poster_v4_25 | PLATFORMS II | 425 | 32 | sole shadows + boot highlight + rim | WALL |
| poster_v4_26 | MIRROR II | 426 | 31 | frame shadow + highlight + rim | WALL |
| poster_v4_27 | TITLE CARD II | 427 | 25 | shadow bar + highlight bar + rim | WALL |
| poster_v4_28 | LOGO LOCKUP II | 428 | 29 | cel shade + highlight + rim on the mark | WALL |
| poster_v4_29 | QUICKIE II | 429 | 20 | sign shadow + highlight + rim | WALL |

## Canon corrections in this pack

- **JANAE, not Jae.** All three Janae posters say JANAE. (Owner
  correction 2026-11-14 ~14:07 CT.)
- **Quezada is light-skinned.** All three Quezada posters use pale skin
  (208, 172, 140). (Owner correction 2026-11-14 ~13:54 CT, binding.)
- Tammy/Janae thick, never slimmed, skin tone held. Valerie: eyes
  covered by her hair, yaeba fangs where the mouth shows, thick, never
  slimmed. Bleached dread tips canon. No garbled text, no duplicates.

## Own-eyes gate — PASS (1 fix round)

Contact sheet read: all 30 distinct, no garbled text, no duplicates.
Full-size checks: guardian (point hand reads — extended index toward
the viewer, folded fingers), Janae close-up (over-scaled V4 figure
holds at 1.6×), title card (bars read as rules), sakura. One real
defect found and fixed, not waived: the sakura rim arc floated in the
sky as a stray white parenthesis — replaced with a highlight along the
branch's top edge. Re-gated: PASS. Determinism: re-run md5-identical
30/30; after the sakura fix, 29/30 identical with only the sakura
changed (the intentional fix).

## Files

- make_posters_v4.py — the pack generator
- posters_v4/poster_v4_00.png … poster_v4_29.png (30 posters)
- posters_v4/contact-sheet-v4.jpg (556,339 bytes)
- PACK-V4.md — this file
