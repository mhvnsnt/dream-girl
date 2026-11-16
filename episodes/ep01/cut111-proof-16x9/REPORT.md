# CUT 111 Beat A — Proof Report (full 16:9, new method)

**Cut:** CUT 111 Beat A — Ozzie walks past the poster, 4 seconds.
**Branch:** `proof/cut111-beat-a-16x9` (NO MERGE).
**Method:** anime-method study §4.2 — one locked 1920×1080 BG plate, one layout, each frame full-frame img2img/edit from the plate + Ozzie v1 sheet + previous frame. No grid, no pillarbox, no stills/pans/zooms, no interpolation. Motion by path per TIMESHEET.csv.
**Status:** COMPLETE — 48/48 drawings staged, assembled, own-eyes gated. This is a METHOD proof, not show-tier work. The owner judges.

## Deliverable

| File | Size | SHA-256 |
|---|---|---|
| `dreamgirl_ep01_cut111_beat_a_proof.mp4` | 11,228,158 B | `d24010ff38d2ef5549bed09cc356b9a0610d18dc2107973ca653ae2936893b97` |

- 1920×1080, 24 fps, 96 frames, 4.000 s (ffprobe: `r_frame_rate=24/1`, `nb_frames=96`, `duration=4.000000`).
- Assembly: `ffmpeg -framerate 12 -i frames/d%03d.png -vf fps=24 -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart` — each drawing held 2 frames (twos).

## Measured unique/sec — 12.0/sec

**48 unique drawings / 4.0 s = 12.0 unique/sec, measured from the files, not guessed.**

- The 48 source PNGs are 48 distinct files: all 48 git blob SHAs verified against the branch (0 mismatches, 48 distinct SHAs).
- The mp4 holds 96 frames at 24 fps = 4.000 s (ffprobe).
- Note on framemd5: the decoded mp4 frames hash to 96 distinct MD5s. That is lossy x264 encoder noise — the two copies of each drawing do not decode bit-identically — NOT 96 unique drawings. The drawing count (48 distinct source SHAs) is the true measure.

## Own-eyes gate — PASS (3 frames checked)

- **f001 (D01):** Ozzie at the right side of the wall by the door, mid-stride, Contact R. Anime cel style, likeness holds (durag, tee, chain, boots), BG/poster stable.
- **f048 (D24):** mid-proof, Ozzie mid-wall, Up L re-roll pose, one leg raised. Likeness holds, BG/poster stable.
- **f096 (D48):** end, Ozzie at the wall's left edge, Up L, right leg forward knee-raised, left toe push-off. BG/poster stable.
- Motion reads leftward across the wall across the three frames. No strobe visible in the checked frames.

## Drawing list (48 — all staged 1920×1080, own-eyes gated PASS)

