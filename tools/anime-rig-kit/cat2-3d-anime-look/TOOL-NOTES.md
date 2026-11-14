# Category 2 — 3D anime character rigs that read as 2D (toon/cel shading, line art, anime face rigs)

**Pulled:** 2026-11-14 by the Cat-2 research+download worker (owner order 2026-11-14).
**Target:** Blender 5.2.4. Every tool below states its declared Blender compatibility
and says plainly whether it supports 5.2. Nothing here was run in Blender on this
VM (RAM tight; parent does all Blender proofs sequentially).
**Scope:** free only — no card, no payment, no account that needs a card. Licence
never gates use; source URL + licence are logged honestly per item.
**Layout:** one subfolder per tool in this directory; original filename + version kept.

> NOTE — sibling files in this same directory that are NOT Category 2 and were NOT
> pulled by this worker (do not touch; they belong to another lane):
> `VRM_Addon_for_Blender-4_10_5.zip`, `VRM_Addon_for_Blender-Extension-4_10_5.zip`,
> `add-on-mixamo-rig-v1.2.3.zip`, `add-on-mmd-tools-v4.5.14.zip`,
> `add-on-paperzhu-animehelper-extension-v2.5.0.zip`, and the extracted
> `el4cteo-blender-skills/` folder (that folder is the extracted copy of the same
> blender-stylized-npr skill archived here as `blender-stylized-npr-skill/`).

---

## 1. Malt — free NPR render framework (Blender add-on) ✅ DOWNLOADED

- **What it does:** A fully customisable real-time render framework for animation
  and illustration, with a built-in pipeline for stylised NPR. You write GLSL
  shader/pipeline code (VSCode integration, auto-reload, auto-generated nodes from
  GLSL functions) and Malt renders it live inside Blender as a render engine
  (Render Engine dropdown → Malt). This is the deep end: full control over the
  anime look, aimed at technical artists. Successor to the same author's BEER
  (see §9, dead).
- **Source:** https://github.com/bnpr/Malt — README + LICENSE saved in `malt/`
- **Version:** 1.0.0 Release — GitHub release tag `Release-latest`, published
  2026-03-29. Last repo push 2026-03-29 (no commits since; stable, not abandoned —
  it is a finished 1.0).
