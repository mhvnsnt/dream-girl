# FRAMES MANIFEST — living-worlds study evidence frames (NOT staged in the repo)

The frame PNGs measured in this study are too heavy for a docs branch (97 MB total).
They stay in the workdir at `~/workspace/_living-worlds-study-20261113/` as the evidence
behind the numbers in REPORT.md. Everything else (reports, checkpoints, measurement
data) IS staged on branch `docs/living-worlds-study`.

## Thread 1 — living/active worlds (`thread1-living-worlds/frames/`, ~17 MB, 18 entries)
- `contact-1fps-1.png` (t0–31), `contact-1fps-2.png` (t32–63), `contact-1fps-3.png` (t64–97),
  `contact-1fps-4.png` (t96–97) — 1 fps contact sheets, all viewed own-eyes.
- 12 full-res stills: `amb-t6.5.png`, `amb-t7.5.png`, `amb-t8.5.png`, `amb-t19.0.png`,
  `amb-t20.0.png`, `amb-t62.0.png`, `amb-t63.0.png`, `amb-t64.0.png`, `amb-t65.5.png`,
  `amb-t83.5.png`, `amb-t84.5.png`, `amb-t90.5.png`.
- `diffs_edge_center.npy` (130,944 B, 2,336 per-frame rows) — staged in the repo.

## Thread 3 — camera mapping + real camera angles (`thread3-camera-mapping/frames/`, ~80 MB, 11 entries)
- `scene-cuts.txt` (407 B, 48 cuts at threshold 0.4) — staged in the repo.
- `per-sec/s001–s097.png` — 97 one-per-second frames, all viewed own-eyes.
- 4 contact sheets (`contact-5x5-1.png` … `contact-5x5-4.png`), all viewed own-eyes.
- 5 verification strips viewed frame by frame: fisheye s2–6, fisheye-verify s3.5–7.5 @8fps,
  scream s61.5–66.5, impact s48.4–50.6, POV s75.5–78.5.

## Thread 4 — camera techniques (ephemeral, /tmp/t4)
- `/tmp/t4/f001–f049.png` (one frame every 2 s, 640 px wide) + `/tmp/t4/contact.png`
  (7×7 contact sheet). Source video untouched in `~/workspace/_crazy-rari-study-20261113/`.

## Source video (shared by all threads)
- `~/workspace/_crazy-rari-study-20261113/fb-crazy-rari.mp4` (24,451,281 B) /
  `fb-crazy-rari-h264.mp4` (34,860,341 B), 1280×720, 24.0 fps, 97.387 s, 2,337 frames.
