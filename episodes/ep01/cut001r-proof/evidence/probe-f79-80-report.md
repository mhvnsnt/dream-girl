# CUT 001R — 2-frame probe f79–80: sequence-offset fix verification

- Date: 2026-11-22, probe run 12:21:47–12:22Z (199th successor, Dream Girl 6B fix lane)
- Purpose: verify the run-69 root cause + fix in isolation before the full re-composite.
  Run 69's composites ran with `layers/character/` and `layers/fx_merged/` missing
  files 0001–0024 (runner SKIPs those batches as staged, only pulls back the batch
  being composited). The v4 template loads each layer dir as an image sequence from
  its first file (`node.frame_start=1`, `frame_offset=0`,
  `frame_duration=len(files)`), so scene frames mapped out of range: comp 25-48
  rendered an empty room, comp 49-96 rendered HELD, and the blink never appeared.
- Probe: same v4 template + same args as run 69 / chestline composites
  (`--bg bg_001r_1920.png --body-seq /var/tmp/cut001r/layers/character
  --fx-seq /var/tmp/cut001r/layers/fx_merged --book-seq layers/book
  --tod morning --start 79 --end 80 --out-dir probe_f79-80 --push-in 1.04
  --push-start 1 --push-end 96 --vignette-mask reel/_plates/vignette-mask.png
  --no-glare`), with the COMPLETED layer dirs (character + fx_merged 0001–0096,
  pulled from the branch by the 198th). Ran in the chestline lane's comp 1-24
  staging gap; no second Blender, no collision (its log never advanced during it).
- Result: PASS. Probe comp_0080 viewed directly — both eyes CLOSED (lid lines +
  lashes, no irises), head slightly tilted, character present full figure, skin
  tone held, tablet in hand. The blink (character frames f77–84 CLOSED) now
  appears in the composite.
- Pixel verification (1920x1080, eye box x880–1060 y85–165, torso box x800–1100 y400–600):
  - probe f79-vs-f80 eye diff 0.1 (both closed, as expected for blink f77–84)
  - probe f80-vs-run69 comp_0080 eye diff 5.7 (different eye state: closed vs open)
  - probe f80 torso mean (16.4, 10.4, 8.6) vs run-69 comp_0030 empty-room torso
    (153.1, 128.8, 133.8), diff 126.77 — character present
  - probe f80 torso ≈ run-69 comp_0080 torso (16.6, 10.6, 8.7) — same character/pose
- Scope note: probe frames use the OLD (pre-chestline-fix) character frames, so the
  chestline slit is still faintly visible in probe f80. The probe proves the OFFSET
  fix only. The chestline fix is verified separately on the chestline lane's NEW
  comp 1-24 (line gone, f1 preserved).
- Files (home disk: `cut001r-proof/probe_f79-80/`):
  - comp_0079.png — 3,391,387 B — sha256 3eb3ef31fb051177d82518a65838b0ee0c9bbdb0492c32b8a38d71ec593bf0bf
  - comp_0080.png — 3,391,781 B — sha256 6124edc190e7b99845efd65b1664d3184e00cfb53c2aac6643603d5239062a3a
  - probe.log — template log ("V4 COMP TEMPLATE: render done", Blender quit cleanly)
- Runner fix (same hour): `composite_batch` in `gate_and_run_6b.sh` now ensures
  character/fx_merged 1..end (was: start..end only), so a SKIP-as-staged batch is
  still pulled back when a later step consumes the whole directory as a sequence.
  Canonical `run-6b/` + live `/var/tmp/cut001r/` copies, DIFF-OK, bash -n OK.
  The runner script itself is NOT on the branch (404), so it is not staged.
- Status: probe is verification only. The full re-composite is the chestline lane's
  flow (fixed-texture character re-render + all 96 comps + mp4 re-encode). Step 6
  deliver waits on a passing re-composite — NOT done.
