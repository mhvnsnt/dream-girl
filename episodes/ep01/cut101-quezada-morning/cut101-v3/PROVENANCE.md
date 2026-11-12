# PROVENANCE — CUT 101 v3

## Honesty labels

- **3D_TOON_UNDERDRAWING** — Quezada's body is a poseable 3D toon proxy
  (segmented capsules, official-sheet colors) posed per exposure and
  rendered as a new drawing (cel emission + official face / graphic cards).
- **OFFICIAL_SHEET_IDENTITY** — Face (front study), shirt graphic, pointing
  hand, and resolved Stand art are cropped from the owner's restored
  design sheet. No AI-generated face.
- **SYNTHESIZED_STAND-IN (body / wardrobe mesh)** — The 3D body is not yet
  a finished on-model costume (platform boots, strap density, lettered
  hands, seam-free anatomy). It is a motion proxy wearing official
  identity cards. Do not call the body final show art.
- **V2 drawn method, first official redo of CUT 101** after v1/v2 were
  filed as V1 still-style (`episodes/ep01/_v1-stills-library/`).
- **NOT AI_PLATE** — room plates are the library v2 paintings
  (`production/backgrounds/ep01/quezada-room-morning/*-v2.png`).
- **MISSING_CLIP** — `VOX-QUEZADA` ("…you're early.") is still missing.
- SFX: inherited from v1/v2 (Kenney CC0 cloth; synthesized room tone /
  shimmer = **SYNTHESIZED_STAND-IN**). See `sfx/PROVENANCE-SFX.md`.

## Methods considered and not used

- AI inbetweeners (ToonCrafter, AnimeInbet, EISAI, RIFE-anime) and
  pose-guided diffusion on the locked face were **not used** — they
  conflict with `docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md`.
- Tammy's 3D rig (PR #9 / `rig/tammy-3d-anime`) is the pattern for
  3D-that-looks-2D; there is no Quezada 3D rig in the repo yet, so this
  cut uses a cut-specific toon proxy.

## Rebuild

```bash
python3 tools/cuts/build_cut.py cut101-v3
```

SHA256 of `dreamgirl_ep01_cut101_v3.mp4`: `1d5098b05cfd9034de191cd8954d8c92c5110622312b3d47ca70c3f10ac596c9`
