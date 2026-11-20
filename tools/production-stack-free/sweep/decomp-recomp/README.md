# Decomp / recomp of paid animation & compositing tools — sweep 2026-11-20

## Verdict
One real lineage + one real clean-room reimplementation found; NO
decomp/recomp exists for Toon Boom Harmony, TVPaint, Moho, or Spine.
That absence is recorded honestly — nothing was invented.

## Found
1. **OpenToonz — the Toonz lineage (already known, not re-pulled).**
   Toonz (Digital Video S.p.A., Studio Ghibli's tool) was open-sourced
   by Dwango in 2016 as OpenToonz (BSD licence). This is the one genuine
   paid-animation-tool-to-open-source lineage in the field. Linux has no
   official build (see `../notes-opentoonz-zbrush/`); Tahoma2D carries
   the role in this stack.
2. **AniCraft v0.2.1 — PULLED this sweep** (see `../anicraft/`).
   Open-source (Apache-2.0) 2D animation editor written from scratch in
   pure Rust — a clean-room reimplementation of Adobe Animate,
   file-compatible with XFL/FLA/SWF (per the sibling fork's
   description; our own FLA test still owed). Linux AppImage verified
   against published SHA256SUMS and uploaded to the sweep Release.

## Searched, none found (2026-11-20)
- **Toon Boom Harmony:** no open reimplementation, decomp, or recomp
  found in web search (AlternativeTo/appbreakup listings show only
  alternatives — OpenToonz, Synfig, Pencil2D, Krita, Blender — not
  reimplementations). Harmony is subscription-only with no Linux build.
- **TVPaint:** no reimplementation found. Alternatives are OpenToonz /
  Krita (in stack) and Pencil2D (pulled this sweep).
- **Moho (Anime Studio):** no reimplementation found. Cover is Synfig
  (docs-only) + Rigby2D (pulled) + Blender GP.
- **Spine:** no reimplementation found. The free cover is DragonBones
  runtimes (MIT, editor gone — see `../dragonbones/`) + Rigby2D
  (pulled; exports JSON/.skel). Spine runtimes themselves are
  proprietary and were NOT pulled.

## Note
The AniCraft find is the sweep's decomp-angle result: a from-scratch
Rust editor in the Animate lineage, not a decompilation of Adobe's
code. That distinction is kept straight in its doc.
