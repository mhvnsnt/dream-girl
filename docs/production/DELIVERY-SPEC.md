# DREAM GIRL — DELIVERY SPEC (v1, 2026-11-11)

Written before CUT 001R's composite (audit rank 12: cheap to write,
expensive to retrofit). This is the spec every finished cut, still, and
manga page is delivered against. If a lane's output does not match this
spec, the lane says so in PROVENANCE.md — it does not silently ship a
different format.

## Video — master (episode cuts)

- **Resolution:** 1920×1080 (16:9). **Frame rate:** 24 fps (on twos for
  normal acting, on ones for fast action — the timesheet records which).
- **Codec:** H.264 (High profile) + AAC, in an MP4 container.
  **Audio:** 48 kHz stereo AAC for finals; WAV 48 kHz for the audio master.
- **Proven reference:** CUT 101 v3 on main — 1920×1080, 24 fps, 20.0 s,
  480f, h264+AAC, 17,411,300 B (PR #18, merge 998f5c14). A cut that does
  not match this shape says why in its PROVENANCE.md.
- **Per-cut payload (committed):** the mp4 + timesheet + check frames +
  contact sheet (distinct drawings) + SHA256SUMS + PROVENANCE.md +
  DIFF-REPORT.md (V2 cuts). PNG frame sequences are gitignored and
  rebuilt; they are not committed.

## Video — portrait / social cut (secondary)

- **Resolution:** 1080×1920 (9:16), 24 fps, H.264 + AAC, MP4.
- This is the Shorts / Reels / TikTok shape. The portrait render of
  CUT 001R v2 (940×2282) is the precedent that portrait delivery is in
  play; 1080×1920 is the standardised size going forward.
- **Open (owner call):** which cuts get a portrait version and which
  platform is the primary publish target. Do not invent a platform
  decision; record it here when he calls it.

## Manga pages / storyboard panels

- **Pages:** A4, 300 dpi, 6-panel grid (Krita template:
  `proofs/krita/template_png.py` / `build_manga_template_krita.py`),
  B&W-over-pink palette, lettering + diary-marginalia layers.
  Deliver PNG + PDF per page.
- **Panels:** individual panel images (P-NNN) as committed in
  `episodes/ep01/storyboard/`; assembly into 20 manga pages + PAGES.md
  (owed — parent's job).

## Stills / sheets / portraits

- **Sheets:** the sheet's own size (e.g. 2048×1560 diary-pink base sheet;
  2048×1400 wardrobe sheets). PNG or JPG as the lane's brief states.
- **Portraits:** delivered separately, one file each, numbered (owner's
  delivery rule). No contact-strip-only delivery.

## Audio

- **Voice:** WAV 48 kHz from the voice-weights system (Chatterbox);
  a voice is only "fitted" when the owner hears a sample and says so.
- **SFX / music:** no SFX list or music direction exists in the repo yet
  (audit §16 MISSING). Until one exists, a cut records its SFX as
  SYNTHESIZED_STAND-IN or MISSING_CLIP in PROVENANCE.md — never as real.

## Naming

- Cuts: `cutNNN-vN/` under `episodes/ep01/<cut-slug>/` (e.g.
  `cut101-quezada-morning/cut101-v3/`). Never overwrite an earlier
  version folder; add `.../cutNNN-v2/` etc.
- Panels: `P-NNN` under `episodes/ep01/storyboard/`.
- Sheets: `designs/<character>-<sheet>-vN.<ext>` (e.g.
  `designs/tammy-wardrobe7-fishnet-cap-v4.png`).
- Masters + SHA256SUMS + PROVENANCE.md are committed for every cut.

## Master / archive rule

- The repo (main) is the master. A cut counts as delivered only when its
  mp4 + timesheet + contact sheet + SHA256SUMS + PROVENANCE.md are on
  main, pull-back verified (size + SHA match). A branch-only cut is not
  delivered.
- Per the ONE-STORE RULE, a finished cut's payload is 100% hash-verified
  on GitHub OR TeraBox with pull-back proven before any local copy is
  cleared.
