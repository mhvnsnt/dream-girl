# Built-in Blender toon setup — Line Art + Freestyle + Shader-to-RGB cel shader

**No download.** Everything here is stock Blender (4.2 LTS / 4.4 / 4.5 / 5.x).
Grounded in the Blender 4.4 Manual, checked 2026-11-14:

- Shader to RGB node:
  https://docs.blender.org/manual/en/latest/render/shader_nodes/converter/shader_to_rgb.html
- Line Art modifier:
  https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/generate/line_art.html
- Eevee supported nodes (Shader to RGB is Eevee-only):
  https://docs.blender.org/manual/en/latest/render/eevee/materials/nodes_support.html

## 0. Scene setup (do this first)

1. Render engine: **EEVEE** (Shader to RGB does not work in Cycles — it is
   constant there; the EL4CTEO script's `--lighting scene` mode documents the same).
2. **Render Properties → Color Management → View Transform: Standard.**
   AgX/Filmic desaturate flat cel colours; Standard keeps the bands the colours
   you picked.
3. Lights: one **Sun** as the key (direction = shadow direction), plus a soft
   fill. Shadows on the Sun ON if you want cast-shadow bands.
4. Work in **Material Preview / Rendered** viewport to see the bands live.

## 1. Two-band anime cel shader (the core recipe)

In the Shader Editor, for each skin/cloth/hair material:

```
Diffuse BSDF (colour = BASE colour, Roughness 1.0)
      │
      ▼
Shader to RGB ──► ColorRamp (Interpolation: CONSTANT)
      │               Stop 0.00–0.50 : SHADOW colour (darker, slightly cooler/desaturated)
      │               Stop 0.50–1.00 : LIT colour (= base colour)
      ▼
Material Output (Surface)
```

- **Why it works:** Shader to RGB converts the lit BSDF result into a colour.
  The constant ColorRamp quantises it into hard bands — no gradient, no soft
  terminator. That is the anime look.
- **Manual's own words:** "a color ramp on the output of a diffuse BSDF can be
  used to create a flexible toon shader" and the node is "typically used for
  non-photorealistic rendering".
- **3 bands:** add a middle stop (e.g. 0.00–0.35 shadow, 0.35–0.65 mid, 0.65–1.00
  lit). 2 bands is the Dream Girl default; 3 bands for hero close-ups.
- **Shadow tint:** make the shadow stop a tinted version of the base (e.g. skin
  shadow = base × purple/blue), never pure grey/black — that is what keeps the
  diary-pink palette alive in shadow.
- **Manual warnings (real limits, not fine print):**
  - Using Shader to RGB "breaks the PBR pipeline" — results are unpredictable
    combined with ambient occlusion, contact shadows, soft shadows and screen
    space refraction. Keep those OFF or test per shot.
  - Upstream BSDFs become invisible to Screen Space Reflection, Subsurface
    Scattering, and Alpha Clip / Alpha Hashed blend modes.
  - "Shader to RGB node doesn't give expected results in render passes."
  - "Some effects require multiple samples to converge."

## 2. Rim light (Fresnel)

Add to the same material, AFTER the ColorRamp (mix it onto the banded colour):

```
Layer Weight (Facing) or Fresnel node ──► ColorRamp (CONSTANT, 0.00–0.85 black, 0.85–1.00 white)
      │──► Mix (Add) ──► Material Output
      └─ other input = banded colour from §1
```

- Use the **rim colour** (warm pink for Tammy, blue/red for Quezada's Stand
  bodies) as the Mix colour instead of white.
- Keep the ramp threshold high (0.8–0.9) so the rim is a thin edge, not a wash.
- The EL4CTEO `toon_setup.py` in this folder automates this (`--rim 0.4` default).

## 3. Hard anime highlight (specular)

```
Specular BSDF (or Principled, Roughness ~0.15) ──► Shader to RGB ──► ColorRamp (CONSTANT: 0.00–0.9 black, 0.9–1.00 white)
      │──► Mix (Add) onto the §1+§2 result
```

- Hard-edged white (or tinted) shape = the classic anime hair/eye shine.
- For eyes specifically: draw the shine as geometry/painted texture instead —
  shader spec on a curved eyeball wanders with the camera. Keep shader spec for
  hair and glossy cloth.

## 4. Inverted-hull outline (Solidify method — the reliable one)

Line Art (§5) gives drawn lines; the inverted hull gives a solid silhouette
outline that never gaps. Use both: hull for the body silhouette, Line Art for
inner detail lines.

1. Select the mesh. **Add Modifier → Generate → Solidify.**
2. Solidify settings: **Thickness 0.004** (for a ~1.7 m character; scale with the
   rig — 0.002 thin, 0.008 chunky), **Offset −1**, check **Flip Normals**,
   **Material Index Offset: 1**.
3. Add a second material slot to the mesh: the **outline material**.
   Outline material: Emission shader, colour near-black (0.05, 0.04, 0.06),
   **Material → Settings → Backface Culling: ON** (or Surface → Show Backface OFF
   in older Blender). The flipped hull renders only its backfaces = a clean
   outline shell.
4. **Known artifact:** hard mesh edges split the hull outline (the shell follows
   the faceted normals). Fix: smooth the outline normals — the EL4CTEO script's
   `--smooth-normals` writes an `NPR_OutlineNormal` attribute for exactly this.
   Alternative: bevel/weighted-normal the source mesh.
5. Outline thickness is in object space — if the rig scales, the outline scales
   too. Keep character scale at 1.0 and tune thickness per character, not per shot.

## 5. Line Art modifier (Grease Pencil outlines)

The manual: "The Line Art modifier generates stylized line art from the scene or
selected source collection or objects."

1. Add a **Grease Pencil** object (Add → Grease Pencil → Blank).
2. On it: **Add Modifier → Generate → Line Art.**
3. **Source Type:** Collection (the character's collection) or Object (the rig's
   meshes). Scene works but computes everything.
4. **Target Layer / Target Material:** the GP layer + GP material the strokes go
   into (make a dark GP material, thickness ~2–3 px at render res).
5. **Edge types to enable for anime:** Contour (silhouette), Crease (hard edges),
   Material boundary (for hair/skin/clothes seams), Intersection. **Light Contour**
   if you want shadow-edge lines from the key light.
6. **Bake Line Art** (modifier panel) bakes strokes for the frame range — bake
   before final render so playback/render doesn't recompute per frame.
7. **Limits (from the manual):** each Line Art modifier runs the entire occlusion
   calculation itself (no global cache yet — "Use Cache" mitigates it); lines are
   only generated for portions visible from the **active camera**; Line Art still
   loads the whole visible scene for correct occlusion unless an object's
   Line Art *Usage* property excludes it.

## 6. Freestyle (the render-time line pass)

- **Render Properties → Freestyle: ON.** Works in Eevee and Cycles.
- **View Layer Properties → Freestyle Line Set:** edge types — Silhouette,
  Crease, Border, Edge Marks, Suggestive Contours.
- **Freestyle Line Style:** thickness (absolute px or relative), colour, alpha,
  chaining (sketchy / multiple strokes).
- **When to use vs Line Art:** Freestyle is a render pass (no GP object, no bake,
  strokes are pixels). Line Art is geometry (editable strokes, GP materials,
  animatable). For Dream Girl: **Line Art is the primary** (matches the
  Grease Pencil rig pipeline); Freestyle is the fallback when a shot has no GP
  object in it.
- Note: Freestyle + Shader to RGB in one material is fine — they are independent
  passes. The manual's Shader-to-RGB example is literally "Simple toon shading
  with Shader to RGB and Freestyle".

## 7. Which outline where (Dream Girl rule of thumb)

| Part | Method |
|---|---|
| Body / hair silhouette | Inverted hull (§4) — never gaps, cheap |
| Face features, hair strands, clothes seams | Line Art (§5) — drawn, editable |
| Hard-surface props, whole-scene pass | Freestyle (§6) — zero setup per object |
| Eye shine / blush / face paint | Painted texture or GP strokes, NOT shader spec |

## 8. Automation in this folder

- `el4cteo-blender-skills/toon_setup.py` does §1–§5 in one command (bands, shadow
  tint, rim, hard spec, inverted-hull outline, smooth outline normals, optional
  Line Art pass) and `--remove` reverses it. See MANIFEST.md.
- `Paper Anime Render Helper` (zip in this folder) does the same from a panel,
  plus glow + cartoon skybox.

## 9. Quick checklist before a rig lane calls a shot "anime"

- [ ] View Transform = Standard (not AgX/Filmic)
- [ ] Render engine = EEVEE
- [ ] Bands are hard (constant ramp — no gradient terminator visible)
- [ ] Shadow colour is a tint, not grey
- [ ] Outline present on silhouette (hull) + inner lines (Line Art)
- [ ] Rim is a thin edge, not a wash
- [ ] Skin tone in shadow = same hue family as lit skin (no whitewash, no grey)
