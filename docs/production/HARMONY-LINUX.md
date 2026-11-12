# Toon Boom Harmony 27.1 Premium on Linux — the required path

**Every agent (Muse included) installs, checks and launches Harmony this way.
Do not re-download it from Toon Boom, do not say "Harmony doesn't run on
Linux" (it does: Toon Boom ships a native Linux build), and do not skip the
doctor.**

## Repo policy (owner, 2026-11-11)

`mhvnsnt/dream-girl` stays **private permanently**. It is the full
production stack: proprietary software (this Harmony installer included),
full source stacks, and work files live here on purpose. Only the finished
show is published. Never make this repo, its releases, or forks public.

Harmony is proprietary Toon Boom software. The installer stored here is the
owner's own download from their Toon Boom account (14-day trial started
2026-11-11). Running it still needs a valid Toon Boom license on each
machine (trial or paid seat); storing the installer does not license it.

## What is stored and where

| Item | Value |
|---|---|
| Release | [`toolchain-harmony-27.1-v1`](https://github.com/mhvnsnt/dream-girl/releases/tag/toolchain-harmony-27.1-v1) on this repo |
| Product | Harmony 27.1 Premium, build 27.1.0.25756 (2026-10-19), Linux x86_64 |
| Whole file | `HAR271-PRM-lnx-25756.tgz`, 1,044,733,312 B, sha256 `d866381f76594c5664f625e5b5bb330aadceec47a8c74438b35fc1797960cb33` |
| Parts | `.part00` (943,718,400 B) + `.part01` (101,014,912 B), `split -b 900M -d -a 2` |
| Checksums | `toolchain/harmony/SHA256SUMS` (also uploaded as a release asset) |
| Install dir | `/usr/local/ToonBoomAnimation/harmonyPremium_27.1` (binaries in `lnx86_64/bin`) |
| PATH | `/etc/profile.d/ToonBoom-Harmony.sh` (written by Toon Boom's installer) |

## One-command install (fresh box)

```bash
# 1. restore the installer from the release (gh must be logged in)
toolchain/harmony/fetch_harmony.sh            # -> /var/tmp/harmony-dist/HAR271-PRM-lnx-25756.tgz, sha256 verified
# 2. deps + extract + Toon Boom's ./install -standalone
sudo toolchain/harmony/install_harmony_linux.sh --low-disk [--accept-eula]
# 3. prove it
toolchain/harmony/harmony_doctor.sh --start-fnp
```

or `./setup_toolchain.sh --harmony` (set `HARMONY_ACCEPT_EULA=1` only if the
owner has agreed to the EULA). `install_harmony_linux.sh` fetches by itself
if `--tgz` isn't given.

### What `install_harmony_linux.sh` does (and why)

It follows Toon Boom's official docs:
[Installing Harmony on GNU/Linux](https://docs.toonboom.com/help/harmony-27/installation/installation/basic/linux/install-on-linux.html)
and [Installing Harmony Dependencies](https://docs.toonboom.com/help/harmony-27/premium/installation/basic/linux/install-dependencies-linux.html).

1. **Dependencies.** On Rocky/CentOS 9 it installs Toon Boom's exact list
   with dnf. On Debian/Ubuntu it maps them:

   | Toon Boom (RHEL 9) | Debian 13 |
   |---|---|
   | libX11 libXext libXrandr libSM libXi | libx11-6 libxext6 libxrandr2 libsm6 libxi6 |
   | alsa-lib | libasound2t64 |
   | fontconfig libjpeg libpng | fontconfig libjpeg62-turbo libpng16-16t64 |
   | libxkbcommon libxkbcommon-x11 | libxkbcommon0 libxkbcommon-x11-0 |
   | libglvnd-opengl, mesa-libGLU | libopengl0 libgl1, libglu1-mesa |
   | sdl12-compat | libsdl1.2debian (sdl12-compat build) |
   | pcre2-utf16 | libpcre2-16-0 |
   | xcb-util-keysyms/renderutil/image/wm | libxcb-keysyms1 libxcb-render-util0 libxcb-image0 libxcb-icccm4 |
   | newt (whiptail) | whiptail |
   | (not in docs) less, file, fuse, fuse-libs | less, file, libfuse2t64, fuse3 |

   `less` is needed because the installer pages the EULA through it even with
   `-nodialog`; `file` and libfuse 2 are needed by FlexNet (see below).
   If `apt-get` can't reach the mirror (this box's egress proxy returns 500 to
   apt but not to curl), the script falls back to `toolchain/harmony/debfetch.sh`,
   which downloads the same Debian packages with curl and verifies them the
   way apt does: InRelease signature (sqv/gpgv against the Debian archive
   keyrings) -> Packages.xz sha256 -> .deb sha256. Then `dpkg -i`.
2. **Compat libraries Debian 13 doesn't ship.** Harmony 27.1 is built
   against Rocky 9 and needs `libicu*.so.67` and `libtiff.so.5`. The script
   takes `libicu67`, `libtiff5`, `libwebp6` from the **signed Debian 11
   archive** (same verification), unpacks them into
   `/usr/local/lib/toonboom-compat` and registers that in
   `/etc/ld.so.conf.d/toonboom-compat.conf`. The sonames are distinct, so
   nothing else on the system changes.
3. **Extract + run Toon Boom's installer:**
   `./install -standalone -a -e -t /usr/local/ToonBoomAnimation/harmonyPremium_27.1 -nodialog -y`
   (`-de` with `--desktop` for menu shortcuts / `.xstage` association).
4. **EULA — honest handling.** Toon Boom's docs: *"Even if you install
   Harmony non-interactively, you must still interactively review and agree
   to the license agreement on each installation."* `-y` does not cover it.
   Without `--accept-eula` the script hands the prompt to your terminal and
   you type YES yourself. `--accept-eula` types YES for you and must only be
   used when the license holder (the owner) has read
   `tba/etc/license_agreement_en.txt` (also at
   https://www.toonboom.com/end-user-license-agreement/) and agreed. The
   2026-11-11 install on the studio box was run with `--accept-eula` on the
   owner's instruction to install Harmony.
5. **`--low-disk`.** The vendor script copies the 2.7 GB tree. With
   `--low-disk`, a PATH shim turns only that one `cp -R tba/*` into
   `cp -l -P` (hardlinks, same filesystem), then the extract dir is deleted,
   so the install is the only copy on disk. Ownership is reset to root.
6. **Post-install fixes** (all logged):
   - `lnx86_64/lib/libcrypt.so.2` -> system `libcrypt.so.1`. The
     `libToonBoomObjectModel*` libs list Rocky's libxcrypt soname as
     NEEDED but import no crypt symbols (`nm -D`), and Debian's libcrypt.so.1
     is the same libxcrypt. The alias is inside Harmony's own lib dir
     (resolved via the binaries' RPATH `$ORIGIN/../lib`), not system-wide.
   - **FlexNet anchor service.** Toon Boom's installer runs
     `./install_fnp.sh --nolsb >/dev/null`, but this build's `install_fnp.sh`
     treats `--nolsb` as the service path and quietly fails ("Unable to
     locate anchor service"). The script reruns it with the real path
     (`./FNPLicensingService/FNPLicensingService`). That script also wants
     `fusermount` (FUSE 2); Debian 13 ships fuse3, so
     `/usr/local/bin/fusermount -> fusermount3` satisfies its check (the
     service itself is setuid root and uses libfuse.so.2 directly).
     Result: `/usr/local/share/FNP/service64/11.19.8/FNPLicensingService`,
     trusted storage `/usr/local/share/macrovision/storage`, and a
     `/dev/shm/FlexNetFs.*` mount.

### Known, harmless

- `/sbin/chkconfig: No such file or directory` during install: only for the
  network/server daemons (`toonboom_flexlm` etc.); standalone mode doesn't
  use them.
- Vendor package ships dangling `lnx86_64/lib/libfreetype.so(.6)` symlinks
  (target missing in the package); the system libfreetype is used.
- Legacy openquicktime codecs (`oqt_codec_png_.so`, `oqt_codec_tiff.so`)
  want libpng12 / libtiff.so.3; the main binaries don't need them.
- No systemd on the studio box (PID 1 is `tini`), so FNPLicensingService
  doesn't start on boot. After a reboot run
  `toolchain/harmony/harmony_doctor.sh --start-fnp` (or
  `/usr/local/share/FNP/service64/11.19.8/FNPLicensingService -r`).
- Only the `xcb` Qt platform plugin is shipped (no `offscreen`), so headless
  runs need Xvfb (`xvfb-run -a ...`).

## Verification on the studio box (2026-11-11)

`HarmonyPremium -help` (real output, trimmed):

```
Toon Boom Harmony Premium
Harmony Premium (HarmonyPremium) version 27.1.0 build 25756 2026-10-19 19:15:09
  If standalone mode:
Harmony Premium [Options] [digital_file]
Available Options:
  -batch  -compile qt_script_file  -script inline script string  -scene scene ...
```

Headless batch run, `xvfb-run -a HarmonyPremium -batch -compile test.js`:

```
Harmony Premium (HarmonyPremium) version 27.1.0 build 25756 2026-10-19 19:15:09
Found 8 logical processors.   TBB using default number of threads (8)
Licensing Error (LNX86)
Cannot find license file.
Feature:       LNX86
License path:  /usr/local/flexlm/licenses/license.dat:
FlexNet Licensing error:-1,359.  System Error: 2 "No such file or directory"
Could not find a valid license
```

So: every executable resolves all of its libraries, the app starts, and it
stops at the license check (exit 5) because no license is activated yet.
Before the FlexNet fix the same run failed with `-76,61026` (internal error,
no anchor service). `sudo LicenseWizard` opens the Toon Boom sign-in screen:
`production/toolchain-proofs/harmony/licensewizard-signin-20261111.png`.

## License activation (needs the owner)

`LicenseWizard` must run **as root** (`Failed to get root privileges` otherwise)
and on a real display:

```bash
sudo env DISPLAY=$DISPLAY /usr/local/ToonBoomAnimation/harmonyPremium_27.1/lnx86_64/bin/LicenseWizard
```

It offers two paths:

1. **Sign in** (email + password of the Toon Boom account) — for trials and
   monthly/annual subscriptions. This is the trial path: the owner's Toon Boom account started the
   14-day trial on 2026-11-11.
2. **Activate license keys** — for a purchased perpetual/node-locked key.

Agents never type the owner's Toon Boom password. The owner signs in on the
box desktop (or an agent fills it from the owner's vault entry through the
secure-fill path). After activation, rerun `harmony_doctor.sh`; it must
print `LICENSE=OK` and `DG-HARMONY-BATCH-OK ...` before anyone claims
Harmony renders on this box.

## Files

- `toolchain/harmony/fetch_harmony.sh` — release download, join, sha256
- `toolchain/harmony/install_harmony_linux.sh` — deps, compat libs, install, fixes
- `toolchain/harmony/debfetch.sh` — signed .deb fetcher when apt is broken
- `toolchain/harmony/harmony_doctor.sh` — binaries, ldd, FlexNet, license state, real batch launch
- `toolchain/harmony/SHA256SUMS` — parts + whole file
