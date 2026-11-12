# Studio DCC binaries (in-repo restore)

Pinned tools used to build Dream Girl cuts. The archives themselves are
**not** committed to git (too large). They live on the GitHub release
`toolchain-dcc-v1` of `mhvnsnt/dream-girl`, so the show can restore the
exact builds even if blender.org / kde.org / a third-party tag moves.

| Tool | Version | File | Official URL |
|---|---|---|---|
| Blender | 5.2.0 LTS (commit `fbe6228777e7`, 2026-07-14) | `blender-5.2.0-linux-x64.tar.xz` | https://download.blender.org/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz |
| Tahoma2D | 1.6.3 | `Tahoma2D-linux-clang.tar.gz` | https://github.com/tahoma2d/tahoma2d/releases/download/v1.6.3/Tahoma2D-linux-clang.tar.gz |
| Krita | 6.0.4 | `krita-6.0.4-x86_64.AppImage` | https://download.kde.org/stable/krita/6.0.4/krita-6.0.4-x86_64.AppImage |
| Rhubarb | 1.14.0 | `Rhubarb-Lip-Sync-1.14.0-Linux.zip` | https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip |

Sizes and sha256 are in [`MANIFEST`](MANIFEST). Official Blender digest:
https://download.blender.org/release/Blender5.2/blender-5.2.0.sha256
(`96f6c181a30f4950607839dc84d42a354b250d8a0231b098b59b7bc69c351c48`).

These files are all under 2 GB, so they are stored as whole files, not
split parts. If a future pin exceeds GitHub's 2 GB asset cap, split it
the same way `models/REASSEMBLE.sh` splits MiniMax weights, and add the
parts to this MANIFEST.

## Restore

```bash
# from repo root, after gh is authenticated against mhvnsnt/dream-girl
./toolchain/REASSEMBLE.sh --download --install
./setup_toolchain.sh
```

`REASSEMBLE.sh` tries the GitHub release first, then the official URL,
and refuses to install on a sha256 mismatch. `./setup_toolchain.sh`
still discovers a box install at
`/workspace/dcc/blender-5.2.0-linux-x64/blender` first (the install of
record on this machine) and only needs `--download-dcc` when a tool is
missing.

## Toon Boom Harmony 27.1 Premium (separate release)

Harmony is pinned on its own release, `toolchain-harmony-27.1-v1`, as two
split parts (`split -b 900M`) plus `SHA256SUMS`. Scripts and checksums live
in `toolchain/harmony/`; the full procedure is
`docs/production/HARMONY-LINUX.md`.

```bash
toolchain/harmony/fetch_harmony.sh
sudo toolchain/harmony/install_harmony_linux.sh --low-disk
toolchain/harmony/harmony_doctor.sh --start-fnp
```
