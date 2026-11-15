# SATSUEI PRESETS — `tools/studio/satsuei/presets/`

One preset per studio style, from the study in `../SATSUEI-STUDY.md`.
Each preset is a JSON file with the same schema — read any one of them and
you can read all of them.

## The presets

| File | Studio | The look in one line | Best for |
|---|---|---|---|
| `orange.json` | Studio Orange | CG that reads as 2D: flat shadows, stepped motion | Built elements that must read as drawings |
| `mappa.json` | MAPPA | Cinematic hybrid: high contrast, handheld camera | Action cuts |
| `ufotable.json` | Ufotable | Satsuei as cinematography: heavy bloom, volumetric light | Spectacle / effect-heavy cuts |
| `ghibli.json` | Studio Ghibli | The invisible composite: painted light, no added glow | Quiet diary / landscape cuts |
| `trigger.json` | Studio Trigger | Graphic composite: posterised flat colour | Spectacle / transformation cuts |
| `kyoani.json` | Kyoto Animation | Photographic composite: shadows-first, soft bloom | Dialogue / acting / dark cuts |
| `wit.json` | Wit Studio | Detail-spike composite: long-take 3D camera | Action cuts; the ONE detail-spike cut per sequence |
| `bones.json` | Bones | Ordered-stack composite: glow on impact, lens feel | Action / power-effect cuts |
| `toei.json` | Toei (classic) | The baseline: bright, broadcast-stable, layout-is-match | Default when no other preset is chosen |
| `madhouse.json` | Madhouse | Painterly composite: colour-theory grade, BG leads | Memory / flashback / place-first cuts |
| `dreamgirl-house.json` | Dream Girl (house) | Warm diary-pink lift, fog glow, low grain | Diary / pink-world cuts — **our default** |

## How a preset is used

1. The cut's lane picks a preset BEFORE compositing, and writes the choice
   on the match sheet (`../alignment/match-sheet.md`) with a one-line reason.
2. `apply_preset.py` runs the preset's PIL chain on a test still (BG + key)
   so the lane can see the look before committing — no Blender needed.
3. In Blender, the same numbers live in the preset's `blender_nodes` block
   and map onto `../build_satsuei_template.py` (Glare → Color Balance →
   Lens Distortion → Defocus). Do NOT run Blender under the current owner
   pause on 3D work (2026-11-14 ~19:19 CT) — the PIL chain is the proof
   path until the pause lifts.
4. Tune per shot at sensatsu. A preset is a starting point: if the grade is
   the first thing you notice, the composite failed.

## What each preset contains

- `stack_order` — the same 10-layer order in every preset (BG → A-CHAR →
  B hair/face → C second character → FG → FX → camera moves → glow →
  grade → grain). The order does not change between studios; the VALUES do.
- `grade` — saturation / brightness / contrast multipliers, `lift_rgb`
  (added after scaling), `temperature`.
- `glow` — type (`fog_glow` | `bloom` | `hard_glow` | `halation` | `none`),
  bright-pass `threshold`, blur `radius`, screen-mix `amount`.
- `grain` — `amount` (noise stddev / 255) and `size`.
- `light` — the direction rule, shadow shape (`flat` | `soft` | `hard`),
  shadow colour.
- `depth` — depth of field + multiplane notes.
- `camera` — allowed moves + notes.
- `fx_stack` — the ordered effect layers, bottom → top. The "Godzilla
  effects" stacking: every effect carries its own light.
- `frame_rate` — default timing (twos unless stated).
- `blender_nodes` — Compositor node values for the Blender template.
- `pil_chain` — the same numbers in PIL form for `apply_preset.py`.
- `provenance` — what is PROVEN vs INFERRED, with sources. All numbers are
  INFERRED starting points calibrated to the v2 proof chain — EXCEPT
  `dreamgirl-house`, whose numbers ARE the v2 corrected proof numbers
  (measured, own-eyes gated PASS 2026-11-14).

## Rules that bind every preset

- PREP only. Do NOT composite any episode cut with these yet.
- ONE-CAMERA RULE: every layer of one shot shares one camera/angle/light.
- The BG is drawn FOR the key's angle — never the reverse. Fill in the
  match sheet BEFORE compositing any shot.
- 2D keys are NEVER cut out and pasted onto 3D backgrounds. The 3D room is
  BUILD ONLY until the owner approves a specific use (BUILD-≠-USE gate).
- Do NOT send the owner a proof that does not clear the bar.
