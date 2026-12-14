# CUT 001R blink redraw (v4)

Owner note (2026-12-14): in v3 the blink "didn't fully cover the eyes ... It didn't come from above
her eyelashes", so the top of the open eye still showed while she was "closed".

- `lid.py` — draws the eye with the lid at any position t (0 open .. 1 closed). The open eye's own
  top lash band (from v3 f72) travels down column by column onto the closed-lid curve; the space it
  leaves becomes lid skin taken from her own lid/cheek in v3 f80 (left eye: OpenCV inpaint from the
  surrounding skin; right eye: her own lid skin mirrored up, because hair surrounds it). Face marks
  near the eye (piercing dots, cross) are kept untouched. Real-source-only: no generated pixels.
- `render_blink.py OUT_DIR` — renders f73–f88 on twos: f73–74 0.35, f75–76 0.70, f77–84 closed,
  f85–86 0.70, f87–88 0.35, aligned to each frame's camera push-in (`align.py`, OpenCV ECC affine).
- `check_blink.py FRAMES_DIR [first last]` — the measuring gate. Per frame and per eye: how much
  of the open eye (white + iris) still shows, and how far the top lash line has come down. FAILS if
  the eye changes but the lash line hasn't moved, if any of the eye shows while the lid is down, or
  if the lid doesn't travel down and back up in order. Run it before showing any blink.
- `grid.py` — pixel-grid zoom crops used to place the lid curves.

Needs: python3, numpy, opencv-python-headless, Pillow.

Dec 14 2026: this one-cut version is kept as the original. The same method now works for any
character and cut in `tools/blink/` (auto eye finder, redraw, check, repo-wide gate).
