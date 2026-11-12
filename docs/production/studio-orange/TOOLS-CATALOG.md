# Studio Orange Tools Catalog — Free / Open-Source Equivalents

Every tool Studio Orange uses that is paid has a free top-level equivalent
below. No purchase list. No card. If a tool here is paid, the free
equivalent is the one we wire up.

## Cel shading / toon shading (Blender)

| Tool | What it is | Licence | Get it |
|---|---|---|---|
| Built-in cel shader (Diffuse → Shader to RGB → constant ColorRamp → Emission) + inverted-hull outlines (Solidify, offset +1, flipped normals) | The core Orange look, no add-on needed | Blender (GPL) | `demos/demo_a_orange_cel_tammy.blend` — the node setup is in the file, append it |
| mochitoon | Cute comic toon shading, EEVEE, 6 highlight shapes, 13 palettes, Blender 4.2+ | GPL-3.0 | https://github.com/kanaworksai-hue/mochitoon |
| painterly-25d | Any 3D scene → hand-painted 2.5D in one click; outlines wobble on twos; oil-paint finish | GPL-3.0 | https://github.com/kanaworksai-hue/painterly-25d |
| senga-sketch | Any 3D scene → hand-inked manga pen sketch; hatching, screentone, stipple | GPL-3.0 | https://github.com/kanaworksai-hue/senga-sketch |
| kirapaint | Sparkly painterly 2.5D, crushed-diamond gloss, star glints | GPL-3.0 | https://github.com/kanaworksai-hue/kirapaint |
| PD Toon Kit Lite | Anime Soft look, EEVEE, Blender 4.2+ | GPL-3.0, free | Blender Extensions |
| MikuMikuToon | One-click toon shading for MMD models, Blender 4.5+ | GPL-3.0 | Blender Extensions |
| PSOFT Pencil+ 4 | The actual Japanese anime-industry toon shader | PAID — reference only, do NOT buy | (industry reference) |

## Stepped animation (on twos / threes)

| Tool | What it is | Licence |
|---|---|---|
| F-Curve Stepped modifier (`frame_step = 2` / `3`) | Built into Blender. Holds each pose N frames. The exact tool for Orange-style stepping. | Blender (GPL) |
| Constant interpolation keys every 2 frames | Built in. You choose exactly which poses survive. | Blender (GPL) |
| NLA strip + Stepped modifier | Built in. Easier than curve-by-curve. | Blender (GPL) |
| F-curve Noise modifier + Stepped modifier | Built in. The "boil" — outline wobble on twos. | Blender (GPL) |

## 2D faces on 3D heads

| Tool | What it is |
|---|---|
| Camera-angle driver → shape key / bone pose | Free equivalent of Orange's Automorph + Camera-O-Matic. A driver that blends the face by camera angle. Built from Blender's own drivers. |
| Grease Pencil face planes parented to the head bone | Free equivalent of the hand-drawn mouth/eyes on the 3D head. |
| Normal Map Painting | 2D artists paint shadow/highlight guides directly on the 3D model. Any painting tool (Krita, free). |

## Hair / fur / cloth

| Orange tool | Status | Free equivalent we use |
|---|---|---|
| Hair Farm (Cem Yuksel, 3ds Max plugin) | PAID + paid host | Blender hair curves + cloth sim (built in, free) |
| TyFlow (Tyson Ibele, 3ds Max) | Plugin free, host paid | Blender particle / hair system + cloth sim (built in, free) |
| (Wiggle 2) | — | Already on the Tammy rig: 23 chains, bake per frame |

Fur discipline (Matsumi): do NOT show all textures in every cut.
Short fur not emphasised, long fur emphasised per cut. Selective.

## Motion capture (GOOD mocap)

| Tool | What it is | Licence / cost |
|---|---|---|
| PoseCap (CorridorTech) | Markerless full-body from webcam → Blender in real time, native Blender add-on, 100% local/private, CPU or CUDA. TOP PICK. | Free, unlimited |
| FreeMoCap | Multi-camera 2+, ChArUco calibration, exports CSV/FBX/Blender, offline | Free, open-source |
| Open Mocap | Blender add-on, offline full-body video capture, hand tracking, retargeting | Free, open-source |
| MediaPipe (Google) | Pose 33 / Face Mesh 468 / Hands 21 per hand. The base layer everything uses. | Free, Apache 2.0 |
| BlendArMocap | DEAD — abandoned since 2023, broken on modern Blender. Do NOT use. | — |
| Rokoko Vision / DeepMotion / Plask / QuickMagic / Move One | Cloud free tiers are metered bait (30s/mo, 60s/mo, 15s/day, ~50s/mo, 30 credits once). Not unlimited. | — |