- **Licence:** MIT (LICENSE file in `malt/`; "Copyright (c) 2020-2022 BNPR,
  Miguel Pozo and contributors").
- **Files:** `malt/BlenderMalt-Linux.zip` (13,111,906 bytes) and
  `malt/BlenderMalt-Windows.zip` (9,756,437 bytes) — sizes match the GitHub
  release assets exactly.
  - SHA256 Linux: `dd4d92f9862eb8b306941201d88ad274971807caeee53e2301b134e4b0eb2a83`
  - SHA256 Windows: `2c1752e95e275f97453abc73a5bb34edc42803d4922b608072fe48086797878d`
  - Both zips verified intact (6,602 / 6,605 entries); `bl_info` inside both:
    name BlenderMalt, version (1,0,0,'Release'), **blender (5,1,0)**.
- **Blender 5.2.4 compatibility: NOT PROVEN — needs a Blender proof.** Declared
  minimum is Blender 5.1.0, and the README says "Latest Blender stable release",
  so 5.2.4 is above the minimum and should load — but Malt bundles Python-version-
  pinned dependencies and its last release predates 5.2. Also requires **OpenGL 4.5**
  and a dedicated Nvidia/AMD GPU is "highly recommended". Advanced users only;
  not a one-click look.
- **Install:** Blender → Edit → Preferences → Add-ons → Install… → pick the
  `BlenderMalt-*.zip` for your OS (install takes a few seconds; it extracts
  PyOpenGL, glfw and the Malt backend) → tick the box to enable → set the Render
  Engine dropdown to Malt. Docs: https://malt3d.com

## 2. MochiToon — cute comic toon shading, one click ✅ DOWNLOADED

- **What it does:** One-click cute comic-style toon art for EEVEE. Shadows take a
  colour from a palette instead of grey; hearts/stars/etc. highlights in 6 shapes
  (dots, hearts, stars, flowers, sparkles, moons), 13 palettes, hatching, rim
  light and outlines layered on top — "the look of a printed manga". Works on
  characters, props, logos, backgrounds. Designed to be driven by an AI agent
  in plain words ("fewer hearts", "make the edges glow").
- **Source:** https://github.com/kanaworksai-hue/mochitoon (Tokyo AI Visuals)
- **Version:** 0.3.3, released 2026-10-23.
- **Licence:** GPL-3.0-or-later (SPDX in `blender_manifest.toml` + file headers).
- **File:** `mochitoon/mochitoon-0.3.3.zip` (23,021 bytes; size matches release asset).
  SHA256: `ceaed47da7d7e694a9608f5d3c76fddcba30e82a8a5ca046377909742312378a`
  Zip verified intact (8 entries). Manifest: id `mochitoon`, version 0.3.3,
  **blender_version_min 4.2.0**, licence SPDX:GPL-3.0-or-later.
- **Blender 5.2.4 compatibility: IN RANGE, NOT PROVEN.** Minimum 4.2.0, no stated
  maximum; EEVEE. Should install on 5.2.4 — needs a Blender proof.
- **Install:** Edit → Preferences → Get Extensions → ⋮ menu → Install from Disk →
  pick the zip. One click applies the look; Revert restores.

## 3. Painterly 2.5D — hand-painted picture look, one click ✅ DOWNLOADED

- **What it does:** Turns any scene into a hand-painted picture in one click.
  Three layers at once: toon shading with brush strokes only along the
  light/shadow edge, hand-drawn outlines that **wobble on twos**, and a finishing
  filter like oil paint. 6 media (oil, gouache, watercolour, crayon, coloured
  pencil, **anime cel**) × 5 presets; Shuffle changes brush direction/colours/
  shadow and line tints/paper. The **anime cel** medium is the directly relevant
  one for Dream Girl. Works with no materials/lights; Revert brings everything back.
- **Source:** https://github.com/kanaworksai-hue/painterly-25d (Tokyo AI Visuals)
- **Version:** 1.1.1, released 2026-11-08.
- **Licence:** GPL-3.0-or-later.
- **File:** `painterly-25d/painterly_25d-1.1.1.zip` (56,967 bytes; matches release).
  SHA256: `29041ee8e7673e570f72153eda6260cef6a089232df0c538f093d81db2bf683e`
  Zip verified intact (10 entries). `bl_info`: name "Painterly 2.5D", version
  (1,1,1), **blender (5,0,0)**.
- **Blender 5.2.4 compatibility: IN RANGE, NOT PROVEN.** Declared Blender 5.0+,
  EEVEE. 5.2.4 is inside the stated range — needs a Blender proof.
- **Install:** Get Extensions → ⋮ → Install from Disk → pick the zip.

## 4. Senga Sketch — hand-inked manga pen drawing, one click ✅ DOWNLOADED

- **What it does:** Turns any 3D scene into a pen-and-ink drawing. Reads light and
  shadow, lays hand-drawn hatching where it gets darker, inks outlines + inner
  contour lines, finishes on paper. 8 media (manga G-pen, graphite, charcoal,
  ballpoint, sumi ink wash, engraving, manga screentone, stipple) × 8 papers.
  Most relevant as a **line-art / manga-ink reference pass** and for B&W manga
  intro frames (the show's B&W-manga-over-pink language), less as the main
  character look.
- **Source:** https://github.com/kanaworksai-hue/senga-sketch (Tokyo AI Visuals)
- **Version:** 1.0.0, released 2026-11-09.
- **Licence:** GPL-3.0-or-later (plus a GPLv3 §7(b) attribution term in NOTICE.md:
  keep "Senga Sketch by KanaWorks_AI (@KanaWorks_AI)" in the description/
  documentation of anything conveyed based on it).
- **File:** `senga-sketch/senga_sketch-1.0.0.zip` (80,445 bytes; matches release).
  SHA256: `7c24d3bd00b34fe98573d0c5cbc0248413424b40bde92840585959110ea35be7`
  Zip verified intact (11 entries). `bl_info`: name "Senga Sketch", version
  (1,0,0), **blender (5,0,0)**.
- **Blender 5.2.4 compatibility: IN RANGE, NOT PROVEN.** Declared Blender 5.0+,
  EEVEE. Needs a Blender proof.
- **Install:** Get Extensions → ⋮ → Install from Disk → pick the zip.

## 5. KiraPaint — sparkly painterly 2.5D, one click ✅ DOWNLOADED

- **What it does:** Turns any 3D model sparkly and painterly in one click — surface
  broken into tiny glossy facets catching pink/cyan/violet/gold light, brush
  strokes, star glints on the brightest spots. 10 backgrounds × 4 styles (Kira,
  Soft Paint, Bold Ink, Dreamy), 2.5D slider from realistic render to painting.
  Never replaces your materials, so it undoes cleanly. Niche for Dream Girl
  (glitter/dreamy flourishes, title-card sparkle) rather than the main look.
- **Source:** https://github.com/kanaworksai-hue/kirapaint (Tokyo AI Visuals)
- **Version:** 0.2.0, released 2026-11-08.
- **Licence:** GPL-3.0-or-later (same §7(b) attribution term as Senga Sketch).
- **File:** `kirapaint/kirapaint-0.2.0.zip` (44,830 bytes; matches release).
  SHA256: `217bcd0fe2bee3c5f62a6be8abb43789922603f0e8cb7d86087173fd58824f1b`
  Zip verified intact (13 entries). Manifest: id `kirapaint`, version 0.2.0,
  **blender_version_min 5.0.0**, licence SPDX:GPL-3.0-or-later.
- **Blender 5.2.4 compatibility: IN RANGE, NOT PROVEN.** Declared Blender 5.0+,
  EEVEE. Needs a Blender proof.
- **Install:** Get Extensions → ⋮ → Install from Disk → pick the zip.

## 6. Blender Stylized NPR skill (EL4CTEO) — scripted toon/cel + Line Art setup ✅ DOWNLOADED

- **What it does:** An agent skill (Markdown + Python) that builds the stylised
  look reproducibly instead of by hand: `scripts/toon_setup.py` inserts an
  `NPR_Toon` emission group into materials (2- or 3-band cel shading, shadow
  tint, rim, hard specular), inverted-hull outlines with smoothed outline
  normals, anime-face custom normals via Data Transfer from an ellipsoid proxy,
  scene-wide Line Art, Grease Pencil, unlit export. Reversible (`--remove`
  restores materials, slots, modifiers, view transform). Two lighting modes:
  `--lighting key` (default; N·L against one sun via drivers — works in Cycles
  AND EEVEE, matches engine toon shaders) and `--lighting scene` (EEVEE Shader
  to RGB; reacts to every light + cast shadows). Sets View Transform Standard.
  This is the closest thing in the pull-in to a **documented, repeatable
  character-look pipeline** rather than a one-click filter.
- **Source:** https://github.com/EL4CTEO/blender-skills — skill
  `skills/blender-stylized-npr/` (SKILL.md + scripts/toon_setup.py + _bpyx.py).
- **Version:** repo v1.3.1 (released 2026-11-13); skill frontmatter v1.2.0.
  Repo pushed 2026-11-13 — actively maintained.
- **Licence:** MIT (repo licence; skill frontmatter also says MIT).
- **File:** `blender-stylized-npr-skill/blender-skills-main.zip` (6,253,155 bytes)
  — full-repo zipball, 267 files, verified intact. The skill itself is the
  3-file folder `skills/blender-stylized-npr/` inside it.
  SHA256: `a6e3426ef5c5ebeffb6bddd5346a09b72f44a82743194053f1c6d07eccd6e2ff`
- **Blender 5.2.4 compatibility: WRITTEN FOR 5.3 — NEEDS A CHECK.** The skill
  description says "Stylized / NPR looks in Blender 5.3". Target 5.2.4 is OLDER
  than the skill's stated version, so a 5.3-only API call is possible. The
  underlying techniques (Shader to RGB, Line Art, Data Transfer custom normals)
  all exist in 5.2 — but the script itself needs a Blender proof run on 5.2.4
  before trusting it.
- **Install / use:** not an add-on — read `skills/blender-stylized-npr/SKILL.md`,
  then run `blender -b file.blend -P toon_setup.py -- --objects Hero --bands 2
  --rim 0.4 --outline 0.004`, or import as a module (`import toon_setup as t;
  t.run(objects=["Hero"], bands=3, outline=0.004, rim=0.4)`).

## 7. Built-in Blender: Line Art + Shader-to-RGB cel shading + Rigify face rig — NO DOWNLOAD

Full wire-in written to `built-in-lineart-shader-rgb-rigify/BUILT-IN-WIRE-IN.md`.
Verified against the Blender 5.2 LTS Manual on 2026-11-14. Summary:

- **Shader to RGB** (EEVEE only): Diffuse BSDF → Shader to RGB → ColorRamp
  (Constant interpolation = hard bands) → base colour. View Transform Standard.
  Single Sun key light. Hue-shift shadows purple/blue. Manual caveats: breaks
  the PBR pipeline; upstream BSDF invisible to SSR/SSS/alpha modes; render
  passes unreliable.
  Manual: https://docs.blender.org/manual/en/5.2/render/shader_nodes/converter/shader_to_rgb.html
- **Line Art modifier** (Grease Pencil): needs an active camera; Scene/Collection/
  Object sources; Contour/Crease/Intersection/Material Borders/Light Contour/
  Cast Shadow edge types; Line Radius, Opacity, Fill Strokes (5.2); Bake Line Art
  per frame range. Plus the inverted-hull Solidify trick as the second route.
  Manual: https://docs.blender.org/manual/en/5.2/grease_pencil/modifiers/generate/line_art.html
- **Rigify face rig** (bundled add-on, GPL): Human Meta-Rig → Add Sample →
  super_face → Generate Rig. Jaw/lips/brows/eyelids/eyes/tongue + face master
  bone; Mouth Lock and Eyes Following sliders; eyes/teeth bones are
  non-deforming (Child Of). Manual's own caution: face bones are near-useless if
  facial animation is via shape keys — relevant to the Gumball-style mouth/eye
  swap approach.
  Manual: https://docs.blender.org/manual/en/5.2/addons/rigging/rigify/index.html
- **Blender 5.2.4 compatibility: YES — these are stock 5.2 features.** No proof
  of existence needed; the proof is the look on a real character.

---

## NOT obtained free (with why)

### Goo Engine — NO free compiled binary exists; source only
- **What it is:** DillonGoo Studios' custom Blender build for 3D anime — four
  custom EEVEE shader nodes for NPR (Shader Info splitting diffuse/cast/self
  shadows/ambient + half-lambert), Light Groups, Grease Pencil 3.0 features.
  The reference implementation for "3D that reads as 2D anime".
- **Source:** https://github.com/dillongoostudios/goo-engine (branch
  `goo-engine-main`; README saved in `goo-engine/README.md`).
  Features page: https://www.dillongoostudios.com/gooengine-features
- **Version / state:** repo pushed 2026-11-14 (actively maintained). Current build
  is based on **Blender 4.4**, renders with its own engine built on **EEVEE
  Legacy; Cycles is not included** (per the features page).
- **Licence:** GPL (Blender fork; GitHub reports NOASSERTION on the licence field,
  but it is Blender source under GPL by definition — log as GPL).
- **Why no binary here:** there are **no GitHub releases at all** — compiled
  binaries are distributed only via DillonGoo Studios' Patreon (their README:
  "Get the pre-built download on the Patreon page"). That is a paywall for the
  binary, not for the source. Building from source is the free route, but the
  repo alone is **825,828 KB (~806 MB) of git data before submodules and build
  libraries** — a full Blender-build checkout is multi-GB and a compile is far
  outside this worker's scope/RAM. **No Goo Engine binary was downloaded.**
