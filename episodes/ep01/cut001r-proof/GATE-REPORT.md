# CUT 001R PROOF — GATE REPORT (6B, 2026-11-22 ~07:15 EST / 12:15 UTC)

## Verdict: GATE FAIL (honest, measured — the renders finished, the composite is defective)

Run 69 completed the full pipeline (gate fire → 3 composites → encode →
PIL 96/96 → flash PASS → stage → DONE 12:01:57Z), but the own-eyes gates
FAIL: the composite does not carry the character pass. The staged proof must
NOT go to the owner as a passing deliverable. What it proves: the gate, the
pullback-with-retry, the regate, the composite template on a complete
sequence (comp 1-24, run 62), the encode, PIL verify, and check_flash all
work. What blocks a pass is named below, with the exact fix.

## Deliverable (DEFECTIVE as staged — do not present as the proof)

- `dreamgirl_ep01_cut001r_proof_TEMP.mp4` — 1920x1080, 24fps, 96f, 4.000s,
  1,330,273 B, sha256
  `437024adadf8f3b4f50117d329837fafcb84566d3472bab569d6544f569cc2a9`
  (staged commit 18258d80, "6B proof mp4 (TEMP BED)"; API read-back:
  branch file size 1,330,273 B — matches local).
- comp batches on branch tools/production-line-v4 (API read-back verified):
  comp 25-48 e3b3d147 (79,716,695 B), comp 49-72 0c34969a (81,653,079 B),
  comp 73-96 da45717f (81,390,973 B). Branch comp_0080.png size 3,392,959 B
  — matches local. These staged frames carry the defect below and must be
  re-rendered and re-staged, not shipped.
- comp 1-24 (run 62, commit 0f6b3706) is CORRECT and stays.

## Measurements

- Run 69: GATE READY 11:39:39Z (4th fire of the chain); 13/13 SKIP lines
  incl. comp 1-24; PULLBACK 168 lines, ZERO PULLBACK RETRY; REGATE OK x3;
  COMPOSITE 25-48 (52s), 49-72 (46s), 73-96 (55s); ENCODE 24fps + TEMP BED;
  ffprobe r_frame_rate 24/1, nb_frames 96, duration 4.0; PIL VERIFY OK 96/96;
  check_flash.py PASS (wcag_2_3_1 PASS, japan_broadcast PASS, 0 general
  flashes, 1 red flash at 1/s max); DONE 12:01:57Z. No VM restart in run 69.
- Own-eyes gates (composite, 2026-11-22 ~12:05–12:12 UTC):
  - f61 gaze arrival — POSE READS, ARRIVAL MOTION FAILS. Eyes open, on
    camera in the still; but comp f49-vs-f61 eye-box diff 2.36 vs 16.97 on
    the character layer — the head turn that should arrive at f61 does not
    play in the composite.
  - f80 CLOSED — FAIL. comp_0080 shows open eyes with irises. The character
    layer char_0080 IS closed (closed lid line + lash ticks, no iris —
    crop-verified). The blink (char f77–84 CLOSED) never appears in any
    composite frame checked (f53/56/60/61/73/80/85/96 all open-eyed).
  - f96 end pose — STILL READS (character present, skin tone held, likeness
    consistent), but the cut as a whole FAILS on the two defects above.
  - comp 25-48 — CHARACTER ABSENT, all 24 frames. Own-eyes on comp_0030
    (empty room); torso-region mean RGB 131.5–132.0 across f25–f48 vs ~25
    with the character present, ~36 in run-62 comp 1-24.
  - Evidence: cut001r-proof/evidence/run69-gates/ (comp_0030/0049/0061/0080/
    0096, eye crops incl. char080 closed-eye crop, timing-001r.json,
    001r-manifest.json, 001r.gate.json, mp4 copy).
- Timing checker (timing_check.py v1-v4, scene register, no frame map —
  none exists for 001R): HEADLINE 2.25 effective dps (9 spans / 4.0s),
  FAILED class vs floor 12.0/sec. Spans: [1–14], [15–16], [17–18], [19–20],
  [21–22], [23–24], [25–48], [49–72], [73–96] — three 24-frame holds,
  exactly the three run-69 composite batches. Longest hold 24f from f25.
  Record: cut001r-proof/evidence/run69-gates/timing-001r.json.
