# EP01 — Scene-by-Scene Real-Anime Production Plan
Owner order 2026-11-11: build the episode like real producers — one cut at a time, owner approves each cut before the next. NO still-holds as content, NO pan/zoom on a still, NO badly-cropped assemblies.

## The standard (from docs/ANIME-PRODUCTION-STANDARDS.md + ANIME STANDARD law)
- Playback 24 fps. Character animation ON TWOS standard = 12 fresh drawings/sec; ON THREES for slow/easy motion; ON ONES for action peaks.
- Layered drawing count: character + background plates + effects each carry their own drawings, so a busy second of finished footage holds drawings from several layers at once. Every cut ships with its drawing count stated, layer by layer, so the count is checkable.
- Pipeline per cut: layout (camera + staging) -> key poses (genga) -> in-betweens (douga) -> clean/color (shiage) -> background plates (multiplane, overscan) -> effects layer -> composite -> post (color/light language: bright diary pastel vs Ito dark pole).
- Rigs: Blender Grease Pencil 2D cutout puppets on rig/template-v1 (37 bones, 24 drivers, 10-drawing mouth library, 4-state eye sandwich + gaze, pose library). Pieces separated from the APPROVED cutouts — never one flat image bent as a single piece.
- Voices/SFX/music are laid in post; clips are built silent.

## Cut order (EP01)
1. CUT 001R — Tammy, 4 s: idle weight shift, breath, head turn toward camera, one blink, hair sway. Character on twos (48 drawings), room bg plate (2 parallax layers), sparkle/petal fx on threes. PURPOSE: prove the whole pipeline end to end on the lead before any other character is rigged.
2. CUT 002+ — set by the manga storyboard; order decided with the owner as cuts land.

## CUT 001R build steps
1. Piece separation of designs/tammy-figure-fullbody-v1.png (+ tablet): hair-back, hair-front, head/face base, eyes set, mouth set, neck/choker, torso/dress, arm L/R (upper/fore/hand), legs L/R, boots, tablet+hand. Each piece eye-checked against the source figure.
2. Puppet build on the template; pose library: stand, weight-shift L/R, head-turn steps.
3. Genga: 6 keys. Douga to 48 drawings on twos. Hair sway as its own mini-cycle.
4. BG plate: Tammy's room as diary space (pink, ribbons, plush shelf) — 2 layers with overscan for a slow real camera drift (camera moves, drawings don't slide).
5. FX: sparkle/petal layer on threes + one soft light sweep.
6. Composite at 24 fps, 4 s = 96 frames. Deliver MP4 + a contact sheet of all 48 character drawings + the drawing-count card. Owner verdict gates CUT 002.
