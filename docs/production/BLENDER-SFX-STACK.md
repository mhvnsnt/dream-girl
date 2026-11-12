# Dream Girl Blender SFX Stack

Free Blender tools for anime SFX, wired into the Dream Girl Blender lineage.
No card. No purchase list. Free/open-source only.

## The stack

### 1. Paper Anime Render Helper (FREE, Blender Extensions)
- Source: https://extensions.blender.org/add-ons/paperzhu-animehelper-extension/
- Version 2.5.0 (Aug 2026). By Paper Zhu (Bilibili creator, 3D/2D cartoon + MMD).
- What it does: anime-style shading, outlines, highlights, glow. Purpose-built
  for 2D cartoon / NPR rendering. Completely free, no hidden fees, no paid features.
- Use for: the Tammy rig shading fix (smooth cel shading, not polygonal),
  Stand glow (emission + bloom), anime highlights.
- Install: Blender Extensions platform (Blender 4.5+), search "Paper Anime Render Helper".

### 2. Painterly 2.5D (FREE, open source, GPL-3.0)
- Source: GitHub (tokyoaivisuals), released Nov 8, 2026.
- What it does: turns any 3D scene into a hand-painted picture in one click.
  Toon shading + hand-drawn outlines that wobble on twos + oil-paint finish.
  Six media (oil, gouache, watercolour, crayon, coloured pencil, anime cel).
  Five presets (Blue-hour Night, Golden Hour, etc.). Shuffle changes brush
  direction/colours/shadow/line tints/paper.
- Use for: the anime cel media (the Dream Girl look), hand-drawn outlines
  wobbling on twos (the diary sketch feel), painterly backgrounds.
- Install: free ZIP download, Blender 5.0+, EEVEE. GPL-3.0-or-later.
- By the makers of MochiToon and KiraPaint (same open-source page).

### 3. PD Toon Kit Lite (FREE, GPL-3.0)
- Source: https://pixeldreamerstudio.itch.io/pd-toon-kit-lite
- What it does: one-click toon shading. Anime Soft look (shadow band +
  soft specular), inverted-hull outline with adjustable thickness,
  toon render settings (EEVEE + Standard view, colours stay flat).
  Original materials never edited; Restore Original puts everything back.
- Use for: quick toon pass on a rig, outline control.
- Install: free download, Blender 4.2+, EEVEE. GPL-3.0-or-later.

### 4. MikuMikuToon (FREE, GPL-3.0)
- Source: https://extensions.blender.org/add-ons/miku-miku-toon/
- What it does: one-click toon shading, projected shadow (screen-space
  self-occlusion), outlines + bloom (independent width/colour/strength),
  bangs shadow back on the eyes. For MMD models (needs mmd_tools to import).
- Use for: the toon/bloom/outline METHOD (the projected-shadow math and
  the bloom settings transfer to any rig, not just MMD).
- Install: Blender Extensions, Blender 4.5+. GPL-3.0-or-later.

### 5. Cel-shader method (MIT, implement in our own code)
- Source: blender-stylized-npr skill (EL4CTEO, MIT, GitHub).
- Method (clean-room, implement in `tools/rig/v2/toon_setup.py`):
  - Cel shader: Diffuse → Shader to RGB → constant Color Ramp (2–3 bands)
    → Emission. Bands: 2 (lit/shadow, classic anime) or 3 (adds a mid band).
  - Outlines: inverted hull (Solidify modifier, offset +1, flipped normals,
    black material, backface culling) OR Line Art (Grease Pencil, contour +
    crease + intersection from camera).
  - Anime faces: transfer custom normals from a simple ellipsoid proxy
    (Data Transfer modifier, use_loop_data=True, CUSTOM_NORMAL,
    loop_mapping='POLYINTERP_NEAREST'), masked by a face vertex group.
    (Face shadows from real normals look blotchy — the proxy fixes it.)
  - Bloom and AO fight the flat look. Keep the world dim and uniform, one
    key light + maybe a rim light.
  - EEVEE, view transform Standard (not AgX/Filmic) for true flat colours.
- Use for: the Tammy rig v4 shading fix, the Stand emission shader,
  all Blender-lineage anime shading. This is the method the rig v4 lane uses.

## What is NOT in the stack (paid, skipped)

- Boil (Superhive, paid) — 154 animated materials, 31 boiling effects.
  Not free. Do not buy. (The boil method is documented above via the
  free tools; if a boil effect is needed, build it with Geometry Nodes.)
- Toon Shader for Blender, 205 Looks ($35, Superhive) — paid. Not free.
  Do not buy. (The cel-shader method above covers it.)

## Grease Pencil FX (built into Blender, no add-on needed)

- **Glow effect**: on a Grease Pencil object, makes it bloom. Use for
  Stand auras, glowing eyes, magic items. Threshold + strength adjustable.
- **Speed lines**: draw one, Array Modifier + Tilt to repeat into a burst.
  Or draw a bunch manually. Focus lines (radial): draw or use a particle
  system of line objects + Line Art modifier.
- **Blur / pixelate / wave / etc.**: Grease Pencil visual effects, per object.
- **Trace Image to Grease Pencil**: import a reference image and convert it
  to editable Grease Pencil strokes. Use for tracing the generated Stand
  frames (the Blender lineage demo method).
