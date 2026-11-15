# CUT 107 — PROVENANCE

- Sources (read-only): `~/workspace/dream-girl/` — BIBLE.md, CAST.md,
  `docs/production/MUSE-OPERATING-RULES.md`, `docs/production/templates/CUT-SPEC-TEMPLATE.md`,
  `episodes/ep01/storyboard-e-konte-v1.md` (CUT 107, §7, V-18), Quezada sheet v1
  (`designs/media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp`),
  CUT 101 v3 check-frames, CUT 105/106 GATE-REPORT + scripts.
- Generation: built-in `media.generate_image` (Horde blocked after one real attempt;
  Gemini 403). Every grid conditioned on the Quezada v1 sheet (K1–K4) or a key/grid as
  likeness-only reference. No stock, no trace, no hand-drawn substitutes.
- SFX: synthesized in-repo (`make_flare107.py`, numpy + stdlib wave) — flare-swell 2.0 s,
  shimmer 4.0 s. No recorded foley claimed.
- Assembly: `assemble107.py` (MAP in FRAME-MAP.md) → JPEG stills → ffmpeg image2 @24fps,
  libx264 crf 18, yuv420p, `-frames:v 528`. SFX mixed with amix, `-t 22`, NO `-shortest`.
- Hashes (SHA256SUMS): silent mp4 `68a2bd68c90bf84be90224613368a49413fb4a8e8a06699b5dc4929caa025973`;
  sfx mp4 `d0581db6e4c03d5de9125c4d231f5c11998b6545b74f8583ba540911f3d440d0`.

## Files staged (episodes/ep01/cut107-quezada-red-one/)
- `dreamgirl_ep01_cut107_v1.mp4`, `dreamgirl_ep01_cut107_v1_sfx.mp4`
- `grids/` — all 33 generated grids (webp) incl. spares/rejects (SHOW-HIM-EVERYTHING)
- `keys/` — K1–K4 (webp) + BG rooftop plate
- `drawings/douga/cells/` — 388 cropped cells (JPG q92; C5 is 4x2, A1 is 4x2)
- `gate/` — contact sheets (Beat A / B-threes / B-twos / C-ones / C-twos / D) + 11 check-frames
- `sfx/` — flare-swell.wav, shimmer.wav
- `docs/` — PREPRO.md, FRAME-MAP.md, timesheet.csv, GATE-REPORT.md, DIFF-REPORT.md,
  PROVENANCE.md, README.md, SHA256SUMS
- `scripts/` — crop107.py, assemble107.py, detect_borders107.py, make_contact107.py,
  make_flare107.py, horde_gen.py
- NOT staged (transient, reproducible): `stills/`, `frames/`