- Delivery gate (delivery_gate.py v1-dg): 14 checks, 10 pass, 4 violations —
  (1) timing-not-failed-class 2.25 dps FAILED class; (2)
  timing-at-register-floor 2.25 vs 12.0; (3) audit-checklist-readable:
  QC-AUDIT-CHECKLIST.json DOES NOT EXIST in dream-girl (tooling gap, same as
  6A); (4) likeness-run-complete: no COMPLETE likeness run for this clip.
  Gate record: cut001r-proof/evidence/run69-gates/001r.gate.json.
- Safety: check_flash.py PASS on the encode (already run by the runner).

## Root cause (measured)

The composite template (`worktree/tools/comp/v4_comp_template.py`,
`add_image_seq`) loads each layer directory as an image sequence starting
from its first file, with node.frame_start=1, frame_offset=0,
frame_duration=len(files). Run 69's composite batches ran with
layers/character/ and layers/fx_merged/ MISSING files 0001–0024: the runner
SKIPs those batches as already-staged and only pulls back 25-48/49-72/73-96
per batch; ensure_local_batch is never called for 1-24 before compositing.
With the sequence starting at file 0025 instead of 0001, every batch's frame
mapping is wrong: 25-48 renders with no character at all; 49-72 and 73-96
render a held/wrong character frame (no blink, no head turn). The same
missing-files issue affects the fx_merged sequence — its timing is likewise
suspect (the stars are a static held layer, so the visual impact is small;
petal timing unverified). Run 62's comp 1-24, rendered with the full
0001–0024 dir, is correct — the template works when the sequence starts at
file 0001. The character layer itself is correct (f80 closed on the layer);
nothing in the character pass needs re-rendering.

## Fix (exact next step — for the parent / 199th successor)

1. The layer dirs are ALREADY completed on this box (done during diagnosis):
   layers/character/ now holds 0001–0096 (96 files, char0001 PIL-verified
   1920x1080) and layers/fx_merged/ holds 0001–0096 (96 files), pulled from
   the branch via gh api raw. layers/fx/ still holds only 0025–0096 (72
   files) — pull fx 1-24 too if a merge step needs it (composite uses
   fx_merged only).
2. PROBE FIRST (cheap proof, ~1 min): run the template for frames 79–80
   with the completed dirs into a probe out-dir (NOT comp_frames) and
   own-eyes check probe f80 — closed eyes = mapping fixed. PARKED: a
   sibling lane (_cut001r-chestline-fix-20261122) is running a character
   1-24 Blender render since 12:07Z — DO NOT run a second Blender while it
   runs; probe only after it exits and memory is back above the bar.
3. Then re-run composite_batch 25-48, 49-72, 73-96 (same template, same
   args), re-encode, re-run PIL verify + ffprobe + check_flash, own-eyes
   gates f61/f80/f96, timing checker, delivery_gate, re-stage comp batches
   + mp4 + this report (NO MERGE), notify the scene-production lane.
4. ALSO FIX THE RUNNER for the next chain: composite_batch must
   ensure_local_batch character/fx_merged 1-24 (or the full 1-96) BEFORE the
   first composite batch — a SKIP-as-staged batch must still be pulled back
   when a later step consumes the whole directory as a sequence. This is the
   same class of bug as the 52nd's pullback correction; it was not caught
   because comp 1-24 was staged in run 62 while its layers were never
   pulled back locally afterwards.

## Carried (not mine to decide)

- L4 §0.6 design decision (parent/owner). 3GB memory-bar decision
  (owner/parent call). QC-AUDIT-CHECKLIST.json missing (tooling gap);
  no likeness run (verify_proof.py does not exist in dream-girl yet).
- Step 6 deliver is NOT done: PRODUCTION-LINE-V4.md restage + final report
  wait on a passing 6B re-composite.
- NO-TEMP-STORAGE LAW (owner 2026-11-21): this lane's gate log + runner +
  comp frames live in /var/tmp by the chain's design — the comp frames are
  now ALSO on home disk (backup above) and the gate evidence + report live
  in the workdir (cut001r-proof/evidence/run69-gates/); whether the
  runner/log should move to a durable path remains a parent call, not mine.
