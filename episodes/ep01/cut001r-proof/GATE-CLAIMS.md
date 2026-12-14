# CUT 001R PROOF — DELIVERY-GATE CLAIMS (FINALISED 2026-11-22, run 69)

## Self-judgment

The 001R proof is the FIRST REAL SCENE built the layered way (Studio Orange:
BG plate / character drawings / effects as separate layers, composited at
satsuei) — and the character pass fixes the v2 cut's known defect instead of
inheriting it. The v2 open-eyes-at-f80 defect is FIXED at the root in the
CHARACTER LAYER: the v2 HEAD_CLOSED art was a partial paint-over (iris remnant
above the lid line, reading half-open at full-frame scale); the keys were never
broken. New HEAD_CLOSED_TRUE art (median cheek skin, closed lid line + lash
ticks) was painted from the approved HEAD_OPEN and verified in render: f73 HALF
(closing), f80 CLOSED (genuinely shut, no iris), f85 HALF (opening). The blink
is real — on the layer.

BUT THE COMPOSITE DOES NOT CARRY IT. This is a FAILED DELIVERABLE, stated
plainly, and the failure is named here so the gate can record it honestly:

1. COMPOSITE 25-48 HAS NO CHARACTER AT ALL. All 24 frames are the empty room.
   Own-eyes verified on comp_0030.png; torso-region mean RGB 131.5 (bare room)
   vs ~25 when the character is present; identical 131.5–132.0 across f25–f48.
2. COMPOSITE 49-96 SHOWS THE CHARACTER BUT HELD, NOT PLAYING. No blink
   anywhere: eyes open at f53/f56/f60/f61/f73/f80/f85/f96 (own-eyes). No
   head-turn motion: comp f49-vs-f61 eye-box diff 2.36 vs 16.97 on the
   character layer. The blink (char layer f77–84 CLOSED) never appears in
   any composite frame.
3. ROOT CAUSE (measured, not guessed): the composite template loads each
   layer directory as an image sequence starting from its first file, with
   node.frame_start=1. Run 69's composite batches ran with
   layers/character/ and layers/fx_merged/ MISSING files 0001–0024 — the
   runner SKIPs those batches as already-staged and only pulls back
   25-48/49-72/73-96 per batch; ensure_local_batch is never called for 1-24
   before compositing. Run 62's comp 1-24 (full 0001–0024 dir) is correct and
   proves the template works when the sequence starts at file 0001.
   FIX: pull character 1-24 + fx_merged 1-24 (+ fx 1-24) so the layer dirs
   hold the full 0001–0096 sequences, then re-run composite 25-48/49-72/73-96
   with the same template and args, re-encode, re-verify (PIL + flash +
   own-eyes f61/f80/f96), re-stage. A 2-frame probe (f79–80) with the
   completed dirs is the cheap proof of the fix before committing to full
   re-renders; the probe is PARKED behind the chestline-fix lane's Blender
   (character 1-24 render, started 12:07Z) — do not run a second Blender
   while it runs.
4. TIMING: 2.25 effective dps (FAILED class, scene floor 12.0) — the machine
   fingerprint of the defect: three 24-frame holds [25–48], [49–72], [73–96],
   exactly the three run-69 composite batches.

Honest tier: 24fps proof, 48 puppet exposures on twos = 12 unique drawings
per second body + transform-driven FX. It is V4 ACTING (likeness, skin tone,
blink, gaze arrival) but NOT 48 drawings/sec: 144 additional unique drawings
+ a 48fps master decision + a douga lane are still owed for 48dps, and the
proof must never be labelled V4 on dps grounds. Hair sway is baked into the
puppet planes, not a separate drawn secondary layer; drawn secondary douga
remains the named missing V4 piece. No voice exists (TEMP BED only, labelled
TEMP). No merge without owner say. The staged mp4 (commit 18258d80) and the
staged comp batches 25-48 (e3b3d147), 49-72 (0c34969a), 73-96 (da45717f) on
branch tools/production-line-v4 are DEFECTIVE as staged — they must be
re-rendered and re-staged, not presented to the owner as the proof.

## Measurements

- Blink test renders (fixed copy .blend, EEVEE): f73 HALF / f80 CLOSED (TRUE
  art) / f85 HALF — all own-eyes verified; evidence in
  cut001r-proof/evidence/ (blinkfix_f073/f080/f085.png + orig f080 + nohead).
- Deletion test: all 3 head meshes deleted -> faceless body (render path live).
  Depsgraph probe: only HEAD_CLOSED present under the forced state (scale 1.0,
  image HEAD_CLOSED.png) — render follows the keys; the art was the defect.
- Character pass: 96f, BG hidden, film transparent, .blend compositor OFF
  (clean layers; template grades). FX pass: petals + sparkle (transform-driven,
  NOT 32 drawings — the layout's 32 is the konte plan). Stars: static light
  layer (130 dots + 14 sparkles, 1 state held 96f, NOT drawings).
- Run 69 (2026-11-22): GATE READY 11:39:39Z (4th fire of the chain); 13/13
  SKIP lines incl. comp 1-24; PULLBACK 168 lines, ZERO PULLBACK RETRY; REGATE
  OK x3; COMPOSITE 25-48 (52s) STAGED e3b3d147 (79,716,695 B); COMPOSITE 49-72
  (46s) STAGED 0c34969a (81,653,079 B); COMPOSITE 73-96 (55s) STAGED da45717f
  (81,390,973 B); ENCODE 24fps + TEMP BED, 96f, 1920x1080, 4.00s, mp4
  1,330,273 B, sha256
  437024adadf8f3b4f50117d329837fafcb84566d3472bab569d6544f569cc2a9; ffprobe
  r_frame_rate 24/1, nb_frames 96, duration 4.0; PIL VERIFY OK 96/96;
  check_flash.py PASS (wcag_2_3_1 PASS, japan_broadcast PASS, 0 general
  flashes); mp4 STAGED commit 18258d800edb0c2f848e644aa128e053ca8c508e;
  6B-RENDERS-DONE 12:01:57Z. No VM restart during run 69.
- Own-eyes gates (run 69 composite, 2026-11-22 ~12:05–12:12 UTC):
  f61 gaze arrival — POSE READS (eyes open, on camera) but ARRIVAL MOTION
  FAILS (comp f49-vs-f61 eye diff 2.36 vs layer 16.97 — no head turn);
  f80 CLOSED — FAIL (eyes open in comp_0080; layer char_0080 IS closed —
  crop-verified); f96 end pose — STILL READS (character present, skin tone
  held, likeness consistent) but the cut as a whole FAILS on (1) and (2).
  Evidence: cut001r-proof/evidence/run69-gates/ (comp_0061/0080/0096,
  comp_0030/0049, eye crops, timing-001r.json).
- Timing checker (timing_check.py v1-v4, scene register, no frame map —
  none exists for 001R): HEADLINE 2.25 effective dps (9 spans / 4.0s),
  FAILED class vs floor 12.0; longest hold 24f (1.0s) from f25; longest
  internal hold 24f; 1f accents 0; spans [1–14], [15–16], [17–18], [19–20],
  [21–22], [23–24], [25–48], [49–72], [73–96]. Record:
  cut001r-proof/evidence/run69-gates/timing-001r.json.
- Delivery gate: see cut001r-proof/evidence/run69-gates/001r.gate.json
  (run after this claims file was finalised).
- Gates owed after the re-composite: own-eyes f61 (gaze arrival) / f80
  (CLOSED) / f96 (end pose, skin-tone + likeness check); check_flash.py PASS
  on the re-encode; timing checker; delivery_gate; stage
  episodes/ep01/cut001r-proof/.
