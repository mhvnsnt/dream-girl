# VOICE BANKS — dark feminine song (Female Singer 1)

Lane: dark feminine successor (session 5dbd423e), 2026-11-15.
The voicebank decision is by MEASUREMENT (YIN f0 + spectral centroid +
level), never by label. The owner is the final ear on the full song.

## PICKED: Female Singer 1 = Hoshino Hanami (2026-11-15 ~10:12 UTC)

- Bank: **Hoshino Hanami -LoveSong- AI For DiffSinger [Beta2]**
  (author lottev1991).
- Source: https://github.com/lottev1991/LotteV-Voicebank-Update-Repo/releases/download/v0.0.2b/Hoshino.Hanami.-LoveSong-.AI.For.DiffSinger.Beta2.zip
  (public repo, no auth needed). Zip 535,986,796 B, sha256 not recorded
  on the release page — verified by size + zip test + `--inspect` CLEAN.
- Layout: `banks/hanami/Hoshino Hanami -LoveSong- AI For DiffSinger [Beta2]/`
  — 64 files, 553M. acoustic.onnx 327,695,599 B, dur.onnx 14,341,673 B,
  pitch.onnx 74,861,784 B, titaniagan.onnx 56,772,414 B (custom vocoder).
  dsconfig: diffsinger, 44.1 kHz, 128 mel bins, slaney, 3 speakers
  Root/Fragrance/Nectar. EN dict 926 entries, JA 1285, phonemes.txt
  71 phonemes. EN-primary — standard pipeline, NO literal hack needed.
- Test (S05 chorus1a, bars 32-40, steps=20, 36 notes): rendered in
  ~70 s. `--inspect` CLEAN (all models load).
- Measured (S05, 51-64 s sung window, YIN):
  - median f0 498.3 Hz = B4; mean 513.5 Hz; robust range G#4 (406.5 Hz)
    – E5 (673.3 Hz); middle 50% A4–D5; octave split 0% below C4 /
    63.1% C4-C5 / 36.9% above C5; most-sung G#4, B4, A#4, D5, E5.
  - median spectral centroid 2298 Hz raw / 1871 Hz shaped.
  - voiced 9.8 s (840 frames); sung RMS 0.0901; loudest 3 s 0.0995
    @51.5 s; peak 0.498; overall RMS 0.0400.
  - Shaped (formant x1.2, Ab snap, breath x0.5): median 482.0 Hz = B4;
    robust G#4–E5; centroid 1871 Hz; sung RMS 0.0840; peak 0.431.
- Why Hanami: renders cleanly; soprano feminine range matching the
  chorus topline (Ab4–Eb5); DARKER timbre than LIEE (centroid 2298 raw
  / 1871 shaped vs LIEE 3023) — fits the dark feminine song; healthy
  level (NOT broken-quiet like Miyo); a DIFFERENT bank from LIEE
  (owner's rule: Female Singer 1 must not be LIEE).
- Caveat: voiced time 9.8 s vs LIEE 11.8 s (more breaths/gaps — RMS
  is healthy, not a defect by measurement).
- Shaping (Avanna-style, `shape_female1.py`): pitch x1.0, formant x1.2,
  Ab major autotune snap (55 ms glide), breathiness x0.5. ONE formant
  stage only. Shaping works as designed (pitch holds, snap clean,
  formant darkens without muffling; ~7% RMS cost, mix-correctable).
- **License: NOT yet recorded — check before any commercial release.**

## REJECTED: Miyo v110 (do NOT pick on this evidence)

- Bank: Miyo DS v110. Release `miyo-diffsinger-v110-20261115` on
  mhvnsnt/dream-girl (asset id 749959952). Zip 628,081,720 B, sha256
  `f20358b4c67f2bdb7de95d6c3fc5e761904ff1d3c8503d6b58ded86435f90c90`
  (verified against the Release). Extracted to `banks/miyo/` (57 members,
  681 MB): dsconfig.yaml + dsacoustic/acoustic.onnx + languages.json +
  miyo.emb + dsdur/dsdict-en.yaml (+de/es/fr/it/ja/ko) + dspitch/.
- Test-rendered (S05, literal mode, ~92 s) — the render "succeeded"
  but the output is broken-quiet: sung-window RMS 0.0028 (LIEE 0.1000,
  36x quieter), peak 0.030 (LIEE 0.492), only 3 voiced YIN frames,
  non-periodic/noise-like, +31 dB gain does NOT fix it.
  Full note: MIYO-TEST-FINDINGS.md (in the Release, second asset).
- Likely cause: missing `languages` conditioning / flat variance in
  literal mode. (Miyo HAS dsacoustic/languages.json — the literal-mode
  failure was the pipeline never supplying the `languages` input, not
  a missing file.) A pipeline patch to feed languages + build a Miyo
  EN dsdict is a fallback ONLY if Hanami had failed; do NOT start it
  unprompted.
- License: free personal use; commercial use needs a purchased license
  — flag before any commercial release.

## BASELINE: LIEE (Male Singer 1, for comparison only)

- Bank: LIEE MM 2.8 (the theme song's voice). S05 baseline
  (predecessor, 2026-11-15 ~05:09 UTC): median f0 509.8 Hz = C5;
  robust range G#4 (422 Hz) – E5 (663 Hz); middle 50% A#4–D5;
  octave split 0% / 56.9% / 43.1%; median spectral centroid 3023 Hz;
  voiced 11.8 s (1020 frames); sung RMS 0.1000; loudest 3 s 0.1203
  @57.5 s; peak 0.492; overall RMS 0.0444.
- LIEE is Male Singer 1 (the owner's ear rules: the theme voice IS
  the male voice even though the bank is labelled female). It is NOT
  Female Singer 1 and must never be pointed at as female.

## Removed banks (disk, quota wall — re-downloadable)

- TIGER v106 (gecs lane's candidate): `banks/tiger/` deleted
  2026-11-15 ~07:05 UTC (569 MB, losing candidate). Fully documented
  in the gecs lane's BANKS.md; re-downloadable from
  https://github.com/spicytigermeat/tiger_diffsinger/releases/download/v106/TIGER_DS_v106_PACK.zip
- Miyo zip + Hanami zip (the .zip files in `banks/`): deleted
  2026-11-15 ~08:40 UTC to lift the quota wall (1,164,068,516 B
  freed). The EXTRACTED banks were kept. Pristine copies: Miyo zip
  on Release `miyo-diffsinger-v110-20261115` (sha256-verified);
  Hanami zip on the public GitHub release (size-verified).
