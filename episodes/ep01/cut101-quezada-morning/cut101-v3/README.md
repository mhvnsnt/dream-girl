# CUT 101 v3 — Quezada, morning (official motion redo)

20 s, 24 fps, 1920×1080. The first official CUT 101 under the real-drawings
test, after v1/v2 were filed as V1 still-style
(`episodes/ep01/_v1-stills-library/`).

Shot (boarded idea, kept): Quezada at the mirror; his reflection points
back; a half second late the blue Stand lands in the same pose in the
glass.

Performance: he starts more at rest, looks to the glass, the right arm
rises through an arc into the point, holds with a breath, notices the
Stand. The reflection is a live X-flipped instance and stays in sync.

Method: a poseable 3D toon proxy, official sheet as identity (front
head study, shirt graphic, resolved Stand art). Each unique exposure is
a new pose, not a transform of one raster. Rebuild:

```bash
python3 tools/cuts/build_cut.py cut101-v3
```

Deliverables: `dreamgirl_ep01_cut101_v3.mp4`, `check-frames/`,
`contact-sheet-keys.jpg`, `DIFF-REPORT.md`, `timesheet.md`,
`PROVENANCE.md`. Read `NOTES.md` before calling this locked show art —
the body is still a stand-in mesh.
