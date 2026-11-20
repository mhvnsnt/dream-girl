# OpenToonz non-flatpak re-check + ZBrush note — sweep 2026-11-20

## OpenToonz — non-flatpak Linux build re-check (2026-11-20)
- Version in stack docs: **1.8.0** (docs-only, cape-jones PR #165).
- Re-check result: the official v1.8.0 release on
  https://github.com/opentoonz/opentoonz ships **only two assets**:
  `OpenToonz.pkg` (macOS, 110,493,957 B) and `OpenToonzSetup.exe`
  (Windows, 59,788,942 B). **There is NO Linux build in the official
  release.** No AppImage, no portable tarball, no .deb/.rpm.
- The flatpak route remains blocked on this VM (`/dev/fuse` missing —
  recorded in the prior catalog). Building from source was not
  attempted in this sweep (out of scope for a pull-in lane; a build
  lane could do it, but the prior catalog already covers OpenToonz
  docs-only and Tahoma2D 1.6.3 — the OpenToonz fork — is already
  verified in the stack and carries the role on Linux).
- Verdict: **no new pull; Tahoma2D carries the OpenToonz role.**
  OpenToonz itself stays docs-only. Its lineage note stands: OpenToonz
  IS the Toonz decomp/open-sourcing (Dwango, 2016, BSD licence) — the
  one real paid-tool lineage in the stack (see `../decomp-recomp/`).

## ZBrush equivalent (item 8)
- **Blender sculpt already covers it — one line, as briefed.**
  Blender (4.0.2/4.5.3/5.2.3, verified Oct 31) ships a full sculpt
  mode (multires, dyntopo, sculpt brushes) that is the free ZBrush
  cover for this production. No separate ZBrush equivalent was pulled
  or needed. No duplication.