- **Blender 5.2.4 compatibility: NO — it does NOT support 5.2.** It is a
  separate 4.4-based Blender build, not an add-on; it cannot be used inside
  Blender 5.2.4. A Goo Engine proof would mean running a second, older Blender
  (4.4-based) alongside 5.2.4 and comparing looks — a parent decision.
- **Also paid in the same shop (not pulled):** Goo Physics add-on, $20+ on
  Gumroad (Blender 4.1–5.2 / Goo Engine 4.1–4.4); DillonGoo character rigs are
  paid, personal-licence-only (no commercial use).

### PD Toon Kit Lite — free, but itch.io needs one browser click
- **What it is:** free one-click toon shader (Anime Soft look + inverted-hull
  outline, keeps textures/normal maps, never edits originals). The only tool
  here explicitly **tested on Blender 5.2** (4.5 LTS and 5.2, per the author).
- **Source:** https://pixeldreamerstudio.itch.io/pd-toon-kit-lite
- **Version:** 1.0.1, file dated 2026-11-04, 13 kB. **Licence:** GPL-3.0-or-later.
  Blender 4.2+, EEVEE.
- **Why not downloaded:** itch.io serves it behind a JS-driven $0 "purchase"
  flow — three curl attempts against itch's own `download_url` endpoint all
  returned the download *page* HTML instead of the zip (the signed token URL is
  a download-page URL; the real file fetch is JS-triggered and sets no cookie
  curl can carry). No account, no card, no payment — it just needs a real
  browser. Exact 30-second steps are in
  `pd-toon-kit-lite/README-NOT-DOWNLOADED.md`. **Needs a browser lane.**

