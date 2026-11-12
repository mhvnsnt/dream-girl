# CUT 001R v1 — notes

Rebuild from the repo root (after `./setup_toolchain.sh`):

    python3 tools/cuts/build_cut.py cut001r

4.00 s, 96 frames, 24 fps, 1920×1080, character on twos.
Layout follows `episodes/ep01/storyboard-e-konte-v1.md` §2.

This is a 2.5D Blender cutout-puppet cut, not 48 newly inked genga/douga
drawings. See PROVENANCE.md for the full honesty list.

Do not overwrite the disowned draft in
`episodes/ep01/cut001-tammy-weight-shift/`.

The contact sheet (`contact-sheet-48.png`) shows **46** unique body/face
exposures (C-01–C-46). H-01 and H-02 are hair-layer offsets on C-17 and
C-46, not extra full-frame drawings. C-40 is held 4 frames (f81–84).
PNG frame sequence is rebuilt by the script and is not committed
(`frames/` is gitignored; ~299 MB). The mp4, check frames, timesheet,
and PROVENANCE are in the repo.

A different CUT 001R landing already exists on main at
`episodes/ep01/cut001r-tammy-puppet/render-v1/` (PIL composite; commit
1a8cff1). This `cut001r-v1/` folder is a separate Blender 5.2 EEVEE 2.5D
cut from the approved `tammy-figure-fullbody-v1` pieces. It does not
overwrite `render-v1/` and does not use the pieces-v2 / kit head.
