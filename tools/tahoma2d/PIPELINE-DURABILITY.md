# DURABILITY REPORT — Dream Girl wired tools (Lane D)
Date: 2026-11-12 ~23:25 CT | Lane D: durability/release
Repo: mhvnsnt/dream-girl (private). Branch for script work: `tools/tahoma2d`.
No binaries downloaded, nothing written to ~/workspace, no merge, no PR.
(Note: the pre-restart /tmp checkpoint was lost in the VM restart; this dir was
recreated by Lane B this session. Disk: `df` shows 29G free on /home/hatch —
quota wall per the brief, taken as given, not tested by writing to ~/workspace.)

## HEADLINE FINDING — Tahoma2D was ALREADY durable before this lane
The task brief ordered a NEW release `tahoma2d-1.6.3` — but a prior lane had
already uploaded the exact Tahoma2D 1.6.3 tarball to our repo on 2026-11-11
(release `toolchain-dcc-v1`, same sha256 as the brief). Creating a duplicate
release would waste store and confuse the restore path, so NO new release was
created and NO binary was re-uploaded. The real gap was the INSTALL SCRIPT:
`tools/tahoma2d/install-tahoma2d.sh` still downloaded from UPSTREAM tahoma2d.
That is fixed in this lane (see §2).

## 1. RELEASES AUDITED (read-only `gh release list/view`, API asset lists)

### mhvnsnt/dream-girl — `toolchain-dcc-v1` (published 2026-11-11T21:41:20Z)
URL: https://github.com/mhvnsnt/dream-girl/releases/tag/toolchain-dcc-v1
"Studio DCC binaries (Blender 5.2.0, Krita 6.0.4, Tahoma2D 1.6.3, Rhubarb 1.14.0)"
All four archives under 2 GB, stored whole (no split). sha256 per release notes
+ `toolchain/MANIFEST` in repo:

| Asset | Size (B) | sha256 |
|---|---|---|
| `Tahoma2D-linux-clang.tar.gz` | 328,382,822 | `6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561` |
| `blender-5.2.0-linux-x64.tar.xz` | 384,441,228 | `96f6c181a30f4950607839dc84d42a354b250d8a0231b098b59b7bc69c351c48` |
| `krita-6.0.4-x86_64.AppImage` | 385,731,064 | `4ec9a45892308134b0ff5410f30aa9e68ae58d0dae5fb122666cfd27dfd6de9f` |
| `Rhubarb-Lip-Sync-1.14.0-Linux.zip` | 87,225,003 | `a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667` |
| `MANIFEST` | 1,697 | (in-release manifest) |
| `README.md` | 1,939 | (in-release readme) |

Upstream URLs (for reference only, recorded in release notes + `toolchain/MANIFEST`):
Tahoma2D https://github.com/tahoma2d/tahoma2d/releases/download/v1.6.3/Tahoma2D-linux-clang.tar.gz ·
Blender https://download.blender.org/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz ·
Krita https://download.kde.org/stable/krita/6.0.4/krita-6.0.4-x86_64.AppImage ·
Rhubarb https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip

Restore path ALREADY in repo on main (verified by API read):
`toolchain/REASSEMBLE.sh --download --install` pulls from THIS release first
(`gh release download`), falls back to upstream only if the asset is missing,
sha256-verifies every file against `toolchain/MANIFEST`. Root
`setup_toolchain.sh --download-dcc` delegates to it. No change needed there.

