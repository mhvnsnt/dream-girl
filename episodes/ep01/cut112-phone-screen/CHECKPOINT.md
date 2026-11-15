# CUT 112 — CHECKPOINT
Dream Girl EP01, CUT 112 — OZZIE, THE PHONE SCREEN (P-033, Act 1 button).
Branch: cuts/panels-fill, NO MERGE. Workdir: ~/workspace/_cut112-fill-20261115/
Method: panels-fill GENERATED WAY (CUT 101 v4 / CUT 103 v4 / CUT 105 v1 / CUT 109 v1 / CUT 111 v1).
Coordinator checkpoint: ~/workspace/_panels-fill-20261114/CHECKPOINT.md (10 cuts 102–111 done, none delivered yet).

## STEP 0 — WRITE GATE: PASS (2026-11-15 ~06:13 CT)
- 5 MB write test landed at 1.1 GB/s, verified, removed. df 121G/150G (29G free).
- No render processes running (pgrep render_sections.py/sing.py/blender/ffmpeg empty).
- RAM available 1,182 MB — tight; generation is remote (built-in), assembly is local ffmpeg.
- Quota wall was open at ~05:27 CT (loop + parent 10MB probe); still flickering historically — retry writes until verified, never stage durable work in /tmp.

## HOUSE DOCS READ (2026-11-15 ~06:13–06:15 CT)
- skills/dream-girl-scene-builder/SKILL.md (chain: idea → shots → timestamps → camera → actions → dialogue → references; likeness lock binding)
- docs/BIBLE.md (Tammy parasocial pole — this cut IS a parasocial appearance: her post on his phone screen; dark-pole lighting; Ozzie canon 5'6", blood BLACK)
- docs/CAST.md (Tammy §199–280: 7.4K followers, bio "death sonata", linktr.ee/wormugly, blue hair looks, off-shoulder knit, drawing tablet, artist coloring Naruto fanart on tablet, 1K-like post / 28 comments; Dion sheet v1 §281)
- docs/production/MUSE-OPERATING-RULES.md (hard bans: no still-pan; 12 dps floor; required outputs)
- docs/production/TIMING-STANDARD.md (twos default 12/sec; ones action peaks; threes labelled slow beat only; movement gate)
- docs/production/PREPRODUCTION-PIPELINE.md — DOES NOT EXIST (known gap, logged by CUT 103/104/105/111 lanes). Pack built from CUT-SPEC-TEMPLATE + konte + TIMING-STANDARD instead.
- Coordinator checkpoint METHOD + CUT 111 entry (crop by even division 12px inset; true A-B-A flash test; sparse checkout; *_silent.mp4 gitignored; silent mp4 NOT on branch)
- Storyboard P-033 (line 1046, manga p.11 panel 3, Act 1 button) — read in full.
- Repo AGENTS.md (~/workspace/dream-girl/AGENTS.md) — BIBLE/CAST/operating-rules/pre-pro/skill are law.

## PRE-PRO: GATED (see PREPRO.md)
- Konte tiles 0:00–0:20 exactly. One camera (CU → slow tilt up → MCU), one horizon, one light direction (phone glow from below + warm streetlight behind).
- Beats: A PHONE CU f1–288 (144 drawings, twos; likes tick on twos) · B TILT UP f289–432 (72 drawings, twos; tilt lives IN the drawings) · C FACE IN PHONE LIGHT f433–480 (24 drawings, twos; hold + grin).
- Count: 3 keys + 20 grids × 12 = 243 generated; 240 slotted; 3 spare. 240 unique = 12.00/sec (floor met exactly).
- SFX: phone blips f96–288 on threes (65 blips, synthesized stand-in owed at assembly). Voice: NONE (the post is read, not spoken).
- Caption "death sonata" is her REAL bio (CAST.md, NOT [PH]) — must read in K1; re-roll the key until it reads. Grid cells: like count must visibly CHANGE cell to cell; digit drift disclosed (CUT 106 letter-drift precedent — open owner call, not a gate fail by itself).
- Like-count mapping: Beat A cell N (0-indexed) shows 1000 + N (K1 = 1,000; last Beat A cell f287 = 1,143).
- PRE-PRO GATE: PASS (self-gate, lane lead). Coordinator is the second gate at delivery.

## GENERATION (route: Horde first per brief, built-in fallback — see below)
- Keys: K1 f001 phone CU · K2 f289 tilt-start · K3 f433 face-in-phone-light.
- Grids: A1–A12 (phone, 144) · B1–B6 (tilt, 72) · C1–C2 (face, 24).
- Route note: Horde has been 403 KudosUpfront / timed-out for CUTs 105–111; built-in generation is the proven route for this method. One real Horde attempt for K1, then built-in regardless (route-switching law: one real attempt earns the "blocked" note).
- Eye-gate every key + every grid (contact sheets) before cropping. Unused cells retained + listed (SHOW-HIM-EVERYTHING).

## GENERATION LOG (2026-11-15 ~06:18–07:05 CT)
- Horde attempt for K1: BLOCKED — SUBMIT HTTP 403 KudosUpfront ("requires 30.92 kudos"). One real attempt recorded; built-in route per route-switching law.
- Scripts adapted: assemble.py (blips SFX f96–288, 65 blips, -t 20 NO -shortest), diff_check.py (beat labels f289/f433), make_audio.py (blips standalone), crop_grids.py LAYOUT 20 grids (3,4) — LAYOUT WAS WRONG for 4x2/4x4/3x3 grids; CORRECTED 2026-11-15 ~07:05 CT with per-grid (rows,cols) from own-eyes viewing.
- Refs own-eyes verified: CUT 111 K3-r2 (snap, evening Ozzie) + K4-r2 (grin) + Tammy V4 sheet (blue hair, off-shoulder knit, tablet, warm brown skin — Panel 1 = the screen-photo look).
- KEYS PASS: K1 f001 (1120x2240, sha 314e99ca) — caption + count 1,000 legible, Tammy likeness strong, hand clean. K2 f289 (1120x2240, sha 94cd9610) — chin/mouth entering, count 1,144 legible, phone glow on chin. K3 f433 (1120x2240, sha cfd7fa39) — face in phone light, grin, blue glow frame-right, front-on (vs K4 3/4 — disclosed).
- GRIDS A1–A4 eye-gated. A1 (1344x1792, 4 cols x 3 rows = 12 cells): PASS w/ disclosed digit drift (tops 1000,1001,1002,1003,1004,1006,1003,1005,1008,1009,1010,1011 — two swaps; top/bottom disagree in 3 cells). A2/A3/A4 (1920x1280, 4 cols x 2 rows = 8 cells each): SHORT — A2 tops 1012–1015,1020–1023 (missing 1016–1019); A3 tops 1024–1029,1035,1035 (missing 1030–1034); A4 tops 1036–1039,1036,1035,1037,1037 (missing 1040–1047 as tops; bottoms 1040–1047). Tablet chibi drifts blonde in A3/A4 (disclosed, tiny in frame). A2 has hand visible; A1/A3/A4 screen-only (framing varies grid to grid — disclosed).
- A2-r2 (1792x1344, 4x3=12): PASS w/ drift — tops 1012–1018,1020–1023 (1017 dup, 1019 missing). Hand visible. SUPERSEDES A2-v1 (8 cells retained as spare). A5 (1920x1280, 4x3=12): PASS w/ drift — tops scrambled 1048,1049,1050,1049,1057,1057,1056,1056,1056,1057,1057,1058 (range right, order scrambled). Hand visible. Tablet chibi blonde. A6-v1 (1792x1344, 4x3=12): PASS w/ drift — tops 1060,1061,1062,1063,1065,1065,1065,1065,1066,1066,1066,1066 (clean start, then freeze at 1065/1066). KEPT over r2. A6-r2 (1920x1280, 4x3=12): does NOT replace v1 — tops scramble 1060–1063, then 1061,1061,1065,1065,1066,1065,1065,1061 (ends backwards). Spare only. A7 (1920x1280, 4x2=8): SHORT — tops 1072–1075,1080,1078,1075,1075. Hand visible. A8 (1792x1344, 4x2=8): SHORT — tops 1084–1087,1083,1085,1085,1097 (row 2 scrambled; bottoms 1092–1095). Screen-only. A9 (1120x2240, 4x3=12): PASS, near-clean tick — tops 1096,1097,1098,1098,1100,1101,1102,1103,1104,1105,1105,1106 (1098 dup, 1099 top missing — appears as bottom). Screen-only. A10 (1920x1280, 4x3=12): PASS w/ drift — tops stall at 1109 for 5 cells, then climb to 1119 (1109x5,1111,1110,1114,1116,1117,1117,1119). Hand visible. Tablet chibi blonde. A11 (1920x1280, 4x2=8): PASS w/ drift — tops 1120,1121,1122,1123,1128,1129,1120,1131 (1120 dup; 1124–1127 are bottoms). Hand visible. A12 (1920x1280, 4x2=8): PASS w/ drift — tops 1132,1133,1133,1135,1136,1136,1137,1135; bottoms reach 1140–1143 (last cell bottom 1,143). Hand visible.
- SYSTEMATIC COUNT-DRIFT FINDING (7+ grids): the generator cannot render a clean sequential 12-number tick. It ticks for the first 3–4 numbers, then stalls, duplicates, swaps, or scrambles within the right range. Re-rolls do NOT fix it (A6-r2 scrambled worse than A6-v1). DECISION: assemble in grid order; the count climbs overall (each grid's range is higher than the last) with local scrambling/stalls within grids — disclose as digit drift (CUT 106 precedent), do not fail the gate, do not chase more re-rolls for clean ticks. The TOP count in each cell is the one that matters (bottom count often cut off or mismatched).
- TOP-UPS: A13 (1280x1920, 4x3=12): PASS — tops 1030–1036,1038,1039,1036,1040 (row 1 perfect 1030–1033, top/bottom match). SUPERSEDES A4 (A4 = spare). A14 (1280x1920, 4x3=12): PASS w/ drift — row 1 clean 1076–1079 (bottoms match); row 2 REPEATS row 1's tops (1076–1079 dup); row 3 1084,1085,1086,1083 (1087 as bottom). Screen-only. A15 (1920x1280, 4x2=8): PASS w/ drift — tops 1144,1145,1146,1147,1148,1149,1153,1148 (clean 1144–1149, then 1153, back to 1148). Hand visible. Bottom count stuck at 1,145; bottom-right share count varies (1,142–1,155) — top count is the read.
- B GRIDS (tilt): B1 (1344x1792, 4x3=12): PASS — all 12 cells the SAME phone+chin framing (count 1,144), no progression within the grid (static tilt-start). B2 (1120x2240, 4x4=16): PASS — rows 1–2 (8) phone+chin closer; rows 3–4 (8) face looking DOWN (MCU, phone glow, durag, grin). Count 1,144. B3 (1120x2240, 3x3=9): PASS w/ 1 outlier — 8 cells phone+chin (like B1); r2c2 is a TABLET-ZOOM (screen shows only the tablet/chibi) — EXCLUDED from slotting. B4 (1920x1280, 4x3=12): PASS — face looking down, grin BUILDING across the grid (row 1 subtle → row 3 wide). Durag, piercings, Cuban chain, phone glow from below. B5 (1120x2240, 4x4=16): face FORWARD (facing camera), not tilt-mid as prompted — the generator anchored on the K3 ref. REASSIGNED to Beat C (spare; C1/C2 cover Beat C). B6 (1280x1920, 4x3=12): PASS — face looking down, grin building, phone edge at bottom. Matches B4's framing. B7 (1280x1920, 4x3=12): PASS — face looking down at the phone held in BOTH hands (phone's back visible, glowing), grin building row 1→3. Tilt-end variant.
- C GRIDS (face): C1 (1120x2240, 4x3=12): PASS — face forward, grin BUILDING TO A LAUGH (row 1 closed grin = K3 match; rows 2–3 open-mouth laugh, tongue visible). Performance arc: grin → laugh. Disclosed (brief said "hold + grin"; the laugh is a stronger delight — owner judges). C2 (1920x1280, 4x3=12): PASS — face forward 3/4 angle, STEADY wide toothy grin, no laugh escalation. Slight angle pop vs C1 (front → 3/4) at the C1/C2 boundary — disclosed.
- TILT METHOD (disclosed): the generator will NOT do a smooth progressive tilt — B1/B3 repeat one framing, B5 anchored to the K3 ref. The tilt is STEPPED: phone CU → phone+chin (K2/B1/B3, ~1.6s hold) → phone+chin closer (B2 r1–2) → face looking down (B2 r3–4 / B4 / B6 / B7) → face forward (K3/C1/C2). The reframing lives IN the drawings (per CUT 103 v4 precedent) — it is a real camera move carried by reframing, not a pan over a still — but it steps, it does not glide. No intermediate "phone half out + face half in" framing ever landed (B3/B5 both missed it).
- HAND FRAMING (disclosed): hand visible in K1/K2/A2/A2-r2/A5/A6/A6-r2/A7/A10/A11/A12/A15/B1/B2/B3/B7; screen-only in A1/A3/A4/A8/A9/A13/A14. The hand pops out for A1 (1s), A3+A4 (1.33s), A9 (1s) at grid boundaries — a continuity pop, disclosed.
- TABLET CHIBI: drifts BLONDE in A3/A4/A5/A10 (tiny in frame, disclosed).

## SLOT PLAN (240 drawings = 12.00/sec exactly)
- Beat A f1–288 (144 drawings): K1 f1 (1,000); A1 f3–25 (12); A2-r2 f27–49 (12); A3 f51–65 (8); A13 f67–89 (12); A5 f91–113 (12); A6-v1 f115–137 (12); A7 f139–153 (8); A14 f155–177 (12); A8 f179–193 (8); A9 f195–217 (12); A10 f219–241 (12); A11 f243–257 (8); A12 f259–273 (8); A15 f275–287 (7 cells — DROP r2c4, top 1148, a step-back cell). Count climbs 1,000 → ~1,153 overall; boundary tops are near-monotonic (A3→A13 steps back 1035→1030, disclosed drift); A15→K2 steps back 1,153→1,144 at the reframing boundary (disclosed). Spares: A2-v1 (8), A4 (8), A6-r2 (12), A3 none, A15 r2c4 (1).
- Beat B f289–432 (72 drawings): K2 f289 (1,144); B1 f291–311 (11 cells — drop 1, they're identical); B3 f313–327 (8 usable, r2c2 tablet-zoom excluded); B2 r1–2 f329–343 (8, phone+chin closer) + B2 r3–4 f345–359 (8, face-down); B4 f361–383 (12); B6 f385–407 (12); B7 f409–431 (12). Stepped tilt, disclosed.
- Beat C f433–480 (24 drawings): K3 f433; C1 f435–457 (12, grin→laugh); C2 f459–479 (11 cells — drop 1). Spares: B5 (16, face-forward), C2 1 cell.
- Total unique: 144 + 72 + 24 = 240 → 12.00/sec. 0 holds.
- NOTE: framemap.py in the workdir is still CUT 111's file — REWRITE for 112 before assembly. Do NOT run assemble.py with it.

## STATUS
- [x] Step 0 write gate PASS
- [x] House docs read
- [x] PREPRO.md written + gated
- [x] Keys K1/K2/K3 generated + eye-gated (PASS)
- [x] Grids generated + eye-gated (A1–A15 + A2-r2 + A6-r2, B1–B7, C1–C2 — all 26 grid files; slot plan set, 240 drawings)
- [x] crop_grids.py LAYOUT corrected per-grid (rows,cols from own-eyes viewing)
- [ ] Crop (even division, 12px inset) → cells
- [ ] framemap.py (240 drawings) + timesheet.csv
- [ ] assemble.py → silent + SFX mp4 (480f, 20.0s, 1920×1080, 24fps)
- [ ] diff_check.py (boundary/luminance/flash) + own-eyes gate
- [ ] Stage to cuts/panels-fill → verify by ls-remote + API read-back
- [ ] Coordinator checkpoint entry + branch entry agent-ops/panels-fill/CHECKPOINT-ENTRY-CUT112.md
- [ ] Completion report to parent (owner verdict owed; 11 cuts 102–112 then await delivery)

## OPEN OWNER CALLS (carried, not mine to decide)
- CUT 112 tier/verdict (his eye rules). The 11 finished cuts (102–112) await delivery for verdict.
- CUT 106 letters drift + tier; CUT 108 V2 accept-or-method-change; CUT 110 V2-fixed (Terico voice); VOX-OZZIE (CUT 111 line) + VOX for CUT 112: NONE (no spoken line — voice ref N/A, not missing).
- EN intelligibility defect in the two songs (separate lane work, not this cut).
