# AMV v4.1 — EDIT MAP (Quezada "ROCKSTARSH!T", true-motion round-2 clips)

Source: AMV v4 deliverable (assembly/quezada-amv-v4.mp4, 3600f / 150.000s @24fps,
1280x1280). v1/v2/v3/v4 stay EXACTLY as-is, untouched. v4.1 is a NEW file:
assembly/quezada-amv-v4.1.mp4, same 3600f / 150.000s, same audio (v1's, MD5
fa41d23d...).

## Why v4.1 exists
Owner verdict on v4 (2026-11-14 ~16:38 CT): v4's new footage (1441f = 60.04s =
40.03% of runtime) was generated stills animated with zoompan. He asked for
real animations/movements that look like a music video. Stills with pans/zooms
are V1 language — now standing law NO-STILLS-WITH-PANS-AND-ZOOMS, never used
unless he explicitly asks for V1. Order: replace the zoompan stills with
TRUE-MOTION clips, edited with REAL music-video editing (cuts, transitions,
EFFECTS, different screen effects, visual overlays — from the Shorts study).
Round-1 clips (6, photorealistic) were marked UNUSED by the owner ~17:16 CT
and are never used in any AMV build. Round-2 clips (6, 2D anime) were approved
~17:56 CT ("Yeah those are the ones") with the binding trims below.

## New footage (1395f true-motion / 58.12s / 38.75% + 48f held still)
- 6 round-2 true-motion clips (media.generate_video, identity-anchored on the
  approved cutout + real Quezada photo + gated v4 PERF stills, own-eyes gated
  on 18 frames + motion metrics, PASS all 6 — see GATE-REPORT-AMV-V4.1-CLIPS.md
  round-2 section + GATE-REPORT-AMV-V4.1.md concurrence):
  A jump in the mirror room (arms spread, dreads flying, wisps),
  B finger-gun gestures at the camera (mirror room, both hands in frame),
  C flat red wall (WORLD 6, point + finger-gun, direct to camera),
  D low crouch point-up (mirror room, low angle),
  E mirror dance (mirror room),
  F flat red wall 2 (WORLD 6, direct to camera).
- 6 Murakami-esque sprite characters (v4's, original Superflat language —
  NOT the flower): blue 3-eyed blob, pink bear-eared third-eye monster, green
  rabbit-eared one-eye monster, purple many-eyed jellyfish, orange toothy
  mushroom, white big-eyed skull. Floating with bob + slow drift.
- Animation method: TRUE-MOTION video clips, NO zoompan, NO crops — full
  960x960 frame scaled to 1280x1280. Hard cuts on the onset grid.