| D | Pose (TIMESHEET.csv) | Staging commit | Size (B) | Blob SHA-12 |
|---|---|---|---|---|
| D01 | Contact R | f9b19670 | 2,912,209 | 31af7ccd2e35 |
| D02 | Inbetween C-R to D-R | 577d5f28 | 2,969,797 | 3e09337cb6fc |
| D03 | Down R | 25a8dc8a | 3,049,922 | 1c1dcd4a450f |
| D04 | Passing R | ed3298cf | 3,006,132 | 8a42393a7e9b |
| D05 | Inbetween P-R to U-R | 6795a771 | 3,029,939 | 8fe8b9cec0c5 |
| D06 | Up R | 65882088 | 3,100,199 | 1277a40109c0 |
| D07 | Contact L | 442e140f | 3,149,487 | 763bb404e56b |
| D08 | Inbetween C-L to D-L | 7a4d44c5 | 3,219,852 | 64fe713d2d62 |
| D09 | Down L | 071527b3 | 3,276,212 | 67a5ae0d084c |
| D10 | Passing L | d930853a | 3,348,182 | 50a3b0b9d5c0 |
| D11 | Inbetween P-L to U-L | 7bbeb186 | 3,386,268 | 6a3248d88704 |
| D12 | Up L | df9812e6 | 3,013,490 | 83e9ed3f779b |
| D13 | Contact R | 8566c2df | 3,093,554 | 9bbaad7ce809 |
| D14 | Inbetween C-R to D-R | 526dff08 | 3,056,872 | 72489c40c908 |
| D15 | Down R | 34c65d11 | 3,040,048 | a04cf9db4982 |
| D16 | Passing R | c5d308bc | 3,080,961 | 119a6d55b4f2 |
| D17 | Inbetween P-R to U-R | af8410d8 | 3,141,836 | 0ba0818befed |
| D18 | Up R | 113a2558 | 2,936,533 | f89ae346187f |
| D19 | Contact L | abc2765e | 2,975,476 | 797816611ca4 |
| D20 | Inbetween C-L to D-L | 993f17f1 | 3,019,228 | 0c16bdc39132 |
| D21 | Down L | 8b98824e | 3,042,853 | f908c9349110 |
| D22 | Passing L | 1ec0fba9 | 3,021,108 | 5997b0d3628b |
| D23 | Inbetween P-L to U-L | 5724394d | 3,021,653 | d11c25a9fe85 |
| D24 | Up L | 37a51e38 | 3,039,292 | 1f314e72f666 |
| D25 | Contact R | 8f02c664 | 2,971,105 | f468b072e8ea |
| D26 | Inbetween C-R to D-R | f3b962c3 | 3,005,434 | 9795206edc7f |
| D27 | Down R | f5875292 | 2,906,203 | 20c3c1deab26 |
| D28 | Passing R | 8d6b1230 | 2,926,107 | 51851493d572 |
| D29 | Inbetween P-R to U-R | 153e8fd5 | 2,949,436 | c64bcde41e8e |
| D30 | Up R | 11e45189 | 2,959,333 | 3129b6433ad3 |
| D31 | Contact L | bc633559 | 2,943,694 | 01ae9d88aa4e |
| D32 | Inbetween C-L to D-L | 57fe5c3f | 3,008,062 | 2819c50f74ac |
| D33 | Down L | 11759b45 | 3,016,356 | 90373c97b023 |
| D34 | Passing L | f12f096f | 2,923,463 | ffc931df36c7 |
| D35 | Inbetween P-L to U-L | 079dd3ee | 2,989,648 | f0e63598a31e |
| D36 | Up L | 09b80e3d | 3,040,571 | ba0cd55cc8b9 |
| D37 | Contact R | a22e930d | 3,106,193 | 7ee75d466ac8 |
| D38 | Inbetween C-R to D-R | 26ac8594 | 2,963,038 | 91c8c3e2ae19 |
| D39 | Down R | 0028d9e1 | 2,997,348 | b8bd6dea08be |
| D40 | Passing R | 102c15a7 | 2,970,211 | 7887095b03fe |
| D41 | Inbetween P-R to U-R | 2f608837 | 2,955,600 | 7dc2fcb449f6 |
| D42 | Up R | 8944ed26 | 2,964,261 | fa9b9c54c154 |
| D43 | Contact L | 72999163 | 3,001,980 | a1c118e3ec79 |
| D44 | Inbetween C-L to D-L | 8f8d5b95 | 2,979,490 | d286619e116d |
| D45 | Down L | 8021728e | 2,997,844 | 568457428175 |
| D46 | Passing L | ef098fe8 | 2,936,049 | a16ada43b2fc |
| D47 | Inbetween P-L to U-L | 416de92e | 2,867,911 | 947b3b9f8441 |
| D48 | Up L | 336eb576 | 2,866,671 | c0e34eb01e34 |

Notes: D04 was first staged at 2096×1184 and re-staged at 1920×1080 (commit ed3298cf is the corrected one). D24 is the re-roll (the first D24 teleported into the street and was never staged). D36/D37 were first staged at the branch top level by mistake and re-staged into `frames/` (commits above are the `frames/` ones). D01–D03 staging commits were recovered from the branch history (they were never recorded per-drawing in the checkpoint).

## Travel-rate summary

- **Method settled (Quality Loop Run 140): the HEAD-BAND is the authority.** The dark-pixel centroid and feet measures are contaminated once the figure passes the left of the x 300–1700 band (the remaining poster/door/street dark mass pulls the numbers right). Do not quote centroid/feet steps as travel for the late drawings.
- **Projected end position ≈ x380 vs planned 453** — roughly at the planned zone. This supersedes the run-139 contaminated projections (which ranged ~207–723).
- **D43's step burst (−97px vs plan −22) recovered most of the deficit** — the walk was running slow through the middle turns and caught up in bursts.
- Overall shape, per turn: erratic by turn — the figure holds position across gaps, travel comes in bursts (D36→D37 −27.0, D43 big step −43.9, D24 big step −47.2). No finished drawings were re-rolled to chase the rate.
- **End position: the wall's left edge** (D48 visual). Where he ends relative to frame-center is judged when the owner sees the assembled proof.

## Disclosed assembly-gate flags (all no-re-roll — the owner judges the assembled proof)

