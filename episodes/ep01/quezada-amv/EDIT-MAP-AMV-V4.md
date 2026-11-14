# AMV v4 — EDIT MAP (Quezada "ROCKSTARSH!T", the performance upgrade)

Source: AMV v3 deliverable (assembly/quezada-amv-v3.mp4, 3600f / 150.000s @24fps,
1280x1280, staged cuts/quezada-reel-230 @ 474c644). v1/v2/v3 stay EXACTLY as-is,
untouched. v4 is a NEW file: assembly/quezada-amv-v4.mp4, same 3600f / 150.000s,
same audio (v1's, MD5 fa41d23d...).

## Why v4 exists
Owner verdict on v3 (2026-11-14 ~13:54 CT): v3 has bad crops and zoom-ins/edits,
but "we can keep upgrading this." Order: NEW clips of Quezada doing RAP MUSIC
VIDEO stuff — he KNOWS he's in a music video and is performing to the camera
(jumping around, gun gestures/poses, high energy, direct-to-camera attitude) —
in the mirror room or other rap-video settings, with anime stuff + MURAKAMI-ESQUE
little characters floating around him (NOT the literal flower), a 2D/3D feeling,
spliced into v3 so the new stuff is ~40% of the runtime WITHOUT making it longer.
Likeness lock (binding): Quezada is LIGHT-SKINNED, pale like his original art
(a paler tan is fine); the newer generative stuff made him darker brown and lost
the likeness — NEVER darken him. Do not change any old footage.

## New footage (1441f / 60.04s / 40.03% of 3600f — measured in the build)
- 4 performance stills (media.generate_image, identity-anchored on the real
  Quezada photo + the approved cutout, own-eyes gated each):
  PERF-A jump in the mirror room (arms spread, dreads flying, wisps),
  PERF-B finger-gun gestures at the camera (mirror room, both hands in frame),
  PERF-C flat red wall (JIRACHI world, point + finger-gun, direct to camera),
  PERF-D crouch low pointing up at the viewer (mirror room, low angle).
  Gate: A PASS, B PASS-WITH-NOTE (finger letters read as invented glyphs),
  C v1 FAIL (skin read medium tan — regenerated with "VERY PALE, almost white",
  r2 PASS), D PASS-WITH-NOTE (wisp sides swapped vs the cutout — disclosed).
- 6 Murakami-esque sprite characters (original, Superflat language — NOT the
  flower, NOT a copy of Mr. DOB): blue 3-eyed blob, pink bear-eared third-eye
  monster, green rabbit-eared one-eye monster, purple many-eyed jellyfish,
  orange toothy mushroom, white big-eyed skull. Keyed from a character sheet,
  composited floating with bob + slow drift (the "kind of 3D" layer).
- Animation method (ACID RE-FLEX model, proven in the v3 study): stills animated
  with ffmpeg zoompan push-ins/pull-outs + the v3 internal-cut method
  (wide/med crops as angle changes, 1–3s shots on the onset grid). NO
  media.generate_video was used — the tool's own rule requires the task to state
  HOW MANY videos may be made, and this task states no number, so the lane made
  zero video-gen calls. If the parent authorizes a count, a v4.1 pass can swap
  true-motion clips in.
- WORLD 6 (new): flat red wall performance. Grade = eq sat 1.00 con 1.02 +
  noise 7, NO colorbalance (the wall is already flat red; do not push reds).

## Coverage map (new perf replaces v3 ranges; everything else is v3 reused)
- A f192–287: a3 -> PERF-A wide 48 + med 48 (FIXES a3's top black strip).
  f425–479: a5b -> PERF-B close 55.
- B f818–879: d2 -> PERF-A med 62 (+blob+bear sprites).
- C f1265–1336: m1b+m1c -> PERF-D wide 48 + PERF-B close 24.
  f1337–1456: m2a/b/c -> PERF-B wide 48 (+jelly+skull) + PERF-D med 48 (+bunny)
  + PERF-B 2-way mirror 24 (FIXES m2c's seam-through-head: mirror of a centered
  still is symmetric, no head cut).
  f1505–1543: m3b1 -> PERF-A med 39 (+blob). f1545–1576: m3b2+m3c -> PERF-D close 32.
  f1577–1615: c1a -> PERF-A med 39 (+bear+shroom).
- D f1769–1864: cv2a -> PERF-D wide 48 (+skull) + PERF-B med 48 (+jelly).
  f1972–2040: s1b -> PERF-D wide 69 (+blob+bunny; C1 caption draws over it).
  f2041–2120: s1c -> PERF-B med 80 (C2/C3 captions). f2121–2179: s1d1 -> PERF-D
  close 59 (C4 starts f2143). f2201–2277: b2a -> PERF-B close 48 + PERF-D med 29
  (C5/C6 captions). Freeze f2278–2279 holds the last frame of the new PERF-D
  piece (not seg14 f77). f2328–2440: b2b+b2c -> PERF-C med 56 + close 57,
  WORLD 6 (C7pt2/C8/C9 captions).
- E f2441–2536: f1a+f1b -> PERF-A wide 48 (+bear+blob) + PERF-D med 48 (+bunny+jelly).
  f2633–2680: f1e -> PERF-A med 48 (+skull+shroom). f2681–2728: f1f -> PERF-C
  close 48 (WORLD 6 enters the fill tail). f2760–3016: splE1 REBUILT with fixed
  close crop (x 320->480: the face x800–1050 is now fully in the close band
  with the skeleton hand; verified on beat2 f150). f3017–3120: splE2 -> PERF-C
  wide 52 + close 52 (WORLD 6). f3169–3216: bb3 -> PERF-C med 48. f3217–3264:
  bb4 -> PERF-C close 48. f3265–3304: bb5 -> PERF-C close 40.
- F f3305–3575: splF REBUILT as splitF + 3 sprites bobbing over the panels.
- Kept from v3 untouched: poster, both cards, all 6 flashes, all 6 glitches,
  zoom, turnaround, M1 entrance (m1a), M3 entrance (m3a), Cvar1 tail, Cvar2
  tail, shot1 head/tail, fill middle, beat2 head, beat3 bb1/dip/bb2/bb5, end card.
  Captions C1–C9 unchanged (same frames, same text, same source).

## Worlds + grades (v3's 5 + WORLD 6)
- W1 dark mirror room (cold blue-black), W2 white void, W3 poster field,
  W4 amber bridge, W5 hot red fight (unchanged from v3).
- WORLD 6 flat red wall: eq sat 1.00 con 1.02, noise alls=7, NO colorbalance.

## Effects inventory (v4 total)
v3's 14 types carried over + 2 new: (15) performance-still push-in/pull-out
(zoompan on generated stills, 30 pieces), (16) floating Murakami-esque sprites
(bob + drift overlays, 11 pieces + split-F). Cut count as-built: 83 pieces ->
82 cuts (v3: 80 pieces / 79 cuts), inside the 60–90 target.

## Hard bans (carried from v3 + v4 additions)
- NO geq, NO tmix, NO frame interpolation/blending, NO dissolves, NO watermark
  on cards/end card, NO "fix" for bleached dread tips (canon).
- NO darkening Quezada (likeness lock). NO Murakami flower anywhere in v4.
- NO video-gen calls (count not authorized — see above).

## Safety strategy (v3's lesson, repeated)
1. Build pieces first. Section-test EACH new section in isolation with
   check_flash.py BEFORE the master build: the new mirror block (f1337–1456),
   the red-wall blocks (f2328–2440, f3017–3264), the sprite blocks.
   Fix hotspots at the section level (grade down, hue down, grain down).
2. Assemble the master, run the FULL-master safety check (WCAG + Japan). PASS.
3. Encode the DELIVERABLE (CRF 24, <98MB) and run safety on THE DELIVERABLE.
4. Own-eyes gate: boundary + midpoint reads on the deliverable (every section
   midpoint + every new-performance moment + captions), watermark static,
   exact 3600f/150.000s, audio MD5 = v1's.

## Carry-forward rules (owner — NOT broken)
- V2 opens (0:00–0:20). NO V4 anywhere. No beat 1 anywhere. V2-at-end NOT done.
  Ramp "...you're early." subtitle stays. Shot-1 wrong subtitle stays barred.
  Song tail silent ~13s as v1. v1/v2/v3 untouched. Watermark stays (flag 1).
  No logo card at 0:00 (flag 2).

## Flags (for the parent — do NOT decide these in the build)
1. Watermark: kept per the v3 brief (study found none in any reference frame).
2. Logo card at 0:00: NOT done — V2 opens per carry-forward; logo only as end card.
3. media.generate_video count NOT authorized in this task — v4.1 can add
   true-motion clips if the parent authorizes a number (up to 6 per task).

## As-built deviations (filled during the build)
- Caption method: first build failed on pB6 — inline `text='Bitch, I'm broke'`
  broke the filter graph at the apostrophe. Switched to v3's exact proven
  method (textfile= + escaped commas + fontsize 44, y=h-90). pD5 rebuilt.
- Audio source: first master/deliverable muxed audio from the song MP3 (wrong
  MD5, wrong codec). Rebuilt with audio from v1 (AAC) per v3's build — MD5 now
  exactly v1's (fa41d23d…).
- Disk quota wall: first master mux died at 275MB (os error 122, process died
  silently). Freed 387MB of MY lane's own copies; reuse-by-reference
  (v3 pieces read directly from assembly/v3-pieces, no copies into v4-pieces);
  one-step concat+mux (no 320MB intermediate). VM restart wiped /tmp mid-safety
  — safety re-run with outputs in v4-work/safety/.
- Counts corrected: coverage first written as 1458f/40.5% by an arithmetic slip;
  the PLAN asserts the true 1441f / 60.04s / 40.03% and 83 pieces / 82 cuts.
- Deliverable as built: 70,456,136 B, sha256
  83502e476b3c3620aa265e93f968b37c7d71f4336dcf1c996164d24021ed528f, 3600f,
  audio MD5 fa41d23d… = v1's. Master 342,867,565 B, sha256
  3bb522160f7173e11040ebc705d33c20659289ba913e6c6fa077f0f1fede541d.
