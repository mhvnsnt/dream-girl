# THREAD 2 — ROTOSCOPING-LIKE REALISTIC MOVEMENT — CHECKPOINT

- Status: DONE 2026-11-13 ~01:48 CT
- Task: Research rotoscoping (history + technique), measure how Crazy Rari gets the rotoscoped feel from real frames, research how Dream Girl gets it in 2D douga with no mocap, name what's missing concretely.
- Workdir: ~/workspace/_living-worlds-study-20261113/thread2-rotoscoping/
- Deliverables (NOT staged to git — coordinator synthesizes):
  - REPORT.md — 55,336 B, sha256 a3c5dfc6f76742e641a460f6ef8bbe0d1a21ee00e3ff629b5cbff07ded75d569
  - CHECKPOINT.md — this file
  - measure_crazy_rari.py — 3,463 B (measurement script, reusable)
  - measure_output.txt — 5,584 B (raw measurement output)
- What was done:
  1. Read V4/V5 movement REPORT.md (43,151 B) + Crazy Rari REPORT.md (22,127 B) in full.
  2. Web research: rotoscoping history (Fleischer 1915, Disney, Bakshi, Linklater/Rotoshop, Uzumaki collapse), rotoscoping vs mocap vs AI video. 25 web sources + 8 local sources, title + URL each in REPORT §6.
  3. Measured Crazy Rari from the real video file (fb-crazy-rari.mp4, 24.0fps, 2,337 frames): per-window diff stats, frame-by-frame diff around 5 events (grapple, scream, muzzle flash, gun-barrel entry, lean-over), phase-correlation camera shifts per window, on-twos alternation quantification. Viewed t48.5 (grapple) + t62.5 (scream) key frames own-eyes.
  4. Checked dream-girl cut-tracker for cut statuses (CUT 101 v4: 8 genga + ~148 douga owed, branch unmerged).
  5. Wrote REPORT.md: rotoscoping history/technique, Crazy Rari measured recipe, 2D douga techniques + cut-by-cut mapping (000A–000F, Ozzie v3, Montray v3, CUT 101, character beats, finale, outro), 12-point gateable checklist, 12 concrete missing items, honest gaps §8.
- Key findings (for coordinator):
  - Crazy Rari moves ON TWOS like anime douga: grapple window 74% frames low-change, 57% near-frozen; scream f1481–1513 strictly alternates high/low for 29/33 frames; bursts go on ones (muzzle flash f1536–1571, diff 10–30 every frame, 0 frozen).
  - Camera is LOCKED within shots (median phase-correlation shift 0.00–1.57px/0.5s at 320×180 in 6 clean windows) — the "real camera angles" feel is ~46 hard cuts between ~10 locked angles, NOT a moving camera. This corrects the prior study's edge-diff reading (0.72 ratio = AI shimmer + cuts, not camera drift).
  - Crazy Rari has NO anticipation and NO measurable overshoot/settle — actions start with cuts. Dream Girl's hand-built anticipation/overshoot/settle is an edge OVER it, not a copy of it. Its holds are also more frozen than real anime (69% frozen lean-over) — our secondary-motion holds must be BETTER, not equal.
  - Top missing items: (1) no timing charts on any cut, (2) no anticipation/overshoot/settle on any entrance, (3) linear spacing in assembly, (4) holds 76.1% pixel-frozen vs 35.3% real, (5) head jumps 9–48px/frame, match <0.5 in 90% of frames, (6) no smears on fast moves, (7) flat 12 dps, no bursts/holds shape, (8) 50+ framing pops + logo pop, (9) background never rests yet often static, (10) no bold angles per cut, (11) no camera-mapped space except 000D room lane, (12) CUT 101 v4 unstarted — the proving ground.
- Nothing touched in running lanes (Montray satsuei, 000B satsuei, guardian Blender renders) — read-only measurement only.
- Disk: fine (110G/150G used at start). No quota block.
- Next step: coordinator synthesizes all 5 threads and stages once.
