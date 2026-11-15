# PROGRESS — Poster Textures: 36 Unique Posters for Tammy's Room

## Checkpoint 1 — first 8 posters (kept designs) — DONE
- Read `~/workspace/dream-girl/tools/bg/paint_textures.py` poster() (lines ~74-130): 6 templates.
- Viewed all 12 existing `poster_0.png .. poster_11.png` own-eyes (contact sheet):
  the 12 files are only **6 distinct templates** (seeds 0-5 repeat at 6-11).
- Kept 8 = the 6 templates recreated faithfully (u00-u05) + 2 motif-extractions
  from the manga template, each with its own layout (u06 black rectangle,
  u07 black circle) — see POSTERS.md for the mapping to the 12:44 CT list.
- Generator: `make_posters.py` (PIL only, deterministic, DejaVu Sans Bold;
  Noto Serif CJK Bold for the Japanese on u35).

## Checkpoint 2 — all 36 posters — DONE
- All 36 PNGs generated, 600x850 each, verified by size check.
- Own-eyes review of 3 contact sheets; fixes applied and re-verified:
  u06 (rays spilling out of the black rectangle -> clean framed star),
  u08 (ribbons smoothed), u11 (flame rebuilt as a wavy teardrop),
  u15 (thicker dreads / pointing arm), u17 (wider hair strands),
  u26 (wig scallops, no white teeth-marks), u30 (platform soles drawn last),
  u32 (skater enlarged, angled board).
- Remaining known weakness (accepted, stylised-silhouette style):
  u32 bowl skater and u17 Valerie hair strands are bold silhouettes that
  read clearly with their titles but are not detailed figures.
- No design was unmakeable. All 28 new ideas from the brief were used except
  the six title words STARLIGHT / SHINE / LOVE LIVE / CURSE / DREAM /
  NIGHT RUN, which already appear as titles on the kept posters (u01, u04,
  u05, u06, u07, u03) — noted in POSTERS.md.

## Files
- `~/workspace/_room-detail-upgrade-20261114/work/posters/poster_u00.png .. poster_u35.png` (36 files, 600x850)
- `~/workspace/_room-detail-upgrade-20261114/work/posters/make_posters.py` (generator, re-runnable)
- `~/workspace/_room-detail-upgrade-20261114/work/posters/POSTERS.md` (manifest)
- `~/workspace/_room-detail-upgrade-20261114/work/posters/PROGRESS.md` (this file)

## Next step
Parent stages the 36 PNGs into the room build (production/backgrounds/textures/
or the room-detail lane's texture set). Nothing in the repo was touched by
this lane; no repo file edited.
