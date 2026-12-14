# CUT 001R PROOF v3 — DELIVERY-GATE CLAIMS (FINALISED 2026-11-23, final gates)

## Self-judgment

The v3 proof fixes run 69's named defects at the source and the composite now
carries the character layer correctly in every frame. The chestline defect is
GONE from all 96 frames: the v3 gap-exact fill (3,299 texels, figure's own
RGBA only) closed the head/body junction slit, and the blink frames got the
same fix on the texture the .blend actually samples (HEAD_CLOSED_TRUE.png —
the v3 fill had never reached it, which is why f77–84 failed the char gate
until the 213th applied it). Composite 25–48 now HAS the character (run 69's
empty-room defect is gone — the template sequence-offset fix + completed
layer dirs). The blink now PLAYS in the composite: f80 is genuinely CLOSED
in comp_0080, no iris, lash line visible. f61 eyes land on camera. f96 end
pose holds. All four own-eyes gates on the STAGED v3 frames PASS (f30, f61,
f80, f96 — full frames, this gate run). comp_0001 is NOT regressed: slit
pixels read skin (163,118,96) / (162,115,96) / (161,117,95), identical to the
205th's post-fix values.

BUT THE TIMING FLOOR IS STILL NOT MET, stated plainly: 4.75 effective dps
(BELOW BAR, scene floor 12.0) — improved from run 69's 2.25 FAILED class, but
still below the floor. The cut is a 4-second held look + one blink; the floor
is an action-cut floor and this cut is a held acting beat. The machine
fingerprint changed with the re-render (19 spans now vs 9 in run 69 — the
v3 re-render/re-composite carries more per-frame change), and the longest
hold is 48f (2.0s) from f49. The delivery gate will record this as a
violation honestly. Two tooling gaps from run 69 are UNCHANGED and remain
parent calls, not mine to decide: QC-AUDIT-CHECKLIST.json does not exist in
dream-girl, and no COMPLETE likeness run exists for this clip
(verify_proof.py does not exist in dream-girl yet).

Honest tier: 24fps proof, V4 ACTING (likeness, skin tone, blink, gaze
arrival) but NOT 48 drawings/sec: 144 additional unique drawings + a 48fps
master decision + a douga lane are still owed for 48dps, and the proof must
never be labelled V4 on dps grounds. Hair sway is baked into the puppet
planes, not a separate drawn secondary layer; drawn secondary douga remains
the named missing V4 piece. No voice exists (TEMP BED only, labelled TEMP).
No merge without owner say. The v3 staged artifact (all 96 char + 96 comp +
mp4 on branch tools/production-line-v4, NO MERGE) is the proof of record;
run 69's defective staged bytes are superseded by the v3 commits.

## Measurements

- Chestline fix (213th successor, 2026-11-22): v3 gap-exact fill on padded
  HEAD_OPEN/HALF/CLOSED (shas 781b0149… / 6d9b1ecb… / fda5c7d3…) + v3 fill on
  HEAD_CLOSED_TRUE.png (new sha 579bf57f…, slit alphas 254/255) — every
  filled pixel is the approved figure's own RGBA (REAL-SOURCE-ONLY).
- Batch commits (branch tools/production-line-v4, NO MERGE): b1 char
  c118ed8e / comp 5f7f558c + char 63403927 / comp fe8b5598; b2 char 222c4e9c /
  comp 38ac6cb2 + char 29441e4d / comp be258eaf; b3 char f36e3b86 / comp
  557336ae; b4 char 01f87232 / comp 97ce5f13; mp4 04928922 (branch tip).
- Pull-back verified by this gate run: mp4 branch blob
  6c825ec45a152e5856e1453a1c206c5fed3dc800, size 1,538,432 B, sha256
  ed1fd0bc594f2ca928e66123df11a7d865aafc05b4aaf3d7e292c8ab160c1557; comp_0030
  927f9675…, comp_0061 3550d94b…, comp_0080 bbcf61ae…, comp_0096 c89642d0…
  — branch blob shas == local git hash-object, sizes identical.
- Own-eyes gates (this run, staged v3 comps, full frames): f30 PASS (eyes
  open, chest clean, no line); f61 PASS (eyes land on camera, chest clean);
  f80 PASS (blink — eyes genuinely CLOSED, no iris, chest clean); f96 PASS
  (end pose, eyes open, chest clean). Tammy present + tablet in hand + pink
  diary room in all four; bat-heart necklace, crosses, spiked choker intact.
- comp_0001 regression: slit pixels (840,350) (163,118,96), (880,386)
  (162,115,96), (920,386) (161,117,95) — skin, identical to the 205th's
  post-fix values. NOT regressed.
- mp4 vs comp frames: f0061 mean|diff| 2.454, f0080 mean|diff| 2.537 —
  encode loss only.
- Timing checker (timing_check.py v1-v4, scene register, no frame map):
  HEADLINE 4.75 effective dps (19 spans / 4.0s), BELOW BAR vs floor 12.0
  (above the 3.0 FAILED-class threshold); longest hold 48f (2.0s) from f49;
  longest internal hold 2f; 1f accents 0; interpolation_profile=False;
  uniform_unmodulated_rate=False; sub-threshold drift pairs 77; pacing 45.0
  change events/10s. Record: timing-001r-v3.json (beside this file).
- ffprobe (new v3 mp4): h264 1920x1080 24/1fps 96 frames duration 4.000s
  size 1,538,432 B; audio AAC 48kHz mono (TEMP BED).
- PIL verify: 96/96 staged comp frames OK (1920x1080); 96/96 mp4 decoded
  frames OK.
- check_flash.py on the new v3 mp4: PASS (wcag_2_3_1 PASS, japan_broadcast
  PASS, 0 general flashes, 0 red flashes, mean frame-to-frame delta 0.0027).
- Delivery gate: see 001r-v3.gate.json (run after this claims file was
  finalised). Expected violations, recorded honestly: timing-at-register-floor
  (4.75 vs 12.0), audit-checklist-readable (QC-AUDIT-CHECKLIST.json missing),
  likeness-run-complete (no COMPLETE likeness run). timing-not-failed-class
  PASSES on v3 (4.75 > 3.0) — the run-69 FAILED-class violation is closed.
- /var/tmp was wiped a 7th time (~11:12 EST, boot after the 213th's
  handoff); the skeleton was rebuilt by this gate run (bl524 symlink,
  4 canonical scripts sha-verified, Blender 5.2.4 LTS --version OK).
