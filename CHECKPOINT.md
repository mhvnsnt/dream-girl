# CHECKPOINT — CUT 101 v4 (owner-ordered lane, 2026-11-13 ~20:55 CT)
Workdir (branch worktree): ~/workspace/_cut101-v4-20261113/ (branch cuts/cut101-v4, HEAD f38957e4)
Lane workdir: same worktree. Branch: cuts/cut101-v4. NO MERGE.

## OWNER DIRECTION (2026-11-13 ~20:54 CT — the law for this build)
- He likes CUT101 V2 better than V3. V2 is the base.
- Use his NEW 2D pieces — especially ones that DON'T have him standing in that pose. Standing/T-pose pieces are OUT.
- NO ugly rig. The Blender puppet/rig version flattens him into little procedural 3D pieces and takes away his features — that approach is DEAD for this cut. If a rig gets built, it is built OUT OF THE 2D RIG PIECES FIRST. 3D rig comes LATER, separately. NEVER use the rejected s09 rig or any Blender puppet body in V4.
- STUDY the two smoothest moments and build V4 to that level and beyond:
  (1) Quezada in the intro doing the head tilt and point — real smooth like a real anime.
  (2) Ozzie opening his mouth with the black ooze coming out, then closing his mouth — plays like a real anime.
- Method is the intro method — the douga way V4/almost-V5 levels were reached — NOT the Blender puppet way.

## RESUMED STATE (never restarted)
- V4 genga keys DONE on branch: 8 keys K1 f001 → K8 f480, all eye-gated PASS (K4, K7 PASS-WITH-NOTE, disclosed in NOTES.md). Location: episodes/ep01/cut101-quezada-morning/cut101-v4/drawings/K1..K8.
- Owed per README/NOTES: douga set (~156 unique drawings total for 20s; 8 keys exist → ~148 douga), then mp4 assembly at 24fps on the timesheet. VOX-QUEZADA still MISSING_CLIP.
- V2 base: episodes/ep01/cut101-quezada-morning/cut101-v2/dreamgirl_ep01_cut101_v2.mp4 (20.0s, 1920x1080). V3 same folder.
- Keys were made one drawing at a time via built-in generation, official sheet as likeness-only ref, eye-gated at zoom. NO rig pieces used. work/char lookdev NOT used (fails its own gate).
- Good-eyes reference (owner-approved 2026-11-13 ~20:36 CT): Eye zoom, Head front, Head 3/4 from CUT101 v3 frames — re-extract from cut101-v3 (the /tmp/qcheck grabs are ephemeral).

## PLAN
1. Read timesheet (exact drawing count + frame map) + DIFF-REPORT + look at the 8 keys own-eyes.
2. STUDY (frame by frame, findings written to STUDY.md): (1) Quezada head-tilt-and-point — candidates 000B point beat (intro), video-ramp v1, point-variation-1 — identify the exact moment + timing/easing that makes it smooth. (2) Ozzie ooze-mouth — Ozzie v3 transformation, mouth opens → black ooze out → mouth closes — timing frame by frame.
3. Extract good-eyes head refs from cut101-v3 (Eye zoom / Head front / Head 3/4).
4. DOUGA: generate the ~148 in-betweens the intro douga way (grids of 12, conditioned on neighbouring keys + official sheet), eye-gate every drawing, never interpolate, never slide. Beats: A f001–f144 point-extend, B f144–f336 hold/breath, C f336–f456 Stand-forming (on threes), D f456–f480 notice CU.
5. ASSEMBLE 480f/20.0s/24fps mp4 on the timesheet, 1920x1080. Safety check FIRST via check_flash.py (WCAG + Japan). Own-eyes gate every beat. DPS measured from files.
6. STAGE to branch cuts/cut101-v4 incrementally (WIP commits are the save system). Verify by full-tree check + API read-back. NO MERGE.

## LIKENESS LOCK (every drawing)
Septum ring always; thin black branch/twig mark under one eye; full dark neck tattoo wrapping whole neck with eye-like symbol at throat (never bare neck); thick shoulder-length dreads hanging in front of face over eyes; beaded bracelet locked; eye-graphic tee; strapped pants; lettered pointing hand; reflection X-flipped and in sync in every MS key.

