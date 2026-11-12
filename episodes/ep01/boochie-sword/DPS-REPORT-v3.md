# DPS REPORT — BOOCHIE SWORD v3 (48fps, face-locked)

Clip: proof/boochie-sword-v3-48fps.mp4 — 346f / 7.208s / 1280x1280 / 48fps / 10,881,987 B / sha256 0a0779662557944ad49041b5b15fa9394c154f992892329bfcf0cfdeb9079704.
Verified: ffprobe 346f, 48fps, 7.208333s; ffmpeg full decode exit 0, no errors.

## Unique drawings — MEASURED from the actual files (never guessed)
- Cell files on disk: 141 (117 N-cells + 24 DV cells).
- Byte-identical duplicates among the cells: 12 — ALL of them are the divider's
  symmetric return-leg pairs (DV-001=DV-024, DV-002=DV-023, DV-003=DV-022,
  DV-004=DV-021, DV-005=DV-020, DV-006=DV-019, DV-007=DV-018, DV-008=DV-017,
  DV-009=DV-016, DV-010=DV-015, DV-011=DV-014, DV-012=DV-013).
  The logo spin swings out 0°→50° and back 50°→0°, so the return leg reuses the
  same rotation angles. That is how a swing works, not a defect — but it means
  12 fewer unique drawings than the cell-file count.
- **Unique drawings: 141 − 12 = 129.**
- **DPS: 129 / 7.208s = 17.9 dps.**

## Correction to the forecast
The checkpoint forecast 19.6 dps (141 / 7.208). That counted all 24 divider
cells as unique. The honest measured number is **17.9 dps**. Reported here
because the owner ordered the REAL number, never padded. The 1.7 dps difference
is entirely the spin's return leg repeating angles — the motion is unchanged.

## Holds (verified identical by frame hash — true holds, not redraws)
All 10 holds in the clip are pixel-identical across their full duration:
- N-021 anticipation f21–24 (4f)
- N-024 suspense f27–38 (12f)
- N-031 peak f45–66 (22f)
- N-050 settle f85–90 (6f)
- N-051 hero A f91–132 (42f)
- DV-24 landing f181–204 (24f)
- N-070 settle f223–228 (6f)
- N-081 mid-flare f239–258 (20f)
- N-096 billow f273–284 (12f)
- N-117 hero B f305–346 (42f)

## Why 17.9 is correct (not a failure)
v2's 43.9 dps was bought by redrawing the face every frame — that is exactly
what made v2 read as fast-forward. v3 trades the number for readable motion:
the body is on ones with MORE inbetweens in the slow segments, the face locks
for studied durations, the holds are honest. The target is smooth MOTION, not
the number. The body motion is dense (every slow segment doubled); the face
holds are the deliberate, studied part.
