# CHECKPOINT — CUT 110 (TERICO, THE SONG)
Lane: CUT 110 fill lane (subagent), 2026-11-15. Workdir: ~/workspace/_cut110-fill-20261115/
Stage target: ~/workspace/_panels-fill-20261114/repo/episodes/ep01/cut110-terico-song/ on branch cuts/panels-fill. NO MERGE, no PR.
Spec: 22s | 528f @24fps | twos | 264 unique drawings target (12.00/sec). Beats: A INTRO f1-240 (120) | B LABEL CU f241-384 (72) | C SMILE f385-528 (72).
Method: GENERATED WAY (CUT 101 v4 / CUT 103 / CUT 109): separately generated 2D drawings, sheet-conditioned, eye-gated, no interpolation, no AI inbetweeners, no Blender, no PIL composite frames, no pan/zoom (drift reads via key↔cell reframing only).
VOX-TERICO: MISSING_CLIP (no held voice ref). SFX: audience murmur f385-528 + vinyl crackle f241-384, synthesized stand-ins, disclosed.

## STATUS
- [x] 01:32 CT — Lane start. Konte CUT 110 read (storyboard-e-konte-v1.md ~L990). Skill + CAST Terico + CUT 103 GATE/PREPRO/assemble + CUT 109 GATE read.
- [x] Workdir created. CHECKPOINT.md created (this file).
- [ ] NEXT: read free_image_gen skill + CUT 104 PREPRO prompt format + cut103 make_crackle.py; write PREPRO.md; gate pre-pro.
- [ ] Horde: ONE real attempt, then route-switch.
- [ ] Keys K1/K2/K3 + 22 grids (A1-A10, B1-B6, C1-C6) via built-in generation, eye-gate each.
- [ ] Crop (per-grid true boundaries, detect_borders), contact sheets, re-gate cells.
- [ ] Assemble (frame_stills.txt route, -vsync cfr -r 24, exactly 528f), diff report, flash check, own-eyes gate frames.
- [ ] SFX synth (murmur + crackle) + sfx mux variant. SHA256SUMS. GATE/DIFF/FRAME-MAP reports.
- [ ] Stage + commit on cuts/panels-fill in coordinator worktree. Report back with measured numbers.

## ROUTE LOG
- (pending) Horde attempt 1.

## ROUTE LOG
- Horde attempt 1 (2026-11-15 ~01:35 CT): SUBMIT HTTP 403 KudosUpfront — 24.19 kudos required for 1344x768 request. BLOCKED. Route-switching law -> built-in generation. Gemini 403 — NOT used.
- Built-in generation: keys K1/K2/K3 + 22 grids, batches of <=4 calls/turn. Refs: terico-v3.webp + terico-face-ref.webp + terico-vega-fullbody-1.jpg (leather jacket + bow tie).