## LOG
- 2026-11-13 ~20:55 CT: lane spawned. Worktree checked out at f38957e4. CHECKPOINT.md created. Reading timesheet + keys next.
- 2026-11-13 ~21:00 CT: STUDY DONE (STUDY.md). Moment 1 = video-ramp v1 Act 1 (slow head tilt + eyes opening in stages ~2.7s, white-dip transition, point holds while wisps/flames move) — NOT in the S1 intro itself (000B is the cast cut; Quezada only tiny in poster finale). Moment 2 = Ozzie v3 f204 (mouth open, black ooze pouring, verified full-size). Grammars recorded + applied to beats A–D. V3 puppet frames confirm owner's complaint own-eyes (grey mannequin + white sausage limbs + pasted face card). Generation route: grids of 12 (3x4), conditioned on keys + sheet, 4 calls max per turn, gate cells at FULL SIZE, 2 rounds max per grid.
- 2026-11-13 ~21:05 CT: DOUGA BEAT A started — grids A1–A4 generating (f003–f094, wake → mid-arc).
- 2026-11-13 ~21:06 CT: SERVICE RESTART killed all 4 grid calls mid-flight — douga dir verified EMPTY, nothing landed. The error message sanctions a retry after checking disk. Retried A1 alone first to test the service, then the rest.
- 2026-11-13 ~21:08 CT: A1 LANDED on retry (3.5 MB). Gate: A1 v1 PARTIAL (waist-up busts — the Ozzie failure mode; turn done by c04). A1-r2 generated.
- 2026-11-13 ~21:10 CT: A1-r2 PASS-WITH-NOTE (12/12, full body, turn fast by c04 — disclosed), A2 PASS-WITH-NOTE (9/12 usable; c10–c12 mirror-touch UNUSED — not on board), A3 v1 FAIL as sequence (arm flickers up/down; 8 spares, c03–c05 assigned f069–f073). GATE-REPORT-DOUGA-A.md written. Beat A map revised: 24/72 drawings landed. OWED next: A3-r2 + A4 (2 calls), then A5, A6, then Beats B/C/D.
- 2026-11-13 ~21:20 CT: A3-r2 FAIL as sequence (arm flicker persists despite explicit panel staging; 0/12 in map, kept as alternates). A4 PASS 12/12 (diagonal → vertical + finger extends). A3 restructured into A3a (lower region) + A3b (upper region) — generator holds motion WITHIN a region, flickers across the side→up boundary. WIP commit 1f3aaff pushed to cuts/cut101-v4.
- 2026-11-13 ~21:25 CT: A3a PARTIAL (2/12 — c01→f045, c02→f047 bridge into K2), A3b PASS-WITH-NOTE (9/12, c04–c12; c01–c03 left-hand-up UNUSED), A5 PASS-WITH-NOTE (12/12). Beat A complete on paper (~70 drawings). Crop proof: 1344×1792 grids → 448×448 cells → 432×432 (8px gutter trim).
- 2026-11-13 ~21:30 CT: B1 FAIL (3/4-front + smoke vapor), C1 PASS-WITH-NOTE (10/12; c11–c12 possession-overlay UNUSED), C2 FAIL (3/12 usable), C3 FAIL 0/12 (ink style + wrong room + Stand steps out + blue eyes). Generator failure mode named: it merges the Stand into Quezada after ~8–10 panels. C2-r2/C3-r2 prompts rewritten with explicit separation language + C1 as style anchor.
- 2026-11-13 ~21:40 CT: B1-r2 PASS-WITH-NOTE (12/12, faint wisp remains — disclosed), C2-r2 PARTIAL (8/12), C3-r2 PASS-WITH-NOTE (10/12). Beat B/C/D maps v2 tiled to exactly 480 frames. NO generation owed after C4/D1-r2/D2.
- 2026-11-13 ~21:45 CT: C4 PASS 12/12, D1-r2 PASS 12/12 (painted style held via A5 anchor), D2 PASS 12/12. ALL GRIDS GATED — generation DONE (20 grids). Crop of all grids running; then final frame map → assemble 480f/20.0s/24fps 1920×1080 (cells 1080×1080 centered over blurred-cell pillarbox; keys full-bleed) → safety check → own-eyes gate → stage to cuts/cut101-v4.
- 2026-11-14 ~03:30 CT: Crop DONE (20 grids → 240 cells, 432×432). Beat A spares ordered by arm height from spare-sheet.png (12 used; a3-c10 dropped — vertical overshoots K3's mid-arc). Frame map v4 tiled to exactly 480f (assemble.py + FRAME-MAP-v4.md). WIP commit 3e03db1 pushed to origin/cuts/cut101-v4 (grids + 240 cells + map + script).
- 2026-11-14 ~03:40 CT: Assembly route switch — PIL per-frame render was 3.6s/frame (29 min, restart risk); killed it at 81/480, switched to unique-still + ffmpeg concat route. Disk quota wall (Errno 122) killed the still render at s103; disk dropped 121G → 119G as the staging lane freed space, render resumed (resume-safe: existing stills skipped) → 153 stills done.
- 2026-11-14 ~03:55 CT: First encode with `-vsync vfr` was WRONG (168 frames @25fps — one per drawing). Re-encoded `-vsync cfr -r 24` → 481f; trimmed the 1 extra frame (concat final-repeat duplicate of K8) → EXACT 480f/20.0s. ffprobe: 1920×1080, 24fps, 480f, 20.000000s, 17,823,773 B, sha256 62e1cfdf….
- 2026-11-14 ~04:05 CT: SAFETY PASS (check_flash.py: 0 flashes, WCAG + Japan PASS). OWN-EYES GATE PASS (12 frames read; GATE-REPORT-ASSEMBLY.md). Disclosed: 1-frame C→D boundary drift (f432 shows D1-r2 c01, 1 frame early — invisible in playback, NOT rebuilt), pillarbox reframing, DPS 7.65 (below 12 floor — B hold + C threes are boarded), B1 faint wisp, A1 fast turn, A5 hand wobble, C holds. Tier V2. CLIP DONE. NO MERGE (owner's call). Still owed: VOX-QUEZADA (no audio), owner verdict on the clip.
