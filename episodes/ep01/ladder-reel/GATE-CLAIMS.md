# LADDER REEL — DELIVERY-GATE CLAIMS (FINALISED 2026-11-15 ~05:00 CT)

## Self-judgment

The ladder reel is a TOOLING PROOF, not a show scene: it proves the v4 composite
template, the chunked L3 finish (A/B-validated push flags), the timing checker,
and the delivery gate on real staged layers, and it proves the fourth-wall break
as a show device. All five beats rendered and assembled: L1/L2/L4/L5 post-fix
renders + L3 completed chunked (82–108 + 109–144) after three OOM kills, with
frame 81 re-rendered alone after a corrupt write. Own-eyes gates: L1 f10 PASS,
L2 f36 PASS, L4 f48 PASS (tooling proof), L5 f25/f42/f60 PASS (break reads as
designed), L3 sequence advances (f82→f88 mean|diff| 21.93). Safety: check_flash.py
PASS (WCAG 2.3.1 PASS, Japan broadcast PASS, 0 red flashes). Honest tier: the
reel demonstrates the ladder and the template at V4 acting quality; only L3
(72 unique / 144f = 12.0 dps by frame-map, 13.167 pixel dps) hits the 12/sec
register floor. L1 (0.333 pixel dps) and L4 (1.25 pixel dps) are technique
rungs, NOT 12dps action cuts, and must never be presented as such. KNOWN GATE
FAILURE, NAMED OPENLY: §0.6 FAIL — L4-V4-mouth-ooze is an UNMARKED SUB-V4 BEAT
(1.25 pixel dps, no ladder-rung or universe-language mark). The design lane
must rule: mark L4 as a ladder-rung technique beat with reason, or re-cut L4
to 12dps. Full-reel headline 7.73 effective dps is BELOW the 12/sec scene
floor — expected for a ladder reel that deliberately includes V3/V3+ rungs;
per-beat numbers are the authoritative read. Known defects carried openly:
L5 over-frame card hard alpha edges (right side + bottom of the colour head);
L4 staged body art has an unpainted grey block on the forehead. No voice
exists (TEMP BED only). No merge without owner say. Home disk quota is
exceeded, so the reel mp4 + L3 mp4 live in /var/tmp with symlinks in reel/
until quota is freed or the files are staged to the branch.

## Measurements

- Assembled reel: dreamgirl_ep01_ladder_reel.mp4, 1920x1080, 24fps, 444f,
  18.500s, sha256 7aefd1b1fc339cc7a11cd588f6584fc12e69e56e91b8a282cd29c45b4af7d29d.
  L3 beat: dreamgirl_ep01_ladder_L3.mp4, 144f, 6.000s, sha256
  080377929762bb1b55f64a57d0743236362e66a929360f9394b57953c5472caa.
  48fps experiment: beat3-48fps.mp4, 48fps, 288f (frame duplication only),
  6.000s, sha256 d8697f6d0a4ae1628cac817e3df86c2bc334049c2b71701f5fc585cbad9d4ade.
- Timing checker, full reel (timing_check.py --frame-map reel/frame_map.json
  --beats reel/beats.json): HEADLINE 7.73 effective dps (143 spans / 18.5s),
  BELOW BAR (scene floor 12.0/sec). Longest hold 74f (3.083s) from f1.
  Per beat: L1 0.333 dps; L2 11.667 dps; L3 13.167 dps (body 12.0);
  L4 1.25 dps; L5 9.2 dps. Frame-map: body 81 unique / 444f = 4.378/s;
  layer-summed drawings mean 6.125/s, max 12/s (windows 6–11 at 12/s).
  §0.6: FAIL — L4-V4-mouth-ooze unmarked sub-V4 beat (violation named above).
- A/B push-flag test: A mean|f1-f2| = 3.0269 (LARGE), B = 0.0000 (TINY) —
  flags control the curve; chunking valid. L3 chunks 63/63 rendered rc=0.
- Safety: check_flash.py on the assembled reel — verdict PASS
  (wcag_2_3_1 PASS, japan_broadcast PASS, red_flashes_total 0,
  peak_saturated_red_fraction 0.1853 at f189).
- L3 frame integrity: all 144 comp frames PIL-verified after f81 re-render
  (f81 was corrupt: truncated OOM-kill write, bad IDAT checksum; re-rendered
  alone, f81→f82 mean|diff| 0.1037 — slots in cleanly).
- Home disk quota: EXCEEDED — reel/L3/comp_frames/ copy failed at 82/144
  (only comp_0082 landed); L3 mp4 + reel mp4 + 48fps encode live in /var/tmp
  (/var/tmp/l3run/, /var/tmp/reel-asm/) with symlinks in reel/. /var/tmp is
  RAM-backed, NOT durable — stage to the branch promptly.
- Tahoma2D shiage: PNG->TLV ingest PROVEN; bare TLV->PNG round-trip exports
  BLACK — full shiage loop NOT proven headless.

## What is still owed (exact routes)

- DESIGN DECISION (parent/design lane): L4 §0.6 FAIL — mark L4 as a
  ladder-rung technique beat with reason, or re-cut L4 to 12dps. Until ruled,
  the reel does NOT pass the delivery gate and must not go to the owner as a
  passing deliverable.
- STAGE 6A to branch tools/production-line-v4 under episodes/ep01/ladder-reel/,
  NO MERGE (reel mp4 + beat mp4s + frame_map/beats + timing + this claims file
  + gate record; sources live in /var/tmp — upload from there via gh api).
- 6B CUT 001R proof per COMPOSITE-DRIVER.sh (Blender path MUST be
  /var/tmp/bl524/blender-5.2.4-linux-x64/blender — the driver still points at
  the dead ~/workspace/_cut001r-v3-20261111/ path; outputs must relocate to
  /var/tmp until home quota is freed).
- Home quota: free ~150MB+ (owner/parent call — all current usage is live work)
  or keep outputs in /var/tmp + stage promptly.
