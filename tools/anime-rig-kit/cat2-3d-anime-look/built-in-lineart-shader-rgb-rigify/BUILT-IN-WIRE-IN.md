# Built-in Blender wire-in — no download needed (Blender 5.2.4 target)

All three of these ship inside stock Blender 5.2. They are the zero-cost baseline
every downloaded tool in this category is measured against. Verified against the
Blender 5.2 LTS Manual on 2026-11-14.

## A. Cel / toon shading — Shader to RGB (EEVEE only)

Manual: https://docs.blender.org/manual/en/5.2/render/shader_nodes/converter/shader_to_rgb.html

The manual states it plainly: Shader to RGB is **EEVEE Only** and is "typically
used for non-photorealistic rendering, to apply additional effects on the output
of BSDFs" — e.g. "a color ramp on the output of a diffuse BSDF can be used to
create a flexible toon shader."

### Setup (the classic recipe)

1. Render engine: **EEVEE**. (Shader to RGB does nothing useful in Cycles — the
   EL4CTEO skill measured it returning a constant regardless of light in Cycles.)
2. Render Properties → Color Management → **View Transform: Standard**.
   Default AgX is built for photorealism and compresses/mutes exactly the flat,
   saturated colours stylised rendering needs.
3. In the Shader Editor, on the character material:
   - **Diffuse BSDF**, white, roughness 0 → **Shader to RGB** → **ColorRamp**
     → multiply over the base colour → Material Output.
   - Set the ColorRamp interpolation to **Constant**. Each stop becomes a hard
     shading band: 2 stops = classic two-tone anime; 3 stops adds a mid-tone.
     (Reference values from a published Blender 5 EEVEE study: 2-band transition
     at 0.42; 4-band stops at 0, 0.20, 0.42, 0.67.)
   - Colour the shadow band by **hue-shifting toward purple/blue**, not just
     darkening — grey/black shadows read muddy; hue-shifted shadows read like a
     film still.
4. Light with **one strong Sun key light** — a single sun gives the cleanest
   terminator between bands. (The EL4CTEO `toon_setup.py` in this pull-in drives
   the bands from one sun via drivers, so rotating the sun art-directs the shadow.)
5. Optional rim: Fresnel → Emission mixed in, for the anime rim-light edge.

### Caveats (from the manual — read before building on this)

- Using Shader to RGB **breaks the PBR pipeline**; results are unpredictable with
  ambient occlusion, contact shadows, soft shadows and screen-space refraction.
- Any upstream BSDF becomes **invisible to**: Screen Space Reflection, Subsurface
  Scattering, Alpha Clip and Alpha Hashed blend modes.
- "Shader to RGB node doesn't give expected results in render passes."
- Some effects need multiple samples to converge; arbitrary changes to noisy input
  may not convert to a smooth result.

## B. Outlines — two built-in routes

### B1. Line Art modifier (Grease Pencil) — the modern route

Manual: https://docs.blender.org/manual/en/5.2/grease_pencil/modifiers/generate/line_art.html

- Add a Grease Pencil object → Modifiers → Generate → **Line Art**.
- **Requires an active camera** — lines are only generated for what the camera sees.
- Source Type: **Scene** (all visible objects), **Collection**, or single **Object**.
  Supported source types: Mesh, Text, Curve, Surface, Curves.
- Edge types to enable: **Contour** (silhouette), **Crease** (angle threshold),
  **Intersection**, **Material Borders**, **Edge Marks**, **Loose**, plus
  **Light Contour** and **Cast Shadow** from a reference Light Object.
- **Line Radius** (stroke width) and **Opacity** per modifier; **Fill Strokes**
  (new in 5.2) emits filled shapes instead of outlines.
- Chaining panel: smooths/chains strokes, angle splitting, "Preserve Details".
- **Bake Line Art** bakes strokes for a frame range (baked modifiers deactivate
  after baking) — bake per shot for stable lines across a 48fps sequence.
- Known limitation (manual): no global cache — each Line Art modifier re-runs the
  full occlusion calculation, so several modifiers on different scene parts cost
  real time. Use Cache on the 2nd+ modifier in a stack where possible.
- Freestyle (Render Properties → Freestyle) is the older built-in line renderer;
  Line Art replaces it for most anime work.

### B2. Inverted-hull outline (modifier trick, no Grease Pencil)

- Add a **Solidify** modifier, small thickness, **Flip Normals** on, assign a flat
  black material with **Backface Culling** to the offset shell via material offset.
- Caveats: thickness is in world units (varies with object scale / camera
  distance), and it only outlines closed shapes with a silhouette. The downloaded
  add-ons in this pull-in (MochiToon, PD Toon Kit Lite, EL4CTEO skill) all automate
  this same trick — use them instead of hand-building it per character.

## C. Anime face control — Rigify (built-in, bundled with Blender)

Manual index: https://docs.blender.org/manual/en/5.2/addons/rigging/rigify/index.html
("Face Bones" and "Face" under Generated Rig Features; licence GPL; "This add-on
is bundled with Blender.")

Rigify is **not** an anime face rig out of the box — it is a general human
auto-rig with a face module. What it gives for anime face control:

1. Enable: Edit → Preferences → Add-ons → search **Rigify** → tick it.
2. Add → Armature → **Human (Meta-Rig)**.
3. In Edit Mode, Object Data Properties → Rigify Buttons → **Add Sample →
   super_face**: drops a face-bone construction (brow, eyelid, eye, cheek, lip,
   jaw, tongue, teeth bones + face master bone) at the origin — align it onto
   the character's head, then Generate Rig.
4. Generated face controls (Sidebar / pose): jaw, lips, brows, eyelids, eyes,
   tongue; a **face master bone** (sits at the head bone) scales/moves all face
   bones at once.
5. Sidebar sliders on the generated rig (per the manual's Generated Rig Features
   → Face):
   - **Mouth Lock** — 0 = jaw moves lips open freely; 1 = lips stay sealed
     while the jaw moves.
   - **Eyes Following** — 1 = eyelids + lower brow follow eye movement
     (realistic blink/look); 0 = no automation.
6. **Eyes and Teeth bones are NOT deforming** — bind eye/teeth geometry with
   Child Of constraints, not weights.
7. Manual's own caution: "Positioning face bones can be tricky… they are almost
   useless if you plan to make facial animation through shape keys. Consider
   removing face features from your character if they aren't really needed."
   → For Dream Girl: if expressions are driven by **shape keys** (mouth library
   / eye swaps — the Gumball-style cutout approach), Rigify face bones add little;
   if expressions are driven by **bones**, the face module is the built-in answer.
   Either way the face bones live on armature layer 1 and can be deleted cleanly.

## How this fits the owner's bar

These built-ins are the LOOK layer, not the movement layer: cel bands + Line Art
make a 3D model read as a 2D drawing, while realistic movement comes from the
rig/animation driving it. That split is exactly the V3/V4 bar — standing talking,
slight hand movement, head tilt, expressions changing at 48fps — where the model
must keep looking like the character (not orbs/cubes/shapes) while it moves like
a real person. Line Art's per-frame baking and the "boil on twos" wobble in the
downloaded add-ons are what keep the lines alive at 12 drawings/sec instead of
dead-still CG.