- **D07:** drawn Down vs timesheet Contact L. Stands as recorded.
- **D10:** right swing leg reads a beat late (resolves in D11; D16 is the best pass read).
- **D12 / D17 / D18 / D30 / D42:** support foot reads flat rather than toe-only.
- **D19:** front-foot flat plant.
- **D23:** left heel reads planted rather than lifting.
- **D24:** big step −47.2px (≈2× plan). Pose continuity holds.
- **D29:** left foot reads planted/landed rather than knee-raised.
- **D33:** forward torso lean (head thrust ahead of hips — corrected at D36; frames upright from D36 on).
- **D36:** support foot flat + swing leg trails behind instead of forward knee-raised (only a D36 re-roll would fix the swing-through — assembly-gate flag, NOT a re-roll order).
- **D37:** front foot flat, not a heel strike. Feet transcription corrected 690.5 → 667.8 (canonical re-measure).
- **D38:** one-frame ~+130px RIGHTWARD pop — the whole figure shifts right for one frame and snaps back at D39 (turn-16 correction of the checkpoint's wrong "no jump" entry).
- **D41:** front foot planted (same class as D23/D29). **AND one-frame ~+125–141px RIGHTWARD POP, front foot airborne, larger on the head than D38** — Quality Loop Run 140 correction (three independent evaluators; the checkpoint had mis-disclosed it as contamination). Same class as D38. D41 stays staged, no re-roll.
- **D42:** swing (left) leg trails behind rather than forward knee-raised (same class as D36).
- **D43:** big step −43.9px (≈2× plan).
- **D47 (regen):** long forward stride — feet ~390px apart mid-swing, reads brisk (same class as D21's disclosed lean/brisk note); moderate forward lean; the swing foot passes the pillar in the air mid-stride, weight stays at the wall base (not planted in the street). Not a planted split.
- **D48:** left (push-off) foot reads FLAT rather than toe-only.

## D47 fill — how it landed

- Attempt 1: resume from `db2dfa8b:qjx335` (D48) returned `invalid_resume_id` — the db2dfa8b chain is DEAD, the EIGHTH dead snapshot chain.
- Attempt 2: no-snapshot construction (plate + D46 frame, full anti-photorealism + scale-lock + small-step + pillar language) — gen PASSED the own-eyes gate (anime cel style, ~730px scale, wall's left edge, no wide split, left leg driving) — **then a VM/runtime restart wiped /tmp before it was staged.** The PASS-gated gen was lost with the workdir. Lesson, same as tonight's 96-frame loss: stage the moment a frame passes its gate, before any measurement or neighbor check.
- Regen: the same no-snapshot construction run once more — gen PASSED the gate on the same reads and was **staged IMMEDIATELY** (commit 416de92e, 2,867,911 B, sha256 `fd31e07901b23c8e3c4830509c6f3f762b2c1edbcd1e8b86c6cfa79856ed95b0`, blob SHA verified on read-back). No D47 hold was needed — 48/48 complete.
- Regen measurement (after staging): centroid 694.6, feet 695.6, wall MAD 13.0, poster MAD 36.6 — centroid/feet steps vs D46 are band-exit/pose contamination; the visual is the authority.

## Snapshot-chain record

- **EIGHT dead chains:** sawrjf, j16zcd, drmepm, 6jy2rq, 8se5qu, lq6m8s, gqngro, db2dfa8b (died at the turn-17 D47 resume attempt, `invalid_resume_id`).
- **Live (untested since their turns):** `d18a6aff:zd9n9w` (D47 regen), `e317e88e:fuuo0y` (D45), `9681ce37:o4u2pc` (D34), `cf968e7f:fd9rbf` (D38), `1b566df7:r6cer1` (D35), `a142a9f2:qyfci7` (D41).
- **Do NOT resume from:** any dead chain above, or from failed-frame snapshots l0c32s (D24), h2rj7t (D35), bcttfy (D34), sz611d (D46-t15), mxgmm4 (D47-t15), g8d3pv (D47-t16).
- The no-snapshot construction (plate + previous staged frame) is the workhorse — it built D34, D35, D36, D38, D39, D40, D41, D42, D45, D46, D47 cleanly. Snapshots are unreliable.

## BG drift — STABLE

Poster MAD ~36–45 and wall MAD ~10–13 across the late turns. The plain-wall MAD falling to ~10–13 is the figure having moved left out of the wall region (clean plate there), not a drift. Poster hat below the face is the locked design (Quality Loop Run 134 misread it; resolved).

## Honest tier — V2 proof tier, weakest phase POST-PRODUCTION

The proof is a METHOD proof: it proves the full-16:9, one-layout, motion-by-path method produces a continuous 4-second walk with a stable BG and a held likeness at 12.0 unique/sec. It is not show-tier work — the disclosed flags above (flat feet, two one-frame rightward pops, brisk/long strides, forward lean on D33/D47) are the owner’s call at assembly. No finished drawing was re-rolled to chase the rate.