Orange mocap method: pre-record dialogue first, in-house ANIMATORS do the
mocap, data is a GUIDELINE reworked with 2D principles, never used as-is.

## Gemstone rendering (V-Ray → Blender)

| V-Ray feature | Free Blender equivalent |
|---|---|
| IOR (diamond 2.417) | Glass BSDF IOR 2.417 |
| Dispersion (Abbe number) | Kirado method: 3 Glass BSDFs (R 2.40 / G 2.417 / B 2.44) tinted R/G/B, combined with Add shaders |
| Subsurface scattering | Glass + volume / Translucent mix (or a faint SSS via Principled volume for thicker pieces) |
| Sparkle | Several small area lights + Glossy BSDF mixed by Fresnel + post sparkle |
| High ray depth | Cycles max bounces 12 (refraction), transmission 12 |

Demo: `demos/demo_b_gemstone_hair_tammy.blend` — the node setup is in the
file, append it. Diamond base colour #B9F2FF.

## Compositing / satsuei (layering)

| Tool | What it is | Licence |
|---|---|---|
| Natron | Free After Effects equivalent. The Dream Girl satsuei stage. Already in the toolchain (Natron 2.5.0). | Free, open-source |
| Blender Compositor | Built in. Glare (Fog Glow), Color Balance, grain via noise texture. Used in Demo C. | Blender (GPL) |
| After Effects | The industry tool Orange / satsuei uses | PAID — reference only, do NOT buy |
| OLM Smoother + F's plugins | Free After Effects plugins for anime compositing | Free |

Layer stack (bottom → top): painted background → 3DCG base (cel, stepped)
→ 2D character cels → 2D hand-drawn effects → light/shadow passes →
diffusion glow / DOF → colour grade → grain / paper texture.

## Anime VFX (hand-drawn effects)

| Tool | What it is | Licence |
|---|---|---|
| kanaworks-sakuga-vfx | 90 hand-drawn anime VFX as transparent flipbook sprite sheets (2048px + .flipbook.json): fire, water, thunder, wind, poison. Unity 6 URP / Godot 4 / web players. | MIT code / KanaWorks_AI assets, free under $1M annual revenue, commercial use included |
| Effekseer | Free open-source particle effects tool | Open source |
| Blender Grease Pencil + AI plugins | Hand-drawn FX in Blender | Blender (GPL) |

BANNED: RIFE, GMFlow VFI, Topaz Chronos/Apollo, SNM-VFI (pixel-blending
interpolation — violates the tweening rule).

## Tutorials / breakdowns watched for this pull-in

1. "How Studio Orange 'Cheats' 3D to Look Like 2D Anime" (Class Creatives + Hobbes Sakuga) — https://www.youtube.com/watch?v=W117QR-9OHc
2. "The Kaiju of Godzilla Singular Point" — https://videodb.org/the-kaiju-of-godzilla-singular-point/8dMbhHBqMTk
3. "Anime Cel Shader in Blender [EEVEE]" (Comfee) — https://www.youtube.com/watch?v=xuQC-HYRSNc
4. "Toon Shader | Blender Tutorial" — https://www.youtube-nocookie.com/embed/VE-B4yu4ysk
5. "New Anime Cel/Toon Shader for Blender 4.2 and Beyond [EEVEE] - PART 1" (Comfee) — https://www.youtube.com/watch?v=uCplB3zvQks
6. "Blender Anime Shader Tutorial | Clean Toon Shading in 3 Minutes" — https://www.youtube.com/watch?v=RyR12JJkTG4
7. "Toon Shader in Blender | Create Anime-Style Materials (With & Without Textures)" — https://www.youtube.com/watch?v=RM2yNZ4_cWs
8. "How I Made a 2D Looking Eggs Animation in Blender! (Tutorial)" (Zha Art) — https://youtube.com/shorts/5aHML0L9tyg
9. "How to Make Blender Look Like Stop-Motion" (Render Recipes) — https://www.instagram.com/reel/DaWRo-xxnPm/
10. "How to make a Realistic Diamond material in blender | Procedural node setup" — https://copyprogramming.com/howto/how-to-construct-a-diamond-or-other-gemstone-material-in-cycles
11. "How I made this anime scene - Breakdown" (MATA, After Effects layers) — https://www.instagram.com/reel/DeM2OhCIL_D/

Note: YouTube is IP-blocked from the build VM, so these were studied via
full transcripts (videodb), detailed summaries, and tested recipe docs.
Watch the actual videos in a browser for the full picture.