## GATE LOG — GENERATION (eye-gated at full size vs locked v3 sheet + face close-up v1)
- K1 f001 intro-start — PASS. Leather jacket + bow tie, REFINED pendant (rectangular tag), vinyl at waist, warm smile, audience silhouettes, diary-pink wall. 1920x1280.
- K2 f241 label-start — PASS. Black vinyl, cream label, B&W ink Tammy drawing (big eyes, ink-hatch hair, cross under eye, bat-wing heart choker). Hair is black ink (konte: "blue hair as ink hatching" — B&W drawing, ink is black; disclosed). 2048x1152.
- K3 f385 smile-start — PASS-WITH-NOTE. Vinyl up at chest, warm satisfied smile, eyes crinkled, stage lights, audience. NOTE: label has garbled pseudo-text; framing tighter (head-and-shoulders) than K1. 2048x1152.
- A1 v1 — FAIL (skin): pale grey washed skin, fails skin-tone lock. UNUSED, retained. A1-r2 — PASS 12/12 (warm brown skin held, mouths cycle).
- A2 — PARTIAL 11/12: c01 UNUSED (angry/shouting face, wrong for warm line — CUT 103 B4 precedent). c02-c12 usable.
- A3 — PASS-WITH-NOTE 12/12: soft mouths; pink balloon-like foreground silhouettes at bottom corners (audience heads, disclosed).
- A4 — PASS 12/12. A5 — PASS-WITH-NOTE 12/12: grey HOODIE under the jacket in all 12 panels (wardrobe drift, disclosed; jacket+bow tie+likeness hold).
- A6 — PASS 12/12. A7 — PASS 12/12. A8 — PASS-WITH-NOTE 12/12: white shirt, NO pendant (wardrobe drift, disclosed); pink curtain + string-light BG.
- A9 — PASS 12/12. A10 — PASS-WITH-NOTE 12/12: near-B&W manga wash, pale grey skin (style drift, disclosed); quiet landing mouths; beat-end slot.
- Beat A usable: 119 cells + K1 = 120 drawings = 120 slots. COMPLETE, 0 holds.
- B1 — PASS 11/12: label rotates (U/tilt/down); c03 UNUSED (scribbled/melted face at the turn). B2 — PASS-WITH-NOTE 11/12: c05 UNUSED (scribble); label redraw slightly simpler, anchors hold.
- B3 — PASS 12/12. B4 — PASS 11/12: c12 UNUSED (scribble); pink-splatter BG treatment (disclosed).
- B5 — PASS 12/12. B6 — PASS 12/12 (upright returns at end).
- Beat B usable: 69 cells + K2 = 70 drawings for 72 slots; SHORT 2 -> 2 disclosed holds (K2 4f beat-start + b1c07 4f at the upside-down peak).
- C1 — PASS-WITH-NOTE 12/12: label = silver INGOT emblem (not diary drawing, disclosed). C2 — PASS 12/12: label reads "UNFORTUNATELY HUMAN" clean (CUT 103 continuity).
- C3 — PASS 12/12. C4 — PASS-WITH-NOTE 12/12: vinyl label BLANK black (disclosed). C5 — PASS 12/12 (ingot label again).
- C6 — PASS 12/12 (softest smile, beat end).
- Beat C usable: 72 cells + K3 = 73 drawings for 72 slots; 1 spare (c1c01).
- BG plate bg-stage-plate.png — PASS. Empty small stage, warm lamps, diary-pink wall + blank notes, audience silhouettes. Continuity record; cells carry their own BG.
- GENERATION COMPLETE: 3 keys + 23 grids (22 + A1 v1) + 1 plate = 276 grid cells cropped, 262 unique drawings slotted, 264 exposures, 2 holds.
- LABEL NOTE: MS beats (A/C) show the show label (UNFORTUNATELY HUMAN / ingot / blank) at small size; the CU (Beat B) reveals the diary-page Tammy drawing — the konte's diary-on-objects motif. Disclosed in PREPRO + GATE-REPORT.
- CROP: all 23 grids cropped on TRUE detected borders (pair gap 35 — pairs are 31px apart, CUT 109's 30 missed them). Manual lines: b2 (no borders — even 4x3 division, contact-verified clean), b4 (outer top/left estimated from siblings), b5 (right edge = image edge). Contacts b2/b4/b5/a5/c2 eye-checked: NO seams, no slivers. 276 cells total.

## ASSEMBLY + GATE (2026-11-15 ~07:48-07:57 CT)
- assemble110.py: MAP 262 entries, 528f, 262 unique (11.91/sec), 2 holds.
  Stills 262 (JPEG q95), frames 528 links, timesheet 528 rows. Quota wall
  flickered at still s124; service restarted once mid-retry (duplicate exec
  sent by mistake); state checked on disk, resumed, 262/262 done.
- Encode: image2 -framerate 24, -vsync cfr -r 24, -frames:v 528, crf 18.
  ffprobe: 528f, 22.000s, 24fps, 1920x1080. Silent mp4 34,454,056 B,
  sha256 e890d19c759578f0b292e8950bcef2938acc78687978cd13b5e105e9f3f75d7b.
- Diff (DIFF-REPORT.md): intra 266/266 ~0%, boundary 261/261 real changes,
  0 near-zero, min 3.476% mean 14.73%. Flash: max 37.88% at f241 (cutaway
  cut) + 22.76% at f245 (key->cell settle); all other pairs <20%; NO strobe.
  Strict bar FAIL at those two beat-boundary steps -> tier V3.
- Own-eyes gate (10 frames from delivered mp4): PASS-WITH-NOTES (f001 PASS,
  f120 hoodie note, f240 A10 wash note, f241 K2 money shot, f245 reframing
  note, f312 R45 step reads, f384 ends mid-turn 315deg, f385 ingot pendant
  + garbled label note, f528 soft end PASS).
- SFX: crackle 6s + murmur 6s synthesized. First mux (-itsoffset) collapsed
  both clips to 0-6s — caught by per-second RMS check; rebuilt with adelay,
  re-verified (silence 0-10s, crackle 10-16s, murmur 16-22s). SFX mp4
  34,700,475 B, sha256 44acf5457bf3db47dc884694a069158e4854a56fd47e999254a72cf16b80c319.
- Reports written: GATE-REPORT.md, DIFF-REPORT.md (CUT 109 header fixed),
  FRAME-MAP.md (262 ranges, generated from timesheet.csv), NOTES.md,
  PROVENANCE.md, README.md, SHA256SUMS.
- VERDICT: GATE PASS, Tier V3. VOX-TERICO MISSING_CLIP. Next: stage to
  coordinator worktree on cuts/panels-fill, commit, NO merge, NO PR.

## ROUND 1 — QUALITY LOOP run 109 (2026-11-15 ~02:32–09:00 CT)
Lane: CUT 110 ROUND 1 improvement lane (subagent). Target: V2 -> V2-fixed
(V3 blocked on VOX-TERICO). NO MERGE, no PR, same branch cuts/panels-fill.
- [x] Gaps (run-109 measured): (1) 262 unique = 11.91/sec, 2 holds;
  (2) A10 beat-end cells pale/B&W wash at f240; (3) f245 reframing settle
  (key full-bleed -> cell pillarbox, 22.76% lum jump).
- [x] Quota wall LIVE whole round: /home/hatch writes failed 02:32-~09:00 CT.
  Built in /var/tmp/cut110r1/stage/ (full cut-dir copy); gen originals in
  /var/tmp/cut110r1/gen/ (+ backup /opt/cut110r1/gen/). Nothing deleted.
  Quota cleared ~09:00 CT; staged + committed from there.
- [x] Generation (built-in, 5 calls): a10-r2 (PASS skin, FAIL framing pop
  rows 1-2 vinyl half-cut / row 3 full — UNUSED); a10-r3 (PASS 12/12, warm
  brown skin, consistent framing — USED); b7 (PASS scale, FAIL label
  drawing MIRRORED cross-left — UNUSED); b7-r2 (PASS chirality, FAIL label
  too large for 16:9 crop — UNUSED); b7-r3 (PASS chirality + scale; c05
  345deg + c04 0deg USED, c03 scribble, rest unused).
- [x] Crop: a10-r3 (detected borders, 458x400 cells), b7/b7-r2 (manual even
  division 448x448), b7-r3 (detected borders, 425x422 cells). Contacts
  eye-checked: no seams. 336 cells total (276 v1 + 60 round 1).
- [x] Assembly: MAP 264 entries / 528f, 264 unique = 12.00/sec, 0 holds.
  Beat B cells full-bleed 16:9 center-crop to match K2; A/C stay
  fit-in-1080 (16:9 crop decapitates Terico — eye-tested a9c01).
  RENDER FIX: 14px trim on all four sides of every cell — panel-border
  slivers showed as full-height lines at f243 (right, ~97% width) and f383
  (left, frame-x ~49); caught on own-eyes gate, fixed, re-verified gone.
- [x] Encode: silent mp4 34,882,841 B sha256
  27d92ac9855259d2b6d38e199451e5165cc4dee3d609c7bce09f22bbe8c531d7; SFX mp4
  35,002,118 B sha256
  b14074bab7ded98b6045c2f0e029f7dc9b09578e2545ffa8bdeecab2b1e58c0e.
  ffprobe: 528f, 22.000s, 24fps, 1920x1080. SFX RMS re-verified
  (silence 0-10s, crackle 10-16s, murmur 16-22s).
- [x] Diff: intra 264/264 ~0%, boundary 263/263 real, 0 near-zero, min
  4.094% mean 14.34%. Flash: max 25.82% at f241 ONLY (deliberate cutaway
  cut, down from 37.88%); f243 13.10%, f245 0.42%, f385 7.68%. No strobe.
- [x] Own-eyes gate (11 frames from delivered mp4, gate/eyes-r1/): f001
  PASS, f120 PASS-WITH-NOTE (hoodie), f217 PASS, f240 PASS (skin fixed),
  f241 PASS (money shot), f243 PASS (full-bleed, no line), f245 PASS
  (settle gone), f312 PASS, f381 PASS (345deg), f383 PASS (upright, no
  line), f385 PASS-WITH-NOTE (ingot/garbled label), f528 PASS.
- [x] Reports: GATE-REPORT.md (R1 rewrite), DIFF-REPORT.md, FRAME-MAP.md
  (264 ranges, via new frame_map110.py), timesheet.csv, SHA256SUMS.
- [x] VERDICT: GATE PASS, Tier V2-fixed. V3 BLOCKED on VOX-TERICO
  (MISSING_CLIP — no voice reference exists; nothing invented).
- [ ] NEXT: stage to coordinator worktree on cuts/panels-fill, commit on
  top of b5883a85, push, NO merge, NO PR. (Staging attempted at ~09:00 CT
  after quota cleared — see git log.)
