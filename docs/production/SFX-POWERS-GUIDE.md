# Dream Girl SFX / Powers Guide

How to build each Dream Girl power, with the tool that builds it.
Sources: Cape Jones `production/pipeline/` (energy_blast, anime_fx,
comp_glow, fx-particles, grades, sfx_gen), Mochiichao Crystal
`show/production/sfx-library/` (taxonomy) + `tooling/build-manifest/`
(sfx_pull, composite_shot), and free Blender Extensions (see
BLENDER-SFX-STACK.md). The METHOD transfers; the POWERS are Dream Girl's.

## Tool map (tools/sfx/)

| Tool | What it does | Source | Licence |
|------|-------------|--------|---------|
| stand_aura.py | Stand aura / burst / rings / beam (blue+red spectral) | CJ energy_blast.py, adapted | CJ repo (owner's) |
| anime_fx.py | Speed lines (radial), impact flash + starburst, screen shake, speed overlay | CJ anime_fx.py | CJ repo (owner's) |
| comp_glow.py | Glow / light-wrap / atmosphere / vignette (ffmpeg) | CJ comp_glow.py | CJ repo (owner's) |
| fx_particles.py | Deterministic fire / smoke / sparkle / speedlines / explosion / magic | CJ fx-particles.py | CJ repo (owner's) |
| grades.py | Colour grading | CJ grades.py | CJ repo (owner's) |
| sfx_gen.py | SFX generation (audio) | CJ sfx_gen.py | CJ repo (owner's) |

All tools are CPU-only (PIL/numpy/cv2/ffmpeg). No GPU needed.

## Power recipes

### Quezada's Stand (blue + red spectral light-bodies)
- **AI lineage (generated frames):** Generate the Stand as a grid of stages
  (wisp → half → formed → manifested), conditioned on Quezada's sheet +
  the point-pose cell. Split by crop. Assemble on twos (12 dps).
  Demo: `episodes/ep01/storyboard/douga/000B/` (SH shimmer) +
  SFX demo `quezada-stand-awakening-v1.mp4` (4 stages × 12f).
- **Procedural aura:** `stand_aura.py --type aura --color blue` (left Stand)
  and `--color red` (right Stand). 2.0s @ 24fps. Composite onto the clip
  with screen blend. The aura is the glow field; the character art sits on top.
- **Particles:** `fx_particles.py --effect sparkle` for the Stand shimmer
  (rising wisps). `--effect magic` for the awakening column.
- **Glow:** comp_glow with a GENTLE glow only. Do NOT use the
  `energy-blast` preset on selective-colour footage — it turned the whole
  frame magenta/pink and destroyed the blue/red (proven 14:20 CT Nov 12).
  Use `--glow 0.25` (subtle) or a DG "stand-aura" preset (gentle bloom,
  preserves blue/red). A DG stand-aura preset is owed.
- **Blender lineage:** Grease Pencil trace of the generated Stand frames
  (overlay mandatory) + emission shader (blue left, red right, white core,
  Shader-to-RGB → Color Ramp → Emission) + gentle compositor bloom.
  The generated frames are the reference; the Blender version is the deliverable.

### Ozzie transformation (#BEAUWAY → #DEADBEAU)
- **Burst:** `stand_aura.py --type burst --color pink` (transformation flash,
  white core + pink outer). 1.0s @ 24fps.
- **Rings:** `stand_aura.py --type rings` (awakening shockwave, 3 rings).
- **Impact:** `anime_fx.py --impact --frames 3` (white flash frame 0 +
  starburst, fades). Play on the transformation peak.
- **Particles:** `fx_particles.py --effect magic` (rising sparkle column
  during the transformation) + `--effect explosion` (the burst peak).
- **Shake:** `anime_fx.py --shake-input` (screen shake on the impact, magnitude 18).
- **Blender lineage:** Grease Pencil morph (do-rag → wigged → zombie) +
  camera orbit + zoom (measured transformation beats: Prism Nana 738f/30.78s).

### Montray skate (trick, eggplant, speed)
- **Speed lines:** `anime_fx.py --speed-lines` (radial, 90 lines, shimmer)
  for the trick peak. `fx_particles.py --effect speedlines` (horizontal
  streaks) for the ride. CUT 000B uses SL-01–SL-12 on ones (24 dps).
- **Impact:** `anime_fx.py --impact` on the land (M-11 squash).
- **Particles:** `fx_particles.py --effect smoke` (skate dust on land).
- **Shake:** `anime_fx.py --shake-input` on the impact (magnitude 18).

### Sketch draw-on / draw-out (scene transitions)
- **Draw-on:** generated D-cells (4 stages, 12f each). No tool — the
  drawing IS the effect.
- **Draw-out:** exact reverse of the draw-on (monotonic wind-down).
  Never oscillate (owner 23:16 CT).
- **Buckle pop:** full-colour buckle/prop image on white, then fade back in.
  (Janae vignette, proposed.)

### Logo / emblem swirl
- **Swirl:** generated Y-cells (12 stages, twos). Full build → peak →
  sustain → resolve arc. Density falls monotonically after the peak.
- **Particles:** `fx_particles.py --effect sparkle` (twinkle stars) overlaid
  on the swirl peak.

## Post-production (comp_glow presets — use with care)

| Preset | Use for | Do NOT use for |
|--------|---------|----------------|
| energy-blast | Cape Jones wrist blasters (white/yellow/cyan) | DG selective-colour (turns frame magenta — proven) |
| subtle (`--glow 0.25`) | General polish, Stand aura (gentle) | — |
| dream | Flashback / dream scenes | — |
| night-exterior | Purple streetlight scenes | — |
| neon-sign | Signage, LED strips | — |

A DG "stand-aura" preset (gentle bloom, preserves blue/red) is owed.
Do not use energy-blast on DG footage until that preset exists.

## Line boil (proposed)

Ed Edd n Eddy donor (via Crystal DONOR-PULLINS.md): procedural 3-frame
line-wobble "living-line" post pass, keyed per character. Gives the diary
sketch feel. Not yet built for DG. Proposed for all douga cuts.
