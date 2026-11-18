# LADDER REEL — DELIVERY-GATE CLAIMS (DRAFT — finalise after L3 + assembly)

## Self-judgment

The ladder reel is a TOOLING PROOF, not a show scene: it proves the v4 composite
template, the timing checker, and the delivery gate on real staged layers, and it
proves the fourth-wall break as a show device. Four of five beats render clean
and gate PASS on own-eyes (L1 mouth cycle advances, L2 hair sway + mouth O,
L4 night TOD + ooze FX, L5 fourth-wall break f25/f42/f60 as designed). L3 was
OOM-killed at 34/144 in the first full build and is being re-rendered alone;
the reel is NOT complete until L3 lands and the assembly + 48fps experiment run.
Honest tier: the reel demonstrates the ladder and the template at V4 acting
quality; only L2 (12.0 pixel dps) and L3 (72 unique / 144f = 12.0 dps by
frame-map) hit the 12-drawings/sec register floor. L1 (4 mouth combos, 1.33
unique/s) and L4 (5 combos, 1.25 unique/s) are technique rungs, NOT 12dps
action cuts, and must never be presented as such. Known defects carried
openly: L5 over-frame card hard alpha edges (right side + bottom of the colour
head); L4 staged body art has an unpainted grey block on the forehead; L1/L4
pixel-span rates are FAILED class by the checker (mouth-only / hold-heavy
motion is sub-threshold — the frame-map dual-count is authoritative for
per-layer counts). No voice exists (TEMP BED only). No merge without owner say.

## Measurements

- Timing checker (timing_check.py, per-beat, pixel spans, threshold 1.5):
  L1 0.333 dps FAILED class (1 span / 3.0s, 66 sub-threshold drift pairs);
  L2 12.0 dps AT FLOOR (36 spans / 3.0s);
  L4 1.25 dps FAILED class (5 spans / 4.0s, longest hold 46f from f27);
  L5 9.2 dps BELOW BAR (23 spans / 2.5s, longest hold 24f f1-24 by design,
  20 1f accents from transform steps).
  Full-reel check (frame-map + beats, §0.6) runs after L3 + assembly.
- Frame-map dual-count (reel/frame_map.json + beats.json): L3 body 72 unique /
  144f = 12.0 dps (twos — ones owed); L1 4 unique combos; L2 secondary hair
  8 transform states; L4 5 unique combos + ooze transform reveal; L5
  over-frame 24 transform states (not drawings).
- Own-eyes gates: L1 f10 PASS; L2 f36 PASS; L4 f48 PASS (tooling proof; body
  art defect noted above); L5 f25/f42/f60 PASS (break reads as designed).
- Safety: check_flash.py PASS required on the assembled deliverable encode
  (not yet run — assembly pending L3).
- Tahoma2D shiage: PNG->TLV ingest PROVEN (comp_0010.tlv + .tpl, rc=0);
  bare TLV->PNG round-trip exports BLACK (palette/scene context needed) —
  full shiage loop NOT proven headless; interactive painting needs a GUI
  session.

## What is still owed (exact routes)

- L3 re-render alone (reel_build.py --only L3), then full assembly
  (reel_build.py no --only) + 48fps experiment.
- Safety PASS on the assembled reel encode.
- Full-reel timing check with --frame-map + --beats (§0.6 enforcement).
- Delivery-gate manifest (needs assembled reel sha256) + this claims file
  finalised, gate run, gate report.
- Stage 6A to branch tools/production-line-v4 under episodes/ep01/ladder-reel/,
  NO MERGE.
