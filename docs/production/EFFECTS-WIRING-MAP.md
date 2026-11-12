# Dream Girl Effects Wiring Map

Adapted from Cape Jones
`cape-jones-rig/gap-close-sound-edit-20261031/effects-wiring-map-20261031.md`.
The FORMAT transfers (system → shots, WIRED / PROPOSED / UNWIRED / GATE,
with counts). The EFFECT SYSTEMS are Dream Girl's, not Cape Jones's
(no god-ray/bloom from CJ — DG's systems are below).

## Status key

- WIRED: the effect is built, gated, and in a cut on main or a staged branch.
- PROPOSED: the effect is specced, not yet built.
- UNWIRED: the effect is named but has no spec and no build.
- GATE: the effect is built but awaiting the parent/owner gate.

## Effect systems

| System | What it is | Status | Wired to |
|--------|-----------|--------|----------|
| selective-colour | Type (a): full-colour character on B&W/pink world. Type (b): B&W character on full-colour/pink background. | WIRED | CUT 000B (Quezada a, Montray b, Ozzie wig sliver) |
| sketch-draw-on | Scene comes in like a sketch (faint outline → figure → full room, ink filling in). | WIRED | CUT 000A (D-01–D-08), CUT 000B (QD/OD/MD) |
| sketch-draw-out | Scene un-draws to the next scene (monotonic wind-down). | WIRED | CUT 000A (sketch-out, 11 stages) |
| belt-buckle-pop | Full-colour buckle/prop image pops onto white, then fades back in. | PROPOSED | CUT 000C+ (Janae vignette) |
| sparkle-swirl-logo | Bunny+heart logo + emblems (stars, hearts, moons) appear with sparkles and swirl. | WIRED | CUT 000A (Y-01–Y-12 swirl) |
| stand-aura | Quezada's blue + red spectral light-bodies (Stand). Procedural aura + generated frames + Blender Grease Pencil/shader. | WIRED | CUT 000B (SH shimmer), SFX demo (stand-awakening-v1) |
| transformation-flash | Ozzie #BEAUWAY → #DEADBEAU transformation burst + rings. | PROPOSED | CUT 000C+ (Ozzie transformation scene) |
| speed-lines | Radial + horizontal speed lines (Montray skate, action). | WIRED | CUT 000B (SL-01–SL-12), tools/sfx/anime_fx.py |
| impact-flash | White impact flash + starburst (hits, transformation peaks). | WIRED | tools/sfx/anime_fx.py |
| screen-shake | Screen shake for hits/explosions. | WIRED | tools/sfx/anime_fx.py |
| glow-composite | Bloom/glow + light-wrap + atmosphere + vignette (ffmpeg). | WIRED | tools/sfx/comp_glow.py |
| particles | Deterministic sparkle / magic / smoke / fire / explosion / speedlines. | WIRED | tools/sfx/fx_particles.py |
| energy-blast | Beam / rings / freeze / burst overlays (adapted as stand_aura.py). | WIRED | tools/sfx/stand_aura.py |
| line-boil | Procedural 3-frame line-wobble "living-line" post pass (Ed Edd n Eddy donor, via Crystal). | PROPOSED | All douga cuts (diary sketch feel) |
| diary-page | Diary page / manga panel border / torn diary edge transition. | PROPOSED | CUT 000D+ |

## Counts

- WIRED: 9 | PROPOSED: 5 | UNWIRED: 0 | GATE: 0

## Rules

- Every effect system names its tool + its source (Cape Jones / Crystal /
  Blender Extensions / our own code) and its licence.
- No effect ships without a gate (parent own-eyes, then owner verdict).
- A system moves WIRED → GATE → WIRED only through the gate; a failed
  gate moves it back to PROPOSED with the defect named.
