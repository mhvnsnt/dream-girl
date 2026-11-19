# CHECKPOINT — Episode Animation Study (2026-11-15)

Task: STUDY ONLY (no building, no merge). Owner verdict on CUTs 102–112: work as storyboards, NOT finished animation. Three defects: (1) aspect ratio / pillarboxed cells in 1920x1080, (2) AI-slop anatomy inconsistencies, (3) flipbook not animation.

Workdir: `~/workspace/_episode-animation-study-20261115/`
Branch (to create, NO MERGE): `study/episode-animation-20261115`
Deliverable: `STUDY-FULLFRAME-ANIMATION.md` + short report back to parent.

## Steps
- [x] Workdir created (2026-11-15 ~10:00 EST). Disk: 28G avail, quota wall currently open — mkdir/write worked.
- [ ] Read required docs FIRST: skills/dream-girl-scene-builder/SKILL.md, docs/BIBLE.md, docs/CAST.md (dream-girl repo).
- [x] A. Own-eyes defect catalog: all 11 cuts watched (1fps contact sheets, 226 frames) + 9 full-res frames. Pillarboxing confirmed in EVERY cut (code + frames); anatomy breaks documented with frame numbers (see study doc §1). Key corrections made during viewing: c104 skin does NOT go white — it pops warm-tan (f504) → pale grey wash (f526) with hair volume doubling in ~1s.
- [ ] A-remaining: measured dps table — measure.py running but CPU-starved by other lanes' ffmpeg jobs (cut111-r1 render + song lane); poll before writing §1 numbers. Lane-claimed counts already collected (102: 264; 103 v4: 211 unique/11.7/s; 105: 271/12.32; 106: 238/11.9; 107: 216/12.0; 108: 240/12.0; 111: boundary-mean 8.38%).
- [x] B. Real-anime findings: BIBLE + SKILL + ANIME-FPS-AND-CONSISTENCY.md + STUDY-NOTES.md (reference branch) + shorts STUDY.md + STUDIO-DEEP-DIVE satsuei gaps read. Real satsuei station exists only as script/proof — cuts 102–112 bypassed it with PIL fit-in-1080 scripts.
- [ ] C. Method evaluation: (a) grid method — mechanism fully mapped from assemble*.py; (b) Method 3 — AMV v4.1 gate reports read (960x960 square clips, MAD 31–54, likeness held with disclosed defects); (c) img2img/pose — BIBLE likeness method read, LoRA status TBD; (d) 2D rig — puppet docs TBD.
- [ ] D. Concrete plan + ONE first-proof recommendation (do NOT build proof).
- [ ] Write STUDY-FULLFRAME-ANIMATION.md; stage to branch (no merge); report back.

## Sources (paths verified)
- Cuts: `~/workspace/_panels-fill-20261114/repo/episodes/ep01/cut{102..112}-*/` — SFX mp4s present for 107, 109, 110; v1 mp4s for all; 103 is v4, 108 has ab_v1 + v1.
- Dream-girl repo: `~/workspace/dream-girl/` (exists).
- Do NOT touch theme song / song redo lanes. Do NOT build/redo any cut. Do NOT merge.

## Status 2026-11-15 ~15:30 EST — STUDY COMPLETE, staging BLOCKED by quota wall
- [x] A. Own-eyes defect catalog — DONE (all 11 cuts, contact sheets + 9 full-res frames).
- [x] B. Real-anime findings — DONE (BIBLE/SKILL/FPS doc/STUDY-NOTES/shorts STUDY/satsuei gaps).
- [x] C. Method evaluation — DONE ((a) grid RETIRE, (b) Method 3 needs 16:9 test, (c) img2img/LoRA STAGED-not-trained + faces banned, (d) puppet owner-ruled packaging-only + 3D-pause question open, (e) V2 drawn blocked by 3D pause).
- [x] D. Concrete plan + first proof — DONE (STOP/START §4; proof = CUT 111 walk 4s, NOT built).
- [x] STUDY-FULLFRAME-ANIMATION.md written — /tmp/study-doc/STUDY-FULLFRAME-ANIMATION.md (53,7xx bytes).
- [ ] STAGING BLOCKED: cp to workdir fails Errno 122; git hash-object -w fails Errno 122 (both ~15:20–15:30 EST). Branch study/episode-animation-20261115 NOT created yet; NO merge (as ordered).
- TO STAGE WHEN WALL OPENS:
  cp /tmp/study-doc/STUDY-FULLFRAME-ANIMATION.md ~/workspace/_episode-animation-study-20261115/
  cp /tmp/study-doc/CHECKPOINT.md ~/workspace/_episode-animation-study-20261115/CHECKPOINT.md
  cd ~/workspace/dream-girl && git checkout -b study/episode-animation-20261115
  mkdir -p docs/study && cp /tmp/study-doc/STUDY-FULLFRAME-ANIMATION.md docs/study/STUDY-FULLFRAME-ANIMATION.md
  git add docs/study/STUDY-FULLFRAME-ANIMATION.md && git commit -m "Study: full-frame 16:9 animation plan for EP01 cuts 102-112 (no build, no merge)"
  git push -u origin study/episode-animation-20261115   # only if parent approves push
- Contact sheets + full-res frames: /tmp/study-frames/ (ephemeral; re-extractable from delivered mp4s).
- Note: another lane is re-rendering cut111-r1 right now (/var/tmp/cut111-r1/frames/) — seen in ps 15:14 EST. This study did not touch it.

## cut104_07.jpg — DROPPED, CORRUPT, NEVER STAGED (recorded 2026-11-19, stage-everything DG lane)
- Local source: ~/workspace/_anime-method-study-20261115/study-frames/cut104_07.jpg (8,192 B, 480x270).
- Verified corrupt 2026-11-19: PIL open/load fails — "image file is truncated (89 bytes not processed)".
- NOT on branch study/anime-method-20261115 (frames run cut102_01..cut104_06; cut104_07 absent by design after this record).
- Referenced nowhere in STUDY.md or CHECKPOINT.md. Frames are re-extractable from the delivered CUT 104 mp4, so nothing is lost.
- Intentional drop, not a staging gap. Do NOT re-stage the corrupt file; re-extract a clean frame only if a future lane needs cut104_07.
- (Quality-loop run 134 / RUN-20261115-2052.md flagged this as owed; closed by this record.)