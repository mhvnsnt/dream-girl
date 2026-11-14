# Release manifest — anime-rig-kit-20261114 (mhvnsnt/dream-girl)

Status: **NOT YET CREATED** (2026-11-14 ~13:35 CT). Create it after the proofs
finish, while the owner is active (GitHub uploads need egress approvals):

```bash
cd ~/workspace/_anime-rig-pullin-20261114/release-staging
gh release create anime-rig-kit-20261114 \
  cat5-spine2d-20261114.zip cat6-andy-stack-20261114.zip \
  ../downloads/cat4-character-creation/mpfb2/makehuman_system_assets_cc0.zip \
  ../downloads/cat1-2d-rig/rhubarb-lip-sync/Rhubarb-Lip-Sync-1.14.0-Linux.zip \
  --repo mhvnsnt/dream-girl \
  --title "Anime Rig Kit — oversize assets (2026-11-14)" \
  --notes "Oversize assets for tools/anime-rig-kit (branch tools/anime-rig-pullin).
  Run tools/anime-rig-kit/download_oversize.sh to fetch + verify + unpack.
  See PULLIN-CATALOG.md §8 for the full staging manifest."
```

## Assets (4 files, ~1.26 GB total)

| File | Bytes | SHA-256 | Unpacks to (in the kit) |
|---|---|---|---|
| cat5-spine2d-20261114.zip | 641,837,636 | `7f51c1bfb90ca8fbfadbdebab2b4b8f04ecbd83cf9ab9cdb2461f3cbb77503cf` | `cat5-spine2d/` (8,914 files, no .git) |
| cat6-andy-stack-20261114.zip | 251,203,484 | `32287a0726228bea6e40c1dde633c4724e270d8f8eb043dde64610a4c9c98edc` | `cat6-andy-stack/` (5,505 files, no .git) |
| makehuman_system_assets_cc0.zip | 280,737,770 | `b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107` | `cat4-character-creation/mpfb2/` |
| Rhubarb-Lip-Sync-1.14.0-Linux.zip | 87,225,003 | `a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667` | `cat1-2d-rig/rhubarb-lip-sync/` |

Local staging copies: `release-staging/` in this lane's workdir
(`cat5-spine2d-20261114.zip`, `cat6-andy-stack-20261114.zip`, `SHA256SUMS`,
`download_oversize.sh`, this file). The MPFB + Rhubarb zips are uploaded
straight from `downloads/` (no local staging copy needed).

## What is NOT in the Release (already in git, branch tools/anime-rig-pullin)

All add-on zips under ~2 MB, VRM samples (10–18 MB each), proof scripts +
renders + .blend files, TOOL-NOTES.md files, PULLIN-CATALOG.md. The extracted
`proofs/mpfb-assets/` (286 MB) and `proofs/rhubarb-cli/` (159 MB) dirs are
superseded by the zips above — do not upload the extracted dirs.
