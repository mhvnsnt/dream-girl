# Ensō Clean-Room Node Library — README

Original node-group library built in stock Blender 5.2.4 as a free,
clean-room equivalent of the published Ensō NPR node concepts. **No Ensō
code was copied** — no Ensō source was available on this machine, and none
was used. Each group below was written from scratch in
`proof_a8_enso_library.py` from the published node-name list (the node
names and what they do, as listed in the lane brief) using standard NPR
techniques (Diffuse → Shader to RGB light value, stepped cel bands, UV
wave hatching, dot-product light masks, inverted-hull outline).

Library file: `enso-cleanroom-library.blend`
Proof render: `a8-enso-proof.png` (VRM character, EEVEE)
Proof script: `proof_a8_enso_library.py` (run 4, BLENDER-EXIT=0)
Proof blend: `a8-enso-proof.blend`

## Groups (all prefixed `ENSO_`)

| Group | Nodes | What it does | Key inputs |
|---|---|---|---|
| `ENSO_CelBands` | 15 | Steps the EEVEE light value (Diffuse → Shader to RGB → BW) into 3 bands (deep shadow / mid / lit) and mixes Base Color with a Shadow Tint | Base Color, Bands (3.0), Shadow Tint, Threshold |
| `ENSO_LightSelect` | 7 | Dot-product mask of the surface normal against a Light Direction, softened by Threshold/Softness | Light Direction, Threshold, Softness → Mask |
| `ENSO_FaceShadow` | 13 | Directional shadow wash for faces (light-angle driven) | Base Color, Shadow Color, Light Angle |
| `ENSO_HairShadow` | 10 | Shadow shaping for hair strands | Base Color, Shadow Color |
| `ENSO_HairHighlight` | 15 | Specular-style highlight band for hair | Base Color, Highlight Color |
| `ENSO_Hatching` | 20 | Crosshatch lines (UV wave bands + 45° rotated layer) masked to areas where the light value is below Threshold | Base Color, Line Color, Density (40), Threshold (0.45), Crosshatch |
| `ENSO_Halftone` | 15 | Halftone dot screen in the shadows | Base Color, Dot Color, Scale |
| `ENSO_InkBleed` | 13 | Soft ink-bleed edge darkening | Base Color, Ink Color, Amount |
| `ENSO_ScreenRim` | 11 | Fresnel-style rim light | Base Color, Rim Color |
| `ENSO_StylizedHighlight` | 14 | Shaped highlight patch | Base Color, Highlight Color |

Plus `ENSO_Outline_Black` (material, not a group): plain black Emission
with **backface culling** enabled, used with a Solidify modifier
(thickness 0.004 m, offset 1.0, Flip Normals) as the standard
inverted-hull outline.

## How to use

1. In your scene: File → Append (or Link) → `enso-cleanroom-library.blend`
   → Node Tree → pick the `ENSO_*` groups you need (and the
   `ENSO_Outline_Black` material for outlines).
2. In a material: Add → Group → `ENSO_CelBands` (feed it a Base Color
   texture or colour); its **Color** output is a shader — connect it to
   the Material Output Surface. Chain further groups by feeding the
   previous group's shaded colour through a Shader to RGB node into the
   next group's Base Color (see `chain_material()` in the proof script).
3. Outline: add a Solidify modifier (Thickness ~0.004 m, Offset 1.0,
   Flip Normals on), append `ENSO_Outline_Black` to the mesh's materials,
   set the modifier's Material Offset to that slot's index.
4. Lighting matters: the light value comes from a Diffuse BSDF, so put a
   Sun where it actually lights the subject (the proof uses rotation
   (1.35, 0, 0) — shining from the camera direction — at energy 3.0).
   A straight-down sun leaves everything in the deep-shadow band.
5. EEVEE only: the light value uses Shader to RGB, which is an EEVEE
   feature (it does not work in Cycles).

## Proof (own-eyes, 2026-11-15)

`a8-enso-proof.png` (640×640, EEVEE) shows the VRM sample character
(HairSample_Female) with:
- **Face** = CelBands + FaceShadow: skin-toned face, visible, with
  shading from the FaceShadow group.
- **Body** = CelBands + Hatching: dense vertical hatch lines all over
  the dress/torso/arms/legs, masked to the shadow areas; tonal cel
  variation (lighter centre front, darker edges).
- **Hair** = CelBands + HairShadow + HairHighlight: purple twintails
  with shadow shaping.
- **Outline** = inverted-hull Solidify + `ENSO_Outline_Black`: clean
  thin black rim around the whole silhouette.

## Fixes found while proving (documented for the next worker)

- **Orphan purge trap**: `W.import_vrm()` runs `orphans_purge()` after
  the VRM import. Node groups / materials with 0 users at that moment
  get deleted — run 1 failed with `KeyError: 'ENSO_CelBands' not found`.
  Fix: `use_fake_user = True` on every group and on the outline
  material at build time (same trap as A4's "Dots Stroke" material).
- **Outline black-cover bug**: the first outline material used a
  Backfacing → MixShader trick (front faces Transparent, back faces
  black). With `flip_normals=True` every shell fragment seen from
  outside is a backface, so the whole shell rendered black and covered
  the character. Fix: plain black Emission + `use_backface_culling =
  True` — the flipped shell's front fragments are culled (body shows
  through) and only the silhouette rim renders black.
- **Front-light requirement**: a default-rotation (straight-down) Sun
  leaves front faces at ~0 diffuse light, so everything falls in the
  deep-shadow band (Base × Shadow Tint = flat lavender) and hatching
  covers the whole figure. Fix: Sun rotation (1.35, 0, 0), energy 3.0.
- **Base-colour slot choice**: the proof collapses each mesh to one
  ENSO material; the texture is taken from the SKIN slot for Face/Body
  and the HAIR slot for Hair001 (slot 0 is the mouth on Face).
- **Quota-wall truncated PNGs**: two run-3 renders wrote truncated PNGs
  (missing IEND) to the workdir during a quota-wall flicker. Workaround
  that works: render to `/tmp` (tmpfs), then copy to the workdir with a
  PIL-load verification and retries.

## Limits (honest)

- The proof render is EEVEE-only; the groups were not tested in Cycles
  (Shader to RGB has no Cycles equivalent).
- The VRM character keeps its own MToon Outline node modifiers alongside
  the ENSO outline; they coexist in the proof render.
- The library is a clean-room re-implementation of published *concepts*
  (node names + descriptions). It is not Ensō, does not claim to be,
  and was not compared against Ensō's actual node trees (unavailable).
- The proof collapses each mesh to a single ENSO material, so per-part
  textures (dress cloth vs skin vs shoes) are not individually preserved
  in the proof render.
