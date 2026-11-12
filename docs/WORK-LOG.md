# WORK LOG

## 2026-11-10 — casting day (MGuide chat)
- Origin: owner's Mars Fmmg post Nov 2 "Who wanna be in a cartoon?"
  (612 views) + Nov 10 long-form casting call on both profiles.
- 5 volunteers verified by full comment census (browser, as Mars):
  Quezada Christopher, Dion Blackhart, Montray Brooks, Boochie Boo,
  Terico Vega. Census FINAL: no other commenters; the only replies are
  the owner's own "hmu" (Nov 8). Three women reacted but never
  commented: Anith Senpai, Quantera Lawson, Dessy Sxmmxrs.
- Photo references collected from their real profiles (browser pass):
  13 face refs + 8 full-body refs. Boochie has NO full-body photo
  anywhere on Facebook (confirmed) — he owes one; he also needs an
  alt-contact reply from the owner (locked out of Messenger).
- Owner locked every character design + the show vision in this
  session (see CAST.md / VISION.md). Show named: DREAM GIRL.
- This repo created 2026-11-10 on the owner's order; work continues
  logged in BOTH mhvnsnt/mguide and mhvnsnt/dream-girl.

## 2026-11-10 — intro chat laws (Dream Girl side chat, evening)
- Owner law logged: REAL DRAWINGS + LIKENESS LAW
  (docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md) — real drawings
  per second with the DIFF-REPORT gate, likeness wiring, technique-not-
  look (Ghibli tools, our styles), the 3D-that-looks-2D law, test-puppet
  retirement + sketchbook story language, the likeness gate (v1 Tammy
  head killed for whitewashing), and activity-is-not-outcome.
- 3D Tammy head v6 turntable proven (front/40/90/back + mouth + eye
  swaps), likeness-checked against sheet v6 before the owner saw it.
- Models: MiniMax H3 w4a8 diffusion (12 GB) + VAE (1.1 GB) downloaded;
  GitHub release pieces (1.9 GB chunks) + TerraBox landing in progress.
- Research: 14 videos logged (frames + notes done; transcripts in
  progress).

## 2026-11-11 — restore of designs deleted in 881151f (DreamBot, PR #5)
- muse-agent commit 881151f had deleted 398 designs/ paths without naming
  them. PR #5 restored 397 byte-for-byte from 881151f^ (1 already identical
  on main was skipped; 0 conflicts). Manifest:
  docs/production/RESTORE-881151F-MANIFEST.txt. Write-up:
  docs/production/RESTORE-881151F.md. Merged as 0512a59 (2:30 PM CST).
- Four Tammy forefront portraits cited by tammy.json were copied from
  branch bootstrap/tammy-phase2 so those paths resolve. Honest MISSING
  labels left where CAST-locked sheets never had a filename in history.

## 2026-11-11 — repo wiring (DreamBot)
- Root `setup_toolchain.sh` (discover-first, idempotent), `requirements.txt`,
  `.gitignore`, `models/REASSEMBLE.sh` + `models/MANIFEST`, GitHub Actions
  CI for the three validators/smoke tests.
- `production/agent-studio/pipeline/graph.py` script node now reads the
  real EP1 script files (`script-part1-v1.md` / `script-part2-v1.md`); the
  dangling `episodes/ep01/script/ep01-….md` path is gone. Composition and
  storyboard nodes record whether those files actually exist.
- Box inventory: Blender 5.2.0 LTS at /workspace/dcc/blender-5.2.0-linux-x64
  (docs that said 5.2.3/5.2.4 were not matching this box). ffmpeg 7.1.5
  (docs that said 8.1.2 were not matching this box). Toon Boom Harmony not
  found. Krita / Tahoma2D / Rhubarb not preinstalled; pinned for optional
  `--download-dcc`.

## 2026-11-11 — CUT 001R v1 (DreamBot)
- First production cut of EP1 CUT 001R, 4.00 s / 96 f / 24 fps / 1920×1080,
  character on twos (46 body/face exposures + H-01/H-02 = 48 cutout-puppet
  exposures). Built in Blender 5.2.0 EEVEE as a 2.5D image-plane puppet
  from the owner's approved `designs/tammy-figure-fullbody-v1.png` pieces
  (never the pieces-v2 kit head; never an AI face).
- Rebuild: `python3 tools/cuts/build_cut.py cut001r`. Output:
  `episodes/ep01/cut001r-tammy-puppet/cut001r-v1/`.
- Honesty labels in PROVENANCE.md: CUTOUT_PUPPET, SINGLE_ANGLE,
  TABLET_POSE, MISSING_CLIP (VOX-TAMMY), SYNTHESIZED_STAND-IN SFX,
  DERIVED_LIDS, BGs painted in-repo (not AI_PLATE).
- The superseded draft in `episodes/ep01/cut001-tammy-weight-shift/`
  was not overwritten or reused.
- CUT 002 was not boarded as a production cut in this pass.

