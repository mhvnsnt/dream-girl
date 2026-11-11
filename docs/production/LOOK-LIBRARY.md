# DREAM GIRL — Look Library (lighting · environment · grade · LUT · HDRI · NPR)

**Required path for every lane and agent (incl. Muse).** Owner direction 2026-11-11 (t25u, t26u): pull in
established, ready-made, licence-clean assets and tools — Poly Haven CC0, standard LUT/grade formats, Blender's
own NPR tools, the owner's existing repos — pin them with licence + provenance, and put the Dream Girl presets
on top as the custom layer. Summary table + commands also in `docs/STUDIO-HANDBOOK.md` §6.

```
production/backgrounds/library/
  hdri/       Poly Haven CC0 HDRIs (1k .hdr)                 base layer
  textures/   Poly Haven CC0 diffuse maps (1k .jpg)          base layer
  luts/       owner's approved 33^3 .cube pack (cape-jones)  base layer
  dg/         DG_<tod>.cube — Dream Girl grade baked on top   custom layer  ← USE THESE
  LIBRARY_MANIFEST.json   sha256 + source + licence + authors for every file
tools/bg/library.json      pins (what to fetch, which TOD uses what, LUT mix)
tools/bg/fetch_library.py  fetch + md5/sha verify + re-bake dg/*.cube
tools/bg/lut.py            .cube read / trilinear apply / write / bake (numpy + scipy)
tools/comp/vendor/finish_gate/   owner's integration measurers (pinned commit)
```

## 1. What was pulled, from where, and how it is wired

| Asset / tool | Source + licence | Wired into |
|---|---|---|
| HDRIs `spruit_sunrise`, `kloofendal_48d_partly_cloudy_puresky`, `venice_sunset`, `satara_night` (1k) | https://polyhaven.com (CC0-1.0, https://polyhaven.com/license); md5 checked against `api.polyhaven.com/files` | `anime_lib.world_sky`: fill/bounce light for exterior TODs (camera still sees the painted art-board sky); tinted 50 % toward the TOD sky colour; clamped so the HDRI sun never competes with the key sun lamp. Interiors disconnect it (no outdoor ground bounce indoors). |
| Textures `wood_floor`, `painted_plaster_wall`, `plastered_wall_04`, `concrete_floor_worn_001`, `asphalt_02`, `red_brick_03`, `concrete_wall_008`, `corrugated_iron_02` (1k diffuse) | Poly Haven CC0 | `anime_lib.TEXMAP` → `_paint_mat`: box-projected, **value-only** (luminance ÷ texture mean) multiplied under the painted base colour at 30–60 %, so the board's hue stays and the photo detail becomes brush texture after Kuwahara. |
| LUT pack `lut-33-{natural-window-light, daylight, warm-sunset, golden-hour, sunset-rooftop, night-city, purple-neon, stormy-night}.cube` | owner's repo `mhvnsnt/cape-jones@16b8188d3b50`, `cape-jones-rig/showcase/luts-33-upgraded/`; owner-approved 2026-10-31 per that repo's `lut-approval-checklist.json` (the file headers still say "template"; we use them at a partial mix, never 100 %). Measured: `daylight` and `natural-window-light` are **identity** LUTs in that pack, so for those TODs the Dream Girl grade alone does the work. | `tools/bg/lut.py::bake_dg` → `dg/DG_<tod>.cube`; `post.process` applies the DG LUT for every v002 plate. |
| Anisotropic **Kuwahara** (NPR painterly filter) | Blender 5.2 LTS built-in compositor node (GPL, pinned Blender) | `_blender_build.paint_compositor`: in-render brushwork for BG/FULL layers, size ∝ plate px. |
| `integration_grade.py`, `shadow_match.py`, `_common.py` | owner's repo `mhvnsnt/finish-gate@247a41f2bb28` `tools/` (unmodified) | `tools/comp/build_hybrid_shot.py` renders a character matte pass and writes `*_integration_report.json` (advisory numbers; owner judges). |
| CC0 donor props (19 GLBs) | Poly Haven CC0 (already in v1) | `production/backgrounds/donors/` + `donors_manifest.json` |

Dream Girl layer on top (custom, ours): per-TOD art-board palette (`anime_lib.TOD`), TOD→HDRI/LUT mapping and mixes
(`library.json`), the 撮影 grade (`post.grade_paint`) baked into `DG_<tod>.cube`, material→texture map
(`TEXMAP`), light-shaft (光線) layer, aerial haze, overscan law, BOOK split.

## 2. Owner repos searched (gh repo list mhvnsnt + code/tree search) and decisions

| Repo / item | Decision |
|---|---|
| `cape-jones` LUT packs (30 × 17³ and 30 × 33³), `lut-approval-checklist.json` | **Pulled** 8 × 33³ that fit Dream Girl TODs (above). |
| `cape-jones` `COLOR-LIGHTING-COMPOSITING-RESEARCH-20261031.md`, `LIGHTING-RIG.md` | **Rules adopted, code not vendored** (scene-specific to the Cape Jones living room): light shafts as additive layers ~20 %, never recolour base art, contact shadow = darkest band at the contact, volume boxes must wind outward (our v002 uses an additive 撮影 shaft layer instead of volumes). |
| `TRIPPEDD-Animation-Studio` `manifests/sources/polyhaven_hdris.json` | Used as the cross-check list of curated CC0 HDRIs (satara_night is on it); we fetch straight from Poly Haven with md5 verification instead of copying the 1 MB manifest. |
| `finish-gate` `tools/integration_grade.py`, `shadow_match.py` | **Pulled + wired** (above). `bg_life.py` not pulled: it measures a living *animated* BG and needs the finish-gate calibration files. |
| `God-molecule-production-stage` / `God-Molecule-Show-Studio` `whitebox-pytorch/run_cartoonize.py` | **Not pulled**: neural cartoonization of frames — would make the plates AI-processed (BG law: AI only as labelled AI_PLATE; the in-repo Blender path is preferred). |
| `TRIPPEDD-Production-studios-` / `cn-gigaleak-chowder` CN-leak BG material | **Not pulled**: leaked third-party studio artwork, not licensed for reuse (construction-kit rule: study only). |
| Code search for `.cube`, HDRI, toon/NPR, Kuwahara, grade across all repos | No other reusable look assets found. |

## 3. Rules for everyone
1. Grade with `production/backgrounds/library/dg/DG_<tod>.cube` (same TOD as the plate's `plates.json` entry). Do not
   grade cels/characters with a different LUT than their plate.
2. New HDRI/texture/LUT → add a pin to `tools/bg/library.json`, run `fetch_library.py`, commit file + manifest. CC0 or
   owner-owned only; record licence evidence.
3. Never commit an AI-generated plate into the library. Never copy leaked/third-party studio art into it.
4. Check sizes: library files stay well under 90 MB each (current total ≈ 25 MB).
