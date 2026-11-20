# Moho equivalent — free-equivalents sweep, 2026-11-20

## Verdict
COVERED — no new pull needed for the Moho slot itself. The cover is a
combination, and the one genuinely new piece (Rigby2D) was pulled as
the Spine/DragonBones cover; it doubles as the Moho cover.

## The cover, piece by piece
1. **Synfig Studio 1.5.5 — already docs-only in cape-jones PR #165.**
   GPL-3.0, bone rigging + vector tweening, Windows/macOS/Linux. This
   is the direct free Moho analogue (vector rig + tween). NOT re-pulled
   here: Synfig smoke tests are CLOSED (runtime refusal 2026-11-14),
   and the docs-only record already stands. Do not re-run.
2. **Rigby2D v0.5.1 — PULLED this sweep** (see `../rigby2d/`).
   Open-source (Apache-2.0) 2D skeletal animation editor: AutoRig
   layered PSDs, meshes, IK, physics, lip-sync from audio, render
   video, export JSON/.skel; JS/Rust/Godot/Unity runtimes. Linux
   AppImage verified + uploaded to the sweep Release. This is the
   strongest live Moho/Spine cover found.
3. **Blender Grease Pencil + DragonBones runtimes** — already in the
   stack. GP is the rig/animation CORE and stays it; DragonBones
   runtimes survive MIT (see `../dragonbones/`), editor gone.
4. **Enve — dead end, recorded.** Free/open-source (GPL-3.0) vector+
   raster 2D animation app, listed on every Moho-alternatives page —
   but marked **Discontinued / archived** (AlternativeTo, checked
   2026-11-20). Not pulled; do not chase.
5. **Wick Editor / TupiTube** — named on alternatives lists, both
   beginner-scale (browser-based / simple). Not pulled: they add nothing
   over Synfig + Rigby2D + GP for this production.

## Honest limits
- No single free tool matches Moho's full cut-out rig + smart-bone +
  physics package one-for-one. The honest statement is: Synfig covers
  vector rig/tween, Rigby2D covers skeletal/mesh/IK + game runtimes,
  Blender GP covers the core. That combination is the cover.
- Grease Pencil stays the rig/animation core. No new tool here is
  presented as a core replacement.