---

## Paid references — noted only, NOT pulled in

These are the paid tools the free tools above replace. Do not buy; listed so the
parent can see what was deliberately skipped:

- **Pencil+ 4 Material for Blender** (PSOFT) — the Japanese anime-industry toon
  shader; paid download (~¥7,480), Blender 3.0–5.1, EEVEE, GPL-licenced add-on
  code but sold. Replaced by: Malt / MochiToon / EL4CTEO skill / built-in
  Shader-to-RGB recipe.
- **Pencil+ 4 Line for Blender** (PSOFT) — the companion contour-line add-on.
  It is listed as **free**, but download is from the PSOFT User Page (account
  required). Not downloaded — needs an account/browser step; logged here as a
  lead, not a pull. https://www.psoft.co.jp/en/product/pencil/blender/material/
- **Auto-Rig Pro** — paid auto-rig (Blender Market). Replaced by built-in Rigify.
- **Faceit** — paid facial mocap/shape-key tool. Replaced by built-in Rigify
  face module + shape keys.
- **MANI NPR** — stylised shading/lookdev toolkit, $39.99 course incl. add-on,
  tested on Blender 5.2.2 LTS. Replaced by the free tools above.
- **Style Engine** — one-click style add-on, $24.99 Personal, GPL-3.0, Blender
  4.2+. Replaced by MochiToon / Painterly 2.5D / EL4CTEO skill.
