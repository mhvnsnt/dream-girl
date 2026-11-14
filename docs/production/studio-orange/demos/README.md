# Studio Orange demos — what is here and how to run it

These are the EXACT scripts that built the three gated demos in the Studio Orange pull-in lane (2026-11-12). They are the proof, not a rewrite. Read `../STUDIO-ORANGE-METHOD.md` first — it explains each technique in plain words + the technical recipe + which lane each piece hands off to.

## Demo A — Orange cel shader + stepped head turn on the real Tammy rig (gated PASS 5/5 frames)
- `demo_a.py` — builds the cel materials (Diffuse → ShaderToRGB → constant ColorRamp → Emission) on dress/hair/accessories, keeps the original TAMMY_skin on the body (the face lives in its texture atlas — a flat cel skin kills the face), keeps the rig's inverted-hull outlines, Sun shadows OFF, diary-pink world, ortho camera, stepped head turn (−12° → 0°, F-curve Stepped frame_step 2) + blink via CTRL_face. Run against a copy of `tammy_rig_v3.blend` (PR #9 branch `rig/tammy-3d/tammy_rig_v3.blend`).
- `renders/cel_frame_0012.png` — the mid-turn blink frame (frame 12 of 24). `renders/cel_headturn_24f.mp4` — the 24f clip (24fps, 1.0s).
- The 5.5 MB Demo A .blend stays in the lane workdir (`~/workspace/_studio-orange-20261112/demo/out/demo_a_orange_cel_tammy.blend`) — too big for the Contents API path. The script + renders are the proof here.

## Demo B — Kirado gemstone hair on Tammy (gated PASS-WITH-NOTE)
- `demo_b.py` — builds the GEMSTONE_HAIR_cobalt material (three Glass BSDFs, IOR 2.40/2.417/2.44, Add shaders + Glossy/Fresnel sparkle) on a copy of the rig, 4 lights + white world, front 3/4 + back ortho cameras, Cycles. Full settings (640×640, 32 samples, 12 bounces) OOM on this VM — see `demo_b_lowmem.py`.
- `demo_b_lowmem.py` — the render path that actually landed: opens the saved demo .blend, 480×480, 16 samples, 6 bounces, subsurf 0, data-transfer off, dress hidden. Usage: `blender -b demo_b_gemstone_hair_tammy_v3.blend --python demo_b_lowmem.py -- front|back`.
- `demo_b_fix.py` / `demo_b_tint.py` / `demo_b_diag.py` — the three repair rounds (Principled skin body + brighter world + coloured pop lights; blue-dominant glass re-tint; the no-hull diagnostic that proved the outline hulls render as a solid black shell in Cycles).
- `renders/gem_hair_tammy_front.png` + `renders/gem_hair_tammy_back.png` — the gated renders. Face is blank (features live in the EEVEE-only TAMMY_skin atlas — disclosed in the method doc). ONE character only — the owner decides who gets gemstone hair.
- The 8.3 MB Demo B .blend stays in the lane workdir (`~/workspace/_studio-orange-20261112/demo/out/demo_b_gemstone_hair_tammy_v3.blend`).

## Demo C — Godzilla Singular Point layering on the Quezada Stand test (gated PASS)
- `build_c.py` — builds the scene: L0 diary-pink world → L1 blue + red spectral light-bodies (cel/emission, pulse driver `1.4 + 0.9*sin(floor(frame/2)*0.6)`, steps on twos) → L2 white 2D energy lines/sparks. Saves `renders/demo_c_stand_layering.blend`.
- `render_c.py` — renders ONE layer/frame per invocation (the VM OOMs on sequences): `L1` (3D base + pink world), `L2` (FX only, transparent), `pulse <frame>` (full scene at that frame).
- `composite_layers.py` — PIL satsuei: L1+L2 → glow (blurred bright parts, screen) → warm grade → 6% grain. (Blender 5.2's compositor has NO Composite node and NO Mix node in this build — the PIL/Natron route is the comp.)
- `renders/stand_layer_L1_base.png`, `stand_layer_L2_fx.png`, `stand_layer_full.png`, `stand_pulse_24f.mp4` (6 pulse states held 4f each, 24f/24fps/1.0s).
- The figure is a METHOD stand-in (abstract spectral humanoid in the Quezada point pose), NOT Quezada himself. The SFX/powers lane owns the real Stand build; this layering recipe goes to them.

## Environment notes (all three demos)
- Blender 5.2.4 LTS, headless: `xvfb-run -a env -u PYTHONPATH <blender> -b <blend> --python <script>`. One frame per Blender invocation (the VM OOMs on sequences; the PNG is written BEFORE the kill — check the FILE, not the exit code 137). Blender's `--python` errors do NOT change the exit code — always check the log.
- Blender 5.2 gotchas hit by these scripts: F-curves live in the action's channelbag; Glass BSDF `'SHARP'` is gone (use `'GGX'`); `render.tile_x/tile_y` are gone; compositor settings are input sockets, not properties; Blender's bundled Python has no PIL (use system python3).
