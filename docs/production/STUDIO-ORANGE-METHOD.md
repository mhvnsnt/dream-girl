# Studio Orange Method — How to Make 3D Look Like 2D Anime

> Source: Studio Orange (Trigun Stampede, Beastars, Land of the Lustrous,
> Godzilla Singular Point). Primary video: "How Studio Orange 'Cheats' 3D to
> Look Like 2D Anime" (Class Creatives + Hobbes Sakuga),
> https://www.youtube.com/watch?v=W117QR-9OHc
> Full research + demos: `~/workspace/_studio-orange-20261112/REPORT.md`
> (this lane's workdir) and the demos in
> `docs/production/studio-orange/demos/`.

## Plain-words version (read this first)

Studio Orange makes 3D models that read as 2D drawings. They do it with
four cheats, and every one of them is a *decision*, not a filter:

1. **Drop frames on purpose.** A 3D model wants to move smoothly every
   frame. A drawing moves in steps — it holds a pose for two or three
   frames, then snaps to the next pose. Orange makes the 3D model do the
   same: the body moves on twos, the cape or hair moves on ones. That
   stepping is what your eye reads as "drawn".
2. **Make the model wrong on purpose.** A real 3D face shades with a soft
   gradient. A drawn face has ONE clean shadow shape. Orange pushes the
   model's normals around so the light lands in flat bands, and their 2D
   artists redraw the face after the first pass. The model that ships in
   episode four is not quite the model that shipped in episode two —
   everything is local to the frame.
3. **Put 2D faces on 3D heads.** In Land of the Lustrous the whole
   character is 3D *except the mouth*, which is hand-drawn. In Beastars
   they bought a facial capture system, but the eyes and mouth are still
   finished by hand. The face is where the audience feels the character,
   so the face stays drawn.
4. **Layer the picture.** The final frame is never one render. It is a
   stack: painted background, cel-shaded 3D base, 2D character art,
   hand-drawn effects, light and shadow passes, glow, colour grade, grain.
   Each layer does one job. That is what makes it look textured instead
   of flat.

## 1. Stepped animation (animating on twos/threes in 3D)

**What it is:** the model holds each pose for 2 frames (twos) or 3 frames
(threes) instead of moving every frame. Fast things (cloth, hair, a cape)
can move on ones while the body stays on twos — the cloth reads as cloth
because it moves continuously, the character reads as drawn because it
does not.

**How to do it in Blender (free, built in):**
- Animate normally (keys on ones), then select the F-curves in the Graph
  Editor and add an **F-Curve Stepped modifier** (`frame_step = 2` for
  twos, `3` for threes). It holds each value for N frames without
  changing the timing. This is the exact tool for it — it was built for
  CG-to-stop-motion work.
- OR key with **Constant interpolation** and place keys every 2 frames
  (the traditional way — you choose exactly which poses survive).
- OR push the action down to an NLA strip and add the Stepped modifier to
  the strip (easier than curve-by-curve).
- Per-element stepping: put the body on twos and the cloth/hair on ones
  by giving them different modifiers. Never step everything the same —
  that is what makes it look dead instead of drawn.
- **Boil:** add a shape key with tiny random rim offsets, keyed flat,
  with an F-curve **Noise** modifier + a **Stepped** modifier
  (`frame_step 2`) so the outline wobbles on twos like a hand-drawn line.

**Dream Girl rule:** this is the same as the show's twos = 12 dps floor.
A 3D rig that moves on ones everywhere reads as CG, not anime.

**Demo:** `demos/demo_a_orange_cel_tammy.blend` — head turn keyed f1–f24
with Stepped modifiers (frame_step 2) on the head/neck rotation curves,
blink on Constant interpolation. Clip: `demos/cel_headturn_48f.mp4`.

## 2. Cel shading (flat bands, not soft gradients)

**What it is:** light lands in 2–3 flat bands (lit / shadow / deep
shadow) with a hard edge between them, instead of a smooth gradient.
That hard edge is the anime look.

**How to do it in Blender (free, built in, EEVEE):**
```
Diffuse BSDF → Shader to RGB → ColorRamp (CONSTANT interpolation, 2–3 stops)
             → Emission → Material Output
```
- Set the ColorRamp to **Constant** — that is what makes the hard band edge.
- Pick the band threshold so lit faces land in the lit band.
- View transform **Standard** (not AgX/Filmic) so the flat colours stay true.
- **Outlines (inverted hull):** a Solidify modifier, offset +1, flipped
  normals, a black material with backface culling, assigned via
  `material_offset`. Scale the thickness by the object's scale.
- **GOTCHA (found by testing): turn OFF cast shadows on the key light**
  (`light.use_shadow = False`). The hull encloses the object, so with
  shadows on, everything renders in the shade band.
- Free add-ons that do the same thing: **mochitoon**
  (https://github.com/kanaworksai-hue/mochitoon, GPL-3.0, Blender 4.2+,
  EEVEE, 6 highlight shapes, 13 palettes), **PD Toon Kit Lite** (free,
  GPL-3.0, Blender 4.2+, EEVEE), **MikuMikuToon** (Blender Extensions,
  GPL-3.0, Blender 4.5+). Paid reference only: PSOFT Pencil+ 4 (the
  actual Japanese industry shader — do NOT buy; the free ones above
  cover the job).

**Dream Girl note:** the Tammy rig v3 ALREADY has inverted-hull outlines
(`DG_outline_hull` Solidify + `TAMMY_outline` material). What it was
missing was the flat cel bands — its skin shader was a big procedural
node tree that reads as polygonal/square shading. Demo A replaces the
skin/dress/hair shading with clean 2-band cel and keeps the existing
hulls. The rig v4 upgrade lane takes this shader setup.

**Demo:** `demos/demo_a_orange_cel_tammy.blend` + `demos/cel_headturn_48f.mp4`.

## 3. 2D faces on 3D heads

**What it is:** the face — eyes, mouth, brows — is drawn (2D) and placed
on the 3D head, instead of modelling the face in 3D. The audience
empathises with a drawn face; a CG face breaks the feeling. (Inomoto:
"if we make the faces look like CGI, then the audience can't empathise
with the characters. That's why we still need 2D artists.")

**How Orange does it:**
- Land of the Lustrous: whole character 3D except the mouth, hand-drawn.
- **Automorph:** their tool that auto-morphs the 3D model depending on
  camera angle, so the face reads right from every angle. (Free
  equivalent: a driver that blends shape keys / bone poses by camera
  angle — a `camera angle → shape key` driver on the head. Same idea,
  built from Blender's own drivers.)
- **Camera-O-Matic:** their software that simulates flat 2D expressions
  regardless of angle. (Free equivalent: the same camera-angle driver
  above + Grease Pencil face planes parented to the head bone.)
- **Normal Map Painting:** 2D artists paint shadow/highlight guides
  directly on the 3D models, giving a hand-inked appearance from any angle.
- Beastars: facial capture bought and tested for months — but the capture
  is a GUIDELINE, reworked by hand. Mocap data is never used as-is.

**Dream Girl mapping:** this is the Quezada expression library
(eyes/mouths/brows as separate swappable pieces, mounted AT-LOCATION)
and the Tammy rig's `CTRL_face` (eyes 0–5, mouth 0–6). The pieces are
generated individually (1–5 at a time, never a whole sheet), each with a
real alpha channel, placed with a Grease Pencil overlay — never by eye.

## 4. Hair, fur, cloth — simulation, then hand-keyed

**What it is:** hair and cloth are simulated (so they have weight), then
corrected by hand (so they read as drawn). Simulation alone looks like
CG; hand-keying alone has no weight.

**Tools Orange used (from the video):**
- **Hair Farm** (Cem Yuksel / Cyber Radiance, 3ds Max plugin) — hair/fur/
  feathers; key innovation Hair Meshes (SIGGRAPH Asia 2009). Used on
  Beastars for detailed fur shots. PAID + 3ds Max host = NOT our route.
- **TyFlow** (Tyson Ibele, 3ds Max) — particle simulator that manages
  thousands of individual fur strands moving simultaneously. The plugin
  itself is FREE but the 3ds Max host is paid = NOT our route.
- **Free Blender equivalents (what we use):** hair curves + cloth
  simulation (built into Blender, free) + the **Wiggle 2** add-on for
  secondary motion (already on the Tammy rig: 23 chains, bake per frame).
  Fur discipline (Matsumi): do NOT show all textures in every cut —
  short fur (rabbits) not emphasised, long fur (wolves/sheep) emphasised
  per cut. Selective, not Pixar-everything.

**Fabric + weight + timing (the owner's words):** cloth sim gives the
weight; the TIMING is the acting — fabric follows the body a few frames
late, overshoots, settles. That lag is what sells weight. Key the
follow-through by hand after the sim.

## 5. Gemstone hair — how V-Ray renders gems, and the free Blender version

**What V-Ray does (the physics):**
- **Refraction:** light bends as it passes through. IOR 1.5–2.0 for most
  crystals, **diamond 2.417** (glass is 1.45 — diamond bends light 24%
  more). Set IOR per gemstone (ruby 1.76, emerald 1.57).
- **Dispersion:** white light splits into rainbow colours because each
  wavelength bends at a slightly different angle. V-Ray has a dispersion
  parameter driven by the **Abbe number** — lower Abbe = more dispersion.
- **Subsurface scattering:** light diffuses inside the stone, so it glows
  from within instead of looking like painted glass.
- **Sparkle:** small sharp highlights. In practice this is part render
  (many small area lights + HDRI) and part post-production (a sparkle
  effect added to the finished image).
- **Render settings:** high ray depth for reflections/refractions,
  adaptive sampling to kill noise without killing detail.

**The free Blender version (Cycles, built in, no add-on):**
Cycles has no native dispersion, so the free trick is the **Kirado
method** (Blendernation, 2012 — still the standard): THREE Glass BSDFs,
each tinted red / green / blue, each with a slightly different IOR
(R 2.40 / G 2.417 / B 2.44), combined with **Add** shaders. Each colour
bends at a different angle, so the light splits into a rainbow inside
the stone — the same physics as dispersion, faked with three glasses.
Add a Glossy BSDF mixed by Fresnel for the sharp surface sparkle, and
light it with several small area lights (9–12 in jewellery practice;
3–4 is enough for hair) plus a bright world. Max bounces 12 for
refraction. Diamond base colour #B9F2FF (icy blue).

**Dream Girl demo:** Tammy's cobalt hair rendered as gemstone — the
Land of the Lustrous look, on ONE character only. The owner decides
which character gets it; the demo is Tammy, it is NOT applied to the
rig or to anyone else.

**Demo:** `demos/demo_b_gemstone_hair_tammy.blend` +
`demos/gem_hair_tammy_front.png` + `demos/gem_hair_tammy_back.png`.

## 6. Motion capture — GOOD mocap, not just any mocap

**What Orange does (the method, not the gear):** pre-record the dialogue
first (pre-scoring), have in-house ANIMATORS do the mocap (not actors),
use the data as a GUIDELINE, then check it, detail it, sometimes
recapture. Inomoto played 40+ roles in Beastars himself. A 2–3 minute
Beastars scene = 6 months of work by 6 people. The mocap is reworked
with 2D principles (stepping, smears, exaggeration) — it is never used
as-is. ~120 cuts per episode of Land of the Lustrous started as mocap.

**Free tools (best first):**
1. **PoseCap** (CorridorTech, GitHub, free-unlimited, real-time, 100%
   local/private, native Blender add-on, GUI installer) — streams
   markerless full-body poses from a webcam to a character in Blender in
   real time. MediaPipe-based, CPU or CUDA. TOP PICK.
2. **FreeMoCap** (free, open-source, multi-camera 2+, ChArUco
   calibration, exports CSV/FBX/Blender files, offline).
3. **Open Mocap** (free, open-source Blender add-on, offline full-body
   video capture, real-time/offline hand tracking, retargeting).
4. **MediaPipe** (Google, free, Apache 2.0 — Pose 33 landmarks, Face
   Mesh 468, Hands 21/hand) — the base layer everything uses; already
   installed for CUT 001R v4.
- DEAD: BlendArMocap (abandoned since 2023, broken on modern Blender).
- Cloud free tiers are metered bait, not unlimited: Rokoko Vision
  30s/month, DeepMotion 60s/month non-commercial, Plask 15s/day,
  QuickMagic ~50s/month, Move One 30 credits once-per-lifetime.

## 7. Compositing / satsuei — the layering (Godzilla Singular Point)

**Verified:** the Godzilla film is **Godzilla Singular Point** (2021,
Netflix, 13 eps) — BONES (2D humans) + **Orange (3DCG kaiju + Jet
Jaguar)**. Director Atsushi Takahashi, CG directors Ryuichi Ikeuchi,
Yuji Koshida, Masashi Suzuki, compositing director of photography Yu
Wakabayashi. The kaiju are DELIBERATELY "other" — 3D monsters in a 2D
world read like people in suits (tokusatsu), which is intentional.

**Monster pipeline (CG World #274):** Yamamori designs → Kaneko
(concept artist) determines textures/colours (inspired by Noriyoshi
Ohrai's Heisei-era posters), each monster changed 5–6 times → CG team
consults the 2D imagery to bring the 3D models to life → Yamamori
supervised the animation.

**The layer stack (bottom → top) — the exact order:**
1. **Painted background** — the world, hand-painted.
2. **3DCG base** — cel-shaded models, stepped frame rates.
3. **2D character cels** — the drawn characters.
4. **2D hand-drawn effects** — smoke, lightning, energy, impact.
5. **Light / shadow passes** — the lighting that ties the layers together.
6. **Diffusion glow / depth of field** — the soft bloom that makes it feel
   photographed, not rendered.
7. **Colour grade** — one grade over everything, so the layers share a look.
8. **Grain / paper texture** — the final texture that makes it read as film.

The compositor's job is blending the layers so they feel like ONE
picture — "animation is slightly filtered and quite literally blurs the
lines between two different pieces of art." Special effects are requested
by the 2D artists, not invented in comp. Tool: After Effects (paid);
**free equivalent: Natron** (already in the Dream Girl toolchain).

**Demo:** the Quezada Stand as a layered light-body —
`demos/demo_c_stand_layering.blend`, layers
`demos/stand_layer_L1_base.png` (3D base),
`demos/stand_layer_L2_fx.png` (2D effects),
`demos/stand_layer_full.png` (full composite),
clip `demos/stand_pulse_24f.mp4`. The figure is a method stand-in, not
Quezada himself.

## 8. Other studios' hybrid methods (same grammar, different hands)

- **ufotable** (Fate, Demon Slayer): compositing is the magic — complex CG
  environments blended with hand-drawn characters through lighting passes,
  particle effects, post-processing (grain, chromatic aberration, lens
  flares, motion blur on the CG to match the 2D). "We're not replacing
  animators — we're giving them tools to achieve what was once
  unimaginable." (Koizuka, CG Director)
- **MAPPA** (Chainsaw Man, Attack on Titan): "The role of CGI is to
  complement each production process in a balanced way, in order to
  maximize the artistic expression of the hand-drawn animation."
  (Tannawa, CGI producer.) 3D background models for key scenes, 3D CG
  layout for precise positioning, 3D guide models during layout, all
  characters hand-drawn. "We wanted the freedom of camera movement that
  only 3D could offer, but we didn't want to lose the soul of 2D
  animation." (Araki)
- **Polygon Pictures** (Knights of Sidonia, BLAME!): full-CG pioneer;
  atmospheric sci-fi where 3D consistency outweighs hand-drawn charm.
  "We're not eliminating artists — we're redefining their roles."
  (Sawano, CG animator)

## 9. Free Blender NPR tools pulled in

| Tool | What it does | Licence | Link |
|---|---|---|---|
| mochitoon | Cute comic toon shading, EEVEE, 6 highlight shapes, 13 palettes | GPL-3.0 | https://github.com/kanaworksai-hue/mochitoon |
| painterly-25d | Any 3D scene → hand-painted 2.5D in one click; wobbling outlines on twos | GPL-3.0 | https://github.com/kanaworksai-hue/painterly-25d |
| senga-sketch | Any 3D scene → hand-inked manga pen sketch; hatching, screentone | GPL-3.0 | https://github.com/kanaworksai-hue/senga-sketch |
| kirapaint | Sparkly painterly 2.5D, crushed-diamond gloss, star glints | GPL-3.0 | https://github.com/kanaworksai-hue/kirapaint |
| kanaworks-sakuga-vfx | 90 hand-drawn anime VFX as flipbook sprite sheets (fire, water, thunder, wind, poison) | MIT code / KanaWorks_AI assets, free under $1M revenue | https://github.com/kanaworksai-hue/kanaworks-sakuga-vfx |
| Effekseer | Free open-source particle effects tool | open source | https://effekseer.github.io/ |
| MikuMikuToon | One-click toon shading for MMD models | GPL-3.0 | Blender Extensions |
| PD Toon Kit Lite | Anime Soft look, EEVEE | GPL-3.0, free | Blender Extensions |

## 10. What NOT to do

- **No interpolation / RIFE.** Banned by the owner. Stepping is the method;
  blending frames is the opposite of the method.
- **No whole-sheet piece generation.** Generate face pieces individually
  or 3–5 at a time, or the generator drifts. (Owner rule, 08:09 CT Nov 12.)
- **No placing pieces by eye.** Grease Pencil overlay on the template,
  or a measured overlay — never eyeballing.
- **No buying.** Hair Farm, TyFlow, PSOFT Pencil+, After Effects,
  Substance Painter are all paid — the free equivalents above are the
  route. No purchase list, no card.

## Handoff

- **Tammy rig v4 upgrade lane** (fe73d7bc): takes the cel-shader setup
  (§2) and the gemstone-hair shader (§5) from the demos. The cel shader
  is a node group in `demo_a_orange_cel_tammy.blend`; the gem shader is
  in `demo_b_gemstone_hair_tammy.blend`. Append, don't rebuild.
- **Quezada expression library lane** (c2035a47) + **rebuild lane**
  (a5d9dfc7): takes the 2D-faces-on-3D-heads method (§3).
- **SFX / powers lane** (414f0d63): takes the sakuga-VFX library
  (kanaworks-sakuga-vfx) + the layering stack (§7) + the Stand demo.
- **Satsuei stage:** the Natron compositing recipe is §7. Build it as a
  reusable Natron template, test on CUT 000B v1.
