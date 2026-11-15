# PROVENANCE — CUT 109 (BOOCHIE, THE DARK POLE)

## Sources (read before production)
- `storyboard-e-konte-v1.md` § CUT 109, manga p.10 panel 2, P-029 (konte: 18s, 432f, twos; pitch f1–288, shadow f289–384, grin f385–432; line [PH]; shadow with too many fingers, deliberate, §9 F-05 / A-07)
- `skills/dream-girl-scene-builder/SKILL.md` (idea→shots→timestamps→camera→actions→dialogue→references→prompt)
- `docs/BIBLE.md` (dark pole = Junji Ito detail + Tokyo Ghoul / Psycho-Pass-style 2D darkness/lighting vs bright washed pastel Sanrio; STYLE ONLY, never cyberpunk/future)
- `docs/CAST.md` (Boochie spec: tall curly afro/mohawk with shaved sides, clear-frame glasses, light mustache + chin scruff, layered chains + cross pendant, black-and-pink dragon-pattern happi jacket over black hoodie, crossbody pouch, light-brown skin LOCKED)
- `docs/production/MUSE-OPERATING-RULES.md`, `docs/production/templates/CUT-SPEC-TEMPLATE.md`, `docs/production/TIMING-STANDARD.md`
- CUT 104 `PREPRO.md`, `GATE-REPORT.md`, `NOTES.md` (day rhyme — same character, same pitch, now at night); CUT 107 `GATE-REPORT.md`; CUT 108 `CHECKPOINT.md`; `~/workspace/dream-girl/AGENTS.md`
- Boochie references: face close-up v1 = DEFAULT likeness (owner APPROVED 2026-11-10 16:46 CT); body/outfit sheet v1 APPROVED (owner ❤️ 2026-11-10 21:15 CT; printed "6'1"" is generator-invented, NOT canon). No full-body photo exists — full body is extrapolation.

## Generation
- Horde: ONE real attempt, BLOCKED — submitted id 6121b5b9-0753-4ecc-acde-d4c59b0f70a8, kudos 6.0, Animagine XL 3.1, 512×512, queue 394→282, timeout at 180s, no file.
- Built-in generation (fallback, route-switching law): 25 generations — 4 keys (2048×1152, 16:9), 20 grids, 1 BG plate (2240×1120). All PNG, eye-gated at full size.
- Gemini: 403 — NOT used.
- No purchase, no paid route.

## Assembly
- `crop109.py` — true-border detection per grid (edge-score peaks; adjacent detections <30px merged; C1 pre-merged at 35px gutters)
- `assemble109.py` — MAP tiles 432f, all twos; stills JPEG q95; blurred-surround cell fit (portrait 1080×1080, landscape 1920×1080); grade: blurred-surround darkened 0→10% by first-use progress; keys get edge-weighted vignette mask; character never re-lit
- `ffmpeg` — image2 24fps, libx264 crf 18, `-frames:v 432`; SFX mux `-t 18`, NO `-shortest`
- `diff_report109.py` — mp4 decoded to 320×180 grayscale; mean |diff| %; ground truth from timesheet.csv

## Audio
- `sfx/streetlight-hum-18s.wav` — synthesized by `make_hum.py` (50Hz + harmonics), 18.000s, ffprobe-verified. Stand-in, disclosed.
- VOX-BOOCHIE: MISSING_CLIP — no voice reference exists.

## Gaps logged
- `docs/production/PREPRODUCTION-PIPELINE.md` does NOT exist in the repo (verified by CUTS 102–108 lanes). Pre-pro built from CUT-SPEC-TEMPLATE + konte + TIMING-STANDARD.
- Konte §7 drawing count (176 = 9.78/sec) conflicts with the 12/sec house floor; brief's 216 followed.