- WORLD 6 (v4's): flat red wall, grade eq sat 1.00 con 1.02 + noise 7,
  NO colorbalance.
- HELD STILLS (owner-directed ~17:59 CT): 12f HELD PERF-C still at the head of
  each of the 4 red-wall beats — some v4 red-background still stays in place
  AND the video runs too, mixed inside the existing span, section NOT extended.
  Held = no pan/zoom.

## Owner trims (binding, 2026-11-14 ~17:56-17:57 CT)
- A JUMP: use 0:00-0:08 only, cut last 2s (dance at end gets whack) — 192f.
- B FINGER-GUNS: full 10s — 240f.
- C RED WALL: full 10s — 240f.
- D CROUCH: use 0:01-0:10 only, cut first 1s (likeness changes from first
  frame) — 216f.
- E MIRROR DANCE: full 10s — 240f.
- F RED WALL 2: use 0:02-0:10 only, cut first 2s (likeness changes from first
  frame) — 192f.
- Total usable 1320f of 1440f. Per-clip unions in the build exactly fill the
  trims (verified by script check before the build: OUT-OF-TRIM: none).
- D needs 245f fresh from a 216f trim, so one 24f take-return overlap (pD2
  d48-95 reuses pD1's d48-71 range) is unavoidable; separated in AMV time by
  pB2+pB3, same class as pD6/pD7/pD8.

## Coverage map (new true-motion replaces v4 ranges; everything else is v4/v3 reused)
- A f192-287: a3 -> clip A jump 48 + 48 (FIXES a3's top black strip, as v4).
  f425-479: a5b -> clip B close 55.
- B f818-879: d2 -> clip A med 62 (+blob+bear sprites).
- C f1265-1336: m1b+m1c -> clip D wide 48 + clip B close 24.
  f1337-1456: m2a/b/c -> clip B wide 48 (+jelly+skull) + clip D med 48
  (+bunny) + clip B 2-way mirror 24 (FIXES m2c's seam-through-head: mirror of
  a centered clip frame is symmetric, no head cut).
  f1505-1543: m3b1 -> clip A med 39 (+blob). f1545-1576: m3b2+m3c -> clip D
  close 32. f1577-1615: c1a -> clip A med 39 (+bear+shroom).
- D f1769-1864: cv2a -> clip D wide 48 (+skull) + clip B med 48 (+jelly).
  f1972-2040: s1b -> clip D wide 69 (+blob+bunny; C1 caption draws over it).
  f2041-2120: s1c -> clip B med 80 (C2/C3 captions). f2121-2179: s1d1 ->
  clip D close 59 (C4 starts f2143). f2201-2277: b2a -> clip B close 48 +
  clip D med 29 (C5/C6 captions). Freeze f2278-2279 DROPPED in v4.1 (clip runs
  through; pD7 31f absorbs it). f2328-2440: b2b+b2c -> HELD perf-c 12 +
  clip C med 44 + close 57 (WORLD 6, C7pt2/C8/C9 captions).
- E f2441-2536: f1a+f1b -> clip E wide 48 (+bear+blob) + clip D med 48
  (+bunny+jelly). f2633-2680: f1e -> clip E med 48 (+skull+shroom).
  f2681-2728: f1f -> HELD perf-c 12 + clip C close 36 (WORLD 6 enters the
  fill tail). f2760-3016: splE1 REBUILT (fixed close crop, as v4).
  f3017-3120: splE2 -> HELD perf-c 12 + clip C wide 40 (WORLD 6).
  f3169-3216: bb3 -> HELD perf-c 12 + clip F med 36. f3217-3264: bb4 ->
  clip F close 48. f3265-3304: bb5 -> clip F close 40.
- F f3305-3575: splF REBUILT as splitF + 3 sprites bobbing over the panels.
- Kept from v4/v3 untouched: poster, both cards, all 6 flashes, all 6
  glitches, zoom, turnaround, M1 entrance (m1a), M3 entrance (m3a), Cvar1
  tail, Cvar2 tail, shot1 head/tail, fill middle, beat2 head, beat3
  bb1/dip/bb2/bb5, end card. Captions C1-C10 unchanged (same frames, same
  text, same source).

## Piece table (PLAN ranges; measured held-still boundaries noted below)
86 pieces, 3600f. `perf` = round-2 clip segment (clip letter + clip frame
range). `perfm` = mirror of a perf segment. `held` = PERF-C still, 12f, no
motion. `reuse` = v3 piece referenced directly from assembly/v3-pieces (no
copy). `splitE2`/`splitF2` = rebuilt splits (v3 footage + overlays).
Grades: W1 dark mirror room, STD, AMBER, W6 flat red wall. Sprites: blob,
bear, bunny, jelly, shroom, skull.

| Global frames | Piece | Kind | Len | Grade | Sprites | Source |
|---|---|---|---|---|---|---|
| 0-95 | a1 | reuse | 96 | - | - | v3 reuse |
| 96-191 | a2 | reuse | 96 | - | - | v3 reuse |
| 192-239 | pA1 | perf | 48 | W1 | - | clip A f0-47 |
| 240-287 | pA2 | perf | 48 | W1 | - | clip A f48-95 |
| 288-383 | a4 | reuse | 96 | - | - | v3 reuse |
| 384-423 | a5a | reuse | 40 | - | - | v3 reuse |
| 424-424 | fl1 | reuse | 1 | - | - | v3 reuse |
| 425-479 | pB1 | perf | 55 | W1 | - | clip B f0-54 |
| 480-539 | b1 | reuse | 60 | - | - | v3 reuse |
| 540-599 | b2 | reuse | 60 | - | - | v3 reuse |
| 600-699 | poster1 | reuse | 100 | - | - | v3 reuse |
| 700-704 | g1 | reuse | 5 | - | - | v3 reuse |
| 705-719 | poster2 | reuse | 15 | - | - | v3 reuse |
| 720-755 | card1 | reuse | 36 | - | - | v3 reuse |
| 756-817 | d1 | reuse | 62 | - | - | v3 reuse |
| 818-879 | pA3 | perf | 62 | STD | blob,bear | clip A f96-157 |
| 880-929 | sai | reuse | 50 | - | - | v3 reuse |
| 930-977 | sbl | reuse | 48 | - | - | v3 reuse |
| 978-1024 | p000b | reuse | 47 | - | - | v3 reuse |
| 1025-1025 | fl2 | reuse | 1 | - | - | v3 reuse |
| 1026-1088 | t1 | reuse | 63 | - | - | v3 reuse |
| 1089-1099 | t2a | reuse | 11 | - | - | v3 reuse |
| 1100-1104 | g6 | reuse | 5 | - | - | v3 reuse |
| 1105-1152 | t2b | reuse | 48 | - | - | v3 reuse |
| 1153-1216 | t3 | reuse | 64 | - | - | v3 reuse |
| 1217-1264 | m1a | reuse | 48 | - | - | v3 reuse |
| 1265-1312 | pD1 | perf | 48 | STD | - | clip D f24-71 |
| 1313-1336 | pB2 | perf | 24 | STD | - | clip B f55-78 |
| 1337-1384 | pB3 | perf | 48 | STD | jelly,skull | clip B f79-126 |
| 1385-1432 | pD2 | perf | 48 | STD | bunny | clip D f48-95 |
| 1433-1456 | pB4 | perfm | 24 | STD | - | clip B f55-78 MIRROR |
| 1457-1504 | m3a | reuse | 48 | - | - | v3 reuse |
| 1505-1543 | pA4 | perf | 39 | STD | blob | clip A f153-191 |
| 1544-1544 | fl3 | reuse | 1 | - | - | v3 reuse |
| 1545-1576 | pD3 | perf | 32 | STD | - | clip D f96-127 |
| 1577-1615 | pA5 | perf | 39 | STD | bear,shroom | clip A f48-86 |
| 1616-1620 | g2 | reuse | 5 | - | - | v3 reuse |
| 1621-1624 | c1b | reuse | 4 | - | - | v3 reuse |
| 1625-1672 | c1c | reuse | 48 | - | - | v3 reuse |
| 1673-1720 | c1d | reuse | 48 | - | - | v3 reuse |
| 1721-1768 | c1e | reuse | 48 | - | - | v3 reuse |
| 1769-1816 | pD4 | perf | 48 | AMBER | skull | clip D f128-175 |
| 1817-1864 | pB5 | perf | 48 | AMBER | jelly | clip B f127-174 |
| 1865-1960 | cv2b | reuse | 96 | - | - | v3 reuse |
| 1961-1970 | s1a | reuse | 10 | - | - | v3 reuse |
| 1971-1971 | fl4 | reuse | 1 | - | - | v3 reuse |
| 1972-2040 | pD5 | perf | 69 | AMBER | blob,bunny | clip D f171-239 |
| 2041-2120 | pB6 | perf | 80 | AMBER | - | clip B f160-239 |
| 2121-2179 | pD6 | perf | 59 | AMBER | - | clip D f96-154 |
| 2180-2184 | g3 | reuse | 5 | - | - | v3 reuse |
| 2185-2200 | s1d2 | reuse | 16 | - | - | v3 reuse |
| 2201-2248 | pB7 | perf | 48 | AMBER | - | clip B f0-47 |
| 2249-2279 | pD7 | perf | 31 | AMBER | - | clip D f176-206 |
| 2280-2315 | card2 | reuse | 36 | - | - | v3 reuse |
| 2316-2327 | zoom | reuse | 12 | - | - | v3 reuse |
| 2328-2339 | hC1 | held | 12 | W6 | - | PERF-C still HELD |
| 2340-2383 | pC1 | perf | 44 | W6 | - | clip C f0-43 |
| 2384-2440 | pC2 | perf | 57 | W6 | - | clip C f44-100 |
| 2441-2488 | pA6 | perf | 48 | STD | bear,blob | clip E f0-47 |
| 2489-2536 | pD8 | perf | 48 | STD | bunny,jelly | clip D f24-71 |
| 2537-2569 | f1c1 | reuse | 33 | - | - | v3 reuse |
| 2570-2570 | fl5 | reuse | 1 | - | - | v3 reuse |
| 2571-2584 | f1c2 | reuse | 14 | - | - | v3 reuse |
| 2585-2599 | f1d1 | reuse | 15 | - | - | v3 reuse |
| 2600-2605 | g4 | reuse | 6 | - | - | v3 reuse |
| 2606-2632 | f1d2 | reuse | 27 | - | - | v3 reuse |
| 2633-2680 | pA7 | perf | 48 | STD | skull,shroom | clip E f48-95 |
| 2681-2692 | hC3 | held | 12 | W6 | - | PERF-C still HELD |
| 2693-2728 | pC3 | perf | 36 | W6 | - | clip C f101-136 |
| 2729-2759 | b2head | reuse | 31 | - | - | v3 reuse |
| 2760-3016 | splE1x | splitE2 | 257 | - | - | split-E rebuild (v3 footage) |
| 3017-3028 | hC4 | held | 12 | W6 | - | PERF-C still HELD |
| 3029-3068 | pC4 | perf | 40 | W6 | - | clip C f137-176 |
| 3069-3120 | pC5 | perf | 52 | W6 | - | clip F f48-99 |
| 3121-3138 | bb1 | reuse | 18 | - | - | v3 reuse |
| 3139-3140 | dip | reuse | 2 | - | - | v3 reuse |
| 3141-3141 | fl6 | reuse | 1 | - | - | v3 reuse |
| 3142-3149 | bb2a | reuse | 8 | - | - | v3 reuse |
| 3150-3155 | g5 | reuse | 6 | - | - | v3 reuse |
| 3156-3168 | bb2b | reuse | 13 | - | - | v3 reuse |
| 3169-3180 | hC6 | held | 12 | W6 | - | PERF-C still HELD |
| 3181-3216 | pC6 | perf | 36 | W6 | - | clip F f100-135 |
| 3217-3264 | pC7 | perf | 48 | W6 | - | clip F f136-183 |
| 3265-3304 | pC8 | perf | 40 | W6 | - | clip F f184-223 |
| 3305-3575 | splF2 | splitF2 | 271 | - | blob,bear,bunny | split-F rebuild (v3 footage) |
| 3576-3599 | endcard | reuse | 24 | - | - | v3 reuse |

## Measured boundaries (deliverable, frame-accurate extraction)
The 4 held pieces each start 1 frame LATER than PLAN in the deliverable; the
preceding piece runs 1 frame longer. Total stays exactly 3600f; no content,
caption, span, or total is affected (42ms). Cause: concat/mux timestamp
rounding on the stream-copy concat (v3's exact pattern). The master shows the
same +1 at hC1 (master f2328 AND f2329 are both zoom content — master hC1
starts f2330); the deliverable re-encode dropped one frame vs the master
before f2329.
- hC1: PLAN f2328-2339 -> MEASURED f2329-2339 (11f still). zoom runs f2316-2328.
- hC3: PLAN f2681-2692 -> MEASURED f2682-2692 (11f still). pA7 runs f2633-2681.
- hC4: PLAN f3017-3028 -> MEASURED f3018-3028 (11f still). splE1x runs f2760-3017.
- hC6: PLAN f3169-3180 -> MEASURED f3170-3180 (11f still). bb2b runs f3156-3169.
- All other pieces: PLAN boundaries hold (verified at pA1 f192, all 44 gate
  frames, all 10 captions).

## Worlds + grades (v3's 5 + WORLD 6)
- W1 dark mirror room (cold blue-black), W2 white void, W3 poster field,
  W4 amber bridge, W5 hot red fight (unchanged from v3).
- WORLD 6 flat red wall: eq sat 1.00 con 1.02, noise alls=7, NO colorbalance.

## Effects inventory (v4.1 total)
v3's 14 types carried over + v4's 2 (performance pieces, floating sprites) +
1 new: (17) HELD still (12f PERF-C still at the head of each red-wall beat,
owner-directed). Cut count as-built: 86 pieces -> 85 cuts (v4: 83/82), inside
the 60-90 target. TRUE-MOTION clips replace v4's zoompan stills entirely —
no zoompan anywhere in v4.1 except the explicitly directed HELD stills.

## Captions (unchanged from v4 — same frames, text, method)
| # | Text | Frames |
|---|---|---|
| 1 | Need me in the mosh pit | f1961-1998 |
| 2 | Bitch, I'm broke | f2053-2082 |
| 3 | I wanna put love in the hill | f2083-2107 |
| 4 | I'm gonna take out all your gang | f2143-2185 |
| 5 | All the gang | f2185-2206 |
| 6 | Repress, it's a motherfucking gang | f2206-2262 |
| 7 | Gang, everything I take is on the side | f2263-2279 |
| 8 | Gang, everything I take is on the side | f2316-2340 |
| 9 | I'm down | f2341-2360 |
| 10 | One day you will see that L. O. J. | f2361-2417 |

## Hard bans (carried from v3 + v4 additions)
- NO geq, NO tmix, NO frame interpolation/blending, NO dissolves, NO watermark
  on cards/end card, NO "fix" for bleached dread tips (canon).
- NO darkening Quezada (likeness lock). NO Murakami flower anywhere in v4.1.
- NO zoompan anywhere except the explicitly directed HELD red stills.
- NO round-1 clips anywhere (owner-marked UNUSED).

## Safety strategy (v3's lesson, repeated)
1. Build pieces first. Section-test EACH new section in isolation with
   check_flash.py BEFORE the master build (done in v4 for the mirror block,
   red-wall blocks, sprite blocks; v4.1's new footage reuses those same
   sections and grades).
2. Assemble the master, run the FULL-master safety check (WCAG + Japan). PASS.
3. Encode the DELIVERABLE (CRF 24, <98MB) and run safety on THE DELIVERABLE.
   PASS.
4. Own-eyes gate: boundary + midpoint reads on the deliverable (every new
   true-motion moment + captions), watermark static, exact 3600f/150.000s,
   audio MD5 = v1's.

## Carry-forward rules (owner — NOT broken)
- V2 opens (0:00-0:20). NO V4 anywhere. No beat 1 anywhere. V2-at-end NOT done.
  Ramp "...you're early." subtitle stays. Shot-1 wrong subtitle stays barred.
  Song tail silent ~13s as v1. v1/v2/v3/v4 untouched. Watermark stays (flag 1).
  No logo card at 0:00 (flag 2).

## Flags (for the parent — do NOT decide these in the build)
1. Watermark: kept per the v3 brief (study found none in any reference frame).
2. Logo card at 0:00: NOT done — V2 opens per carry-forward; logo only as end card.
3. Shorts-study effects layering (cuts, transitions, screen effects, visual
   overlays from the study doc when it lands) is a follow-up pass, not this
   build — the study doc was not ready at build start.

## As-built deviations (filled during the build)
- Duplicate finisher lane (~18:20 CT) reworked build_v41.py to the owner
  trims; this lane resumed from its checkpoint and reused its verified pieces
  (pA1/pA2/pB1 ffprobe-verified 48/48/55f).
- Disk quota wall: deliverable encode died at 35.7MB, retry attempt 2
  succeeded 2026-11-15 01:47 UTC. No files deleted.
- 1-frame held-still boundary offset (measured, see above) — 42ms, invisible.
- Deliverable as built: 94,469,942 B, sha256
  616b0a6653897cdd23077964599d37cc57bfe0fca3ca925f185b65225a6038ce, 3600f,
  audio MD5 fa41d23d... = v1's. Master 397,419,223 B, sha256
  cd923f4a51e64d95abbdcc8b43804d8c32a6ab2e48b9734cbbe4dbdedfea7be0.
