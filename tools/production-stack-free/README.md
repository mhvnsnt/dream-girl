# Production Stack — Free Kit

Owner order 2026-11-14: for every non-free production tool, find the FREE equivalent, wire it up, and get everything else the show needs at production / industry-standard level — for real. No purchase list, no card, ever.

Read [FREE-EQUIVALENTS-CATALOG.md](FREE-EQUIVALENTS-CATALOG.md) first — it is the full record: the inventory of every non-free/blocked/time-sensitive item, the 8 Blender proofs (all PASS), the free equivalent for every paid record-only item, the browser-gated + GPU-machine items with exact requirements, and the accounts that need the owner's go-ahead (none created).

## What is in this kit

- `FREE-EQUIVALENTS-CATALOG.md` — the catalog (inventory, proofs, equivalents, blockers).
- `enso-cleanroom-library.blend` + `enso-cleanroom-library-README.md` — 10 ORIGINAL node groups (CelBands, LightSelect, FaceShadow, HairShadow, HairHighlight, Hatching, Halftone, InkBleed, ScreenRim, StylizedHighlight) + inverted-hull outline, built from the published Ensō node concepts only. Append the groups into any Blender 5.2.4 file (File → Append → NodeTree). Proof: `proofs/renders/a8-enso-proof.png`.
- `proofs/` — the 8 proof scripts (`proof_a1_retarget.py` … `proof_a8_enso_library.py` + `wa_common.py` + `install_helper.py`), `proofs/renders/` (own-eyes PNGs), `proofs/blends/` (the .blend files each proof saved).
- `charmorph-antonia.zip` (28.6 MB, CC-BY) — Antonia base for CharMorph, fallback to Vitruvian.
- `worker-b/` — the nijigenerate smoke-test record (CHECKPOINT-B.md + 19 screenshots + xdrive.py). Launch proven; a real cut-piece import is NOT yet proven (see catalog §7).
- `download_oversize.sh` — fetches the oversize asset from the Release and verifies size + SHA-256.

## Oversize asset (on Release `production-stack-free-20261114`)

- `charmorph-vitruvian.zip` (1,122,993,038 B, SHA-256 `ac855071d57270318fa35367772af28d7125b3ed26f7eb1b4059ba840e4fa9ca`) — Vitruvian v1.6.1 CC0 base for CharMorph (the A3 proof). Run `./download_oversize.sh` to fetch + verify it.

## Not duplicated here (already on Release `anime-rig-kit-20261114`)

MPFB CC0 assets pack (281 MB), Rhubarb CLI (87 MB), cat5-spine2d (642 MB), cat6-andy-stack (251 MB). See the anime-rig kit's `download_oversize.sh`.

## NO MERGE

This branch is staged for the owner's call. Nothing here is merged to main.
