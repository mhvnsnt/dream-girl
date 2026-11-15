# CUT 111 — GATE REPORT, ROUND 1 (P-032, Ozzie, The Poster Moves)

**Verdict: GATE PASS — Tier V2-fixed (honest).**
**Measured: 250 unique drawings / 20.0s = 12.50 unique/sec. 480f, 20.000s, 1920x1080, 24fps.**
Tier before: V2. Tier after: V2-fixed. NOT V3 — the 42 drawings/sec floor and VOX-OZZIE (no voice ref exists; rustle stand-in stays) still block V3; both are owner calls.
Weakest phase: SOUND (VOX-OZZIE missing — no voice reference exists; line "oh, you lookin' at me now? …good. look." NOT in audio).
Owner approval: NOT YET (he judges by his eye; this cut is staged, not delivered).
Round: 1 (Quality Loop Run 116 gaps; resume #3, second attempt — this lane completed the assembly the first resume #3 never started). NO MERGE, no PR.

## Files (built in /var/tmp/cut111-r1/ — quota-wall route switch; workspace writes unreliable)
- `cut111-ozzie-poster-silent.mp4` — 17,125,884 B, sha256 cef53433ab90917d692de8b9fa7dc78af9a8fd0b30aa445bbf2164bf37c2f5ba
- `cut111-ozzie-poster-sfx.mp4` — 17,157,132 B, sha256 9ad1d1c922866b9da780a7fd9fa83f7bea6d85dfaf7121be988a5614bd1fb224
- `rustle-f193-216.wav` — reused v1 wav, byte-identical (sha256 b4f17f01b0e8538218db36342f0346f92945e4f08a0fba1f5eb092121b316d8b)
- Both: 480f, 20.000s, 1920x1080, 24fps, H.264 + (AAC 48kHz stereo on SFX only).
- v1 SUPERSEDED: silent d1cbccb65a4ec177314eefc20a6bea646e127d8d9fd1850ecef00c7a3fb17d47, sfx 8de27fc8e5852d01b0799bf76c7e6fb19cb2152b82e0469fe7652927bd70e88f.
- `*_silent.mp4` is gitignored — staged SFX mp4 only (same path as v1: `dreamgirl_ep01_cut111_v1.mp4`); silent copy lives at the staged path on disk, not in git.

## Round 1 fixes landed (all validated on disk before this assembly)
1. Poster re-slot: wrong poster (spiky wild rainbow hair, hat detached/floating below chin, no tee, pseudo-text) corrected in ALL of B2/B3/B4/C1/C2 + K3-r2 key = 59 drawings, f219–f312. Poster now matches A/B everywhere: hat ON head, long straight rainbow hair, Ghostface tee, front face, no text.
2. f289 pseudo-text cleaned as part of the C re-slot (own-eyes: no text on f289 poster).
3. D7 reframe settle: v1 D7 f459–f467 (sliver) + no-lamp D7-r2 half-poster f469/f471/f473 + full-poster f475/f477/f479. End frame f479 = two faces, poster FULLY in frame. Lamp removed (no-lamp edit, gated).
4. White-strip fix: 12px trim on all four sides of every PNG cell at assembly (max band was 10px). Own-eyes: no white strip on f400 left edge.
5. KEEP (no regression): 12.50 unique/sec, C beat on ones (f289–312), flash pass, walk/notice/snap/grin beats, likeness lock (deep-brown skin, durag, piercings, chain, black tee, cargo pants — skin never lightened), f215–216 eye-shift hold, D profile poster (front→profile turn is the beat, not a defect).

## Diff / flash (diff_check.py, full output in DIFF-REPORT.md)
- Frames 480, pairs 479. Boundary diff %: mean 4.40, median 3.00, p95 16.89, max 33.27.
- Luminance delta %: mean 1.00, max 25.90.
- Pairs >20%: 17 — all at drawing/beat boundaries (reframing jumps + deliberate hard cuts). Pairs >10%: 60.
- Drawing-boundary pairs (249): mean 8.45%, max 33.27% at f289.
- f193 K2 notice-start: 33.02% (lum 22.74%). f289 K3 snap-start: 33.27% (lum 16.19%) — hard cut KEPT exactly as v1. f313 K4 grin-start: 27.28% (lum 8.84%).
- f215→f216 eye-shift hold: 0.00% / 0.00%. f387 D4 hold: 0.00% / 0.00%.
- TRUE A-B-A strobe triples: NONE. Flash check: PASS.

## Audio (per-second RMS, sfx mp4 vs source wav — identical)
- Rustle exactly sec 8–9: RMS 0.0233 (−32.6 dBFS); tail sec 9–10: RMS 0.0031; silence all other seconds. Matches source wav per-second RMS exactly (wav sec 8: 0.0238, sec 9: 0.0031 — mux rounding only).
- Overall: mean volume −38.5 dB, max volume −8.3 dB. Placement f193–216 = 8.04–9.0s as specified.

## Own-eyes frame inspection (frames extracted from the R1 silent mp4)
- f193: good poster (hat on, straight rainbow hair, Ghostface tee); Ozzie looking up at it; doorway coherent.
- f215 / f217: eye-shift beat present — eyes move between the two frames; hold f215–f216 measured 0.00%. Poster correct in both.
- f289: snap-start money shot; poster CORRECT (hat on, straight rainbow hair, Ghostface tee, no text); Ozzie wide-eyed shock; skin deep-brown, durag, piercings, chain.
- f313: grin-start; D profile poster (profile turn = the beat); Ozzie big grin facing the poster.
- f400: two-faces money shot, Ozzie profile smiling at profile poster; no white strip at left edge.
- f479: END FRAME — poster FULLY in frame (full profile poster, hat on, rainbow hair), two faces facing each other; D7 settle plan worked.

## Disclosures / notes
- f475 expression step-back (smile → big grin renewing on the reveal) is as settled in the checkpoint; reads as the grin renewing, not a defect.
- Hold labeling: framemap.py says holds f215/f385, FRAME-MAP.md says f217/f387 — same holds described from different sides (drawing start vs frame where the next drawing appears). Not a defect.
- Render route: 140/250 unique frames reused from the workdir (verified 140/140 valid, 1920x1080); missing u140–u249 rendered to /var/tmp/cut111-r1/frames_unique/ (110 frames). /var/tmp + /tmp are RAM-backed tmpfs — a VM restart wipes the 110 new frames and both mp4s; the workdir's 140 frames and all R1 sources (cells-r1, grids-r1, framemap.py, timesheet.csv) survive on disk. Resume from this report + the workdir checkpoint.
- R1 work files (framemap.py, timesheet.csv, cells-r1, grids-r1) live in the workdir `~/workspace/_cut111-round1-20261115/r1-cut/`; framemap.py + timesheet.csv staged alongside the mp4 so the branch reproduces it. cells-r1/grids-r1 remain workdir-only (see addendum).
