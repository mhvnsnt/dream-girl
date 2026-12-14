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


## 2026-12-14 — CUT 001R v3 landed on main (Claude, Dream Girl channel)
Marq's words (2026-12-14 12:53 PM CT, verbatim, replying to the suggestion to build the diary hub in M Spawn and finish the first cut):

> "You can do both, build the hub and do the first cut, and then see, can you make more than one game on spawn? You can make more than one game on spawn, right? So we need to make a game for this on spawn, and then bring whatever spawn makes and all its code over into this as the spawn created like part of this, like and just add it into this repo, because that might help us with the 2D and the 3D parts. It'll definitely help with the 3D parts, but pretty much spawn becomes part of our show production for the 2D and 3D stuff in this and in Cape Jones and in my other shows like God Molecule and stuff like that."

What was done for "do the first cut":
- The newest CUT 001R was the v3 build on branch `tools/production-line-v4` (7bd5ac7, 2026-11-23): all 96 frames already composited and encoded there, gates passed except the drawings-per-second floor. HANDOFF's "composite/encode pending" was out of date.
- Brought `episodes/ep01/cut001r-proof/` (frames, layers, evidence, TEMP proof mp4) plus `tools/comp/v4_comp_template.py`, `tools/comp/comp_cut.py`, `docs/production/tooling/timing_check.py` and `delivery_gate.py` onto main.
- Encoded a no-audio picture master `dreamgirl_ep01_cut001r_v3_picture.mp4` from the comp frames; re-checked frames (f49/f61/f80/f96), ffprobe and a luma flash check. Details and open gaps in the folder's README.md.
- The diary hub and the Spawn game are separate work and are not in this entry.