### mhvnsnt/dream-girl — `toolchain-harmony-27.1-v1` (published 2026-11-11T23:07:04Z)
URL: https://github.com/mhvnsnt/dream-girl/releases/tag/toolchain-harmony-27.1-v1
Toon Boom Harmony 27.1 Premium Linux, build 27.1.0.25756 (owner's trial download).

| Asset | Size (B) | sha256 |
|---|---|---|
| `HAR271-PRM-lnx-25756.tgz.part00` | 943,718,400 | `ca3e960658e98051f60b23f14d84c4015710646077f2846daff56db1908f64c0` |
| `HAR271-PRM-lnx-25756.tgz.part01` | 101,014,912 | `3989c6242caa550b8defe5654c7b00821fb86239c40a921399c9265b1efd253c` |
| `SHA256SUMS` | — | (in-release checksums) |

Whole file: `HAR271-PRM-lnx-25756.tgz`, 1,044,733,312 B,
sha256 `d866381f76594c5664f625e5b5bb330aadceec47a8c74438b35fc1797960cb33`.
Parts made with `split -b 900M -d -a 2`. Restore: `toolchain/harmony/fetch_harmony.sh`.
Note: a licence (trial activation or purchased seat) is still required to RUN it.

### mhvnsnt/western-heart — `tools-archive-2026-10-31` (published 2026-10-31T17:33:58Z)
URL: https://github.com/mhvnsnt/western-heart/releases/tag/tools-archive-2026-10-31
Full snapshot of `/home/hatch/workspace/tools` as of 2026-10-31: 31,294,823,506 B,
251,892 files, 29 hash-verified pieces, pull-back tested (chunk-020 re-downloaded
+ hash-matched 2026-11-01). Manifests downloaded (small files only) and audited
in full: MANIFEST-tools.md (5,903 B) + MANIFEST-tools.json (21,149,267 B, 251,892
file paths checked). Per-tool findings:

| Tool | In archive? | Evidence (manifest paths / chunks) |
|---|---|---|
| Tahoma2D 1.6.3 | YES | `tahoma2d/Tahoma2D-1.6.3-linux-clang.tar.gz` + extracted install (2,082 files), chunk-017/018 |
| Natron 2.5.0 | YES (extracted form) | `natron/Natron-2.5.0-Linux-x86_64-no-installer/` (5,320 files), chunk-014 (+006/015/019b) |
| Godot 4.7.2 | YES | `godot/4.7.2/Godot_v4.7.2-stable_linux.x86_64`, chunk-011b; export templates as separate segs `file__godot__Godot_v4.7.2-stable_export_templates.tpz.seg00/01` (700,000,000 + 581,349,702 B) |
| Audacity 4.0.2 | YES (extracted form) | `audacity/squashfs-root/bin/audacity4portable`, chunk-000 (+001/017) |
| JPEXS ffdec 26.3.0 | YES | `jpexs-ffdec/` incl. `ffdec_26.3.0.zip`, chunk-012 |
| JDK (Temurin?) | PARTIAL — see §3 | `java/jdk-21.0.5+11-jre/`, chunk-012; Temurin branding NOT verifiable from manifest alone |
| Blender 5.2.3 | YES (different version) | `blender-5/blender-5.2.3-linux-x64.tar.xz`, chunk-005 |
| Krita 6.0.4 | YES | `krita/` (12,966 files), chunks 003/006/009/013/014/015/019b |
| Rhubarb | YES | `rhubarb/` + bundled inside `tahoma2d/Tahoma2D/rhubarb/` |
| MuseScore | NO | zero hits for muse/musescore/score binaries (only yt-dlp extractor stubs) |
| LMMS | NO | zero hits |
| Blender 5.2.4 | NO | 5.2.0 (dream-girl release) and 5.2.3 (archive) only; `5.2.4` appears only as libtiff `.so.5.2.4` inside Synfig |

Local disk state (read-only check): `~/workspace/tools/` now holds ONLY
`tahoma2d/Tahoma2D/` (999 MB, extracted install incl. bundled Rhubarb 1.13.0 —
verified: `rhubarb/rhubarb --version` → 1.13.0) + `checkpoint_audit.py`.
The Tahoma2D tarball is NOT on local disk. All other tools were archived to
`tools-archive-2026-10-31` and their local copies deleted per the owner's
storing order — restore is from the releases above, not from disk.

## 2. WHAT THIS LANE CHANGED (the one real gap)
`tools/tahoma2d/install-tahoma2d.sh` on branch `tools/tahoma2d` still pulled
from UPSTREAM. Rewritten to pull from OUR release; everything else in the
script is byte-identical to the original (extract, libOpenGL fix, project
skeleton, verify steps untouched).

- Commit: `74de7352aa63dea6a00a7f908dd273db8a9c3a8e`
- Branch: `tools/tahoma2d` (previous HEAD `67650d6d…`, prior script commit `4854a70`)
- File: `tools/tahoma2d/install-tahoma2d.sh` (5,435 → 7,302 B)
- Blob sha: `693559a797f14c62d06e97cd85328eb32e6977ad`
  (previous blob `b8c9d6e80fa090aab618fa8939753540c7182e44`)
- Message: "install-tahoma2d: pull Tahoma2D 1.6.3 from OUR release toolchain-dcc-v1 (durability lane)"
- Verification: API read-back — `gh api .../contents/tools/tahoma2d/install-tahoma2d.sh?ref=tools/tahoma2d`
  decoded sha256 `2e3a31f767dd0fee76ccc71362cb466c287337645b1975436c8916d67ab5f428`
  == local draft sha256. Branch HEAD == the new commit. `bash -n` syntax OK.
- NO merge, NO PR (per brief).

What changed in the script:
1. Source = `https://github.com/mhvnsnt/dream-girl/releases/download/toolchain-dcc-v1/Tahoma2D-linux-clang.tar.gz`
   (vars `RELEASE_TAG`/`RELEASE_REPO`/`RELEASE_URL`); sha256 pin unchanged
   (`6ca47492…`). Upstream URL kept ONLY as a comment + emergency override
   env var `TAHOMA2D_URL`.
2. Download path: `gh release download toolchain-dcc-v1 -R mhvnsnt/dream-girl`
   first (the repo is PRIVATE — plain curl to the release URL needs a token),
   then curl with `GITHUB_TOKEN` (resume loop kept). If neither auth exists it
   FAILS with instructions (`gh auth login` / export token) — never silently
   falls back to upstream, by design.
3. Header + comments updated to say the binary lives in our release.

Caveat (honest): the rewritten script was syntax-checked and API-verified but
NOT executed end-to-end in this lane — a full run downloads 328 MB + extracts,
and the brief forbids downloading binaries. Next lane can prove it with one run
on a machine with disk headroom (expected: `gh release download` fetches the
asset, sha256 matches, `tcomposer -version` prints).

## 3. DURABILITY VERDICT PER TOOL

DURABLE NOW (in OUR releases, restorable without upstream):
- Tahoma2D 1.6.3 — dream-girl `toolchain-dcc-v1` (whole asset) + western-heart archive (tarball + install) + install script now points at our release. ✔
- Blender 5.2.0 — dream-girl `toolchain-dcc-v1`. (Install of record per `setup_toolchain.sh`; 5.2.3 also in archive, 4.0.2 + 4.5.3 too.)
- Krita 6.0.4 — dream-girl `toolchain-dcc-v1` + archive.
- Rhubarb 1.14.0 — dream-girl `toolchain-dcc-v1` (standalone zip); 1.13.0 bundled in Tahoma2D install + archive.
- Natron 2.5.0 — western-heart `tools-archive-2026-10-31` (extracted install, chunks 014/006/015/019b). No single-asset release; restore = pull chunks + extract. No per-tool install script pointing at it yet.
- Godot 4.7.2 — archive (binary chunk-011b + export-template segs). No single-asset release; no per-tool install script pointing at it yet.
- Audacity 4.0.2 — archive (extracted AppImage root, chunks 000/001/017). No single-asset release.
- JPEXS ffdec 26.3.0 — archive (incl. original `ffdec_26.3.0.zip`, chunk-012).
- Toon Boom Harmony 27.1 — dream-girl `toolchain-harmony-27.1-v1` (split parts + SHA256SUMS + fetch script). Licence still needed to run.
- ToonCrafter checkpoint — archive segs (not a Dream Girl pipeline tool; listed only because it shares the store).

STILL GAPS (not in any release, not on local disk — recorded, NOT claimed stored):
- MuseScore 4.7.7 — NOWHERE stored. Upstream (verified live via GitHub API
  2026-11-12): tag `v4.7.7`, Linux asset
  `MuseScore-Studio-4.7.7.261109195-x86_64.AppImage`, 192,743,928 B.
  URL: https://github.com/musescore/MuseScore/releases/download/v4.7.7/MuseScore-Studio-4.7.7.261109195-x86_64.AppImage
  sha256: UNKNOWN (upstream publishes `checksums.sha256.txt` on the same
  release — fetch that 896 B file, not the binary, to pin it). Published
  2026-11-12 (today). Needs a pull + upload to a dream-girl release when disk
  allows; NOT downloaded in this lane (disk quota brief).
- LMMS 1.2.2 — NOWHERE stored. Upstream (verified live via GitHub API
  2026-11-12): tag `v1.2.2`, Linux asset `lmms-1.2.2-linux-x86_64.AppImage`,
  96,362,536 B.
  URL: https://github.com/LMMS/lmms/releases/download/v1.2.2/lmms-1.2.2-linux-x86_64.AppImage
  sha256: UNKNOWN (no checksums asset on that release). Same pull + upload
  needed when disk allows.
- Temurin JDK — UNCERTAIN, not claimed. Archive holds `java/jdk-21.0.5+11-jre/`
  (chunk-012); nothing in the manifest proves the Temurin vendor/branding.
  Needs a `release`-file read on a restored copy before anyone calls it Temurin.
- Blender 5.2.4 — version from the brief does not exist in any store checked
  (5.2.0 is the install of record in our release; 5.2.3 in the archive). If
  5.2.4 was a real local install, it is unaccounted for — confirm whether the
  brief's version was a typo or a lost install.

## 4. FOLLOW-UPS (not done in this lane — recorded, not claimed)
- `tools/setup_toolchain.sh` (main) still tries FRESH UPSTREAM downloads first
  for tahoma2d/krita/rhubarb/natron/synfig/godot, falling back to archive
  chunks second. It is durable via the fallback, but it is NOT our-release-first.
  A follow-up lane should re-order it to try `toolchain-dcc-v1` (+ archive)
  before upstream, mirroring this lane's install-tahoma2d.sh change. Left
  untouched here: it is a large multi-tool script on main, and an untested
  rewrite would be riskier than the single-script fix that was the brief's
  priority.
- Natron / Godot / Audacity / ffdec have no per-tool single-asset release under
  dream-girl and no install script pointing at a store — they live only inside
  the 31 GB western-heart archive chunks. If the owner wants them first-class
  like Tahoma2D, the follow-up is: extract each from its chunks and upload as
  whole assets to a dream-girl release (all are < 2 GB as single files except
  possibly the Godot export templates at 1.28 GB — still under the limit).
- MuseScore 4.7.7 + LMMS 1.2.2 need a pull-then-upload run when disk allows
  (see §3 for exact upstream URLs, sizes, and how to pin sha256).
- No credentials/secrets were put in the repo. No binaries were downloaded.
  No ~/workspace writes were made (draft script + this report live in /tmp).

## 5. FILE INDEX (this lane)
- Report: `/tmp/_tahoma2d-pipeline-20261112/DURABILITY.md` (this file)
- Draft of rewritten script: `/tmp/_tahoma2d-pipeline-20261112/install-tahoma2d.sh`
  (sha256 `2e3a31f767dd0fee76ccc71362cb466c287337645b1975436c8916d67ab5f428`)
- Manifests audited: `/tmp/_tahoma2d-pipeline-20261112/MANIFEST-tools.md`,
  `MANIFEST-tools.json` (downloaded from western-heart release, small files)
- Checkpoint entry: `/tmp/_tahoma2d-pipeline-20261112/CHECKPOINT.md` (Lane D section)