- **PD Toon Kit (full)** — $4.79 on itch.io (11 looks, rim/specular/shadow-tint,
  outline colour, reusable PD Toon BSDF node group). The free Lite is § above.
- **Goo Physics** — $20+, see Goo Engine section.

## Dead end checked, not pulled

- **BEER (Blender Extended Expressive Rendering)** — the free NPR system that
  preceded Malt (same author, bnpr). Stalled at UI Milestone #2 (Nov 2021);
  superseded by Malt. Do not chase it; Malt is the live version.

---

## What needs a Blender proof decision (for the parent)

No Blender was run by this worker. In proof order (most valuable first):

1. **Built-in recipe first** — Shader-to-RGB cel + Line Art on a real Dream Girl
   character in 5.2.4 (wire-in in `built-in-lineart-shader-rgb-rigify/`). Zero
   install, establishes the baseline look before any add-on is judged.
2. **MochiToon 0.3.3 + Painterly 2.5D 1.1.1** — the two one-click looks most
   likely to land the anime-cel read quickly; both in stated range for 5.2.4.
   Compare MochiToon (comic/manga) vs Painterly anime-cel medium on the same
   character, same pose.
3. **EL4CTEO toon_setup.py on 5.2.4** — written for 5.3; run it and see if it
   errors. If it runs, it is the only *repeatable, reversible, scripted*
   character-look pipeline here (key-lighting mode also works in Cycles and
   matches engine toon shaders — useful if the look ever leaves Blender).
4. **Malt 1.0.0 on 5.2.4** — needs OpenGL 4.5 + a real GPU on the proof machine;
   judge whether its power is worth its technical-artist cost vs the one-click
   tools. Last release 2026-03-29, predates 5.2.
5. **Senga Sketch + KiraPaint** — secondary looks (B&W manga ink; sparkle/
   dreamy). Prove only if the main look needs them.
6. **Goo Engine** — parent decision: accept a separate 4.4-based Blender build
   (Patreon binary or a multi-GB source compile) for a look comparison, or skip
   it — the stock-Blender + free-add-on stack may already reach the bar.
7. **PD Toon Kit Lite** — needs a browser lane to fetch the 13 kB zip first
   (steps in `pd-toon-kit-lite/README-NOT-DOWNLOADED.md`); it is the only tool
   here explicitly tested on 5.2, so it is worth the one click.
8. **Rigify face vs shape keys** — decide per character whether expressions are
   bone-driven (use the Rigify face module) or shape-key/mouth-library driven
   (Rigify face bones add little; manual says so). Do not build both systems on
   the same face.

## Judgement vs the owner's bar

The bar is realistic MOVEMENT with an anime LOOK — V3 standing talking, V4
slight hands/head tilt/expressions at 48fps, and the model must keep looking
like the character (not orbs/cubes/shapes). Everything pulled here is a *look*
tool; none of it moves a character. The right stack is therefore: a real rig +
realistic animation for movement, with one of these look layers on top so the
moving figure still reads as a 2D drawing. Line Art baked per frame and the
"wobble/boil on twos" in Painterly 2.5D / Senga Sketch are what stop the outlines
looking dead-still CG at 12 drawings/sec. Nothing here was chosen for
photorealism; all of it is cel/toon/line.
