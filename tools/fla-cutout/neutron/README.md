# Neutron — the real-Adobe-on-Linux route (Illustrator / Animate)

Neutron is a compatibility engine (patched Wine + DXVK + vkd3d-proton)
built specifically for Adobe Creative Cloud apps on Linux. Three
projects, one stack (neutronproject.org, all free/open-source):

- **Neutron** — the engine (LGPL-2.1). The patched runtime lives in
  `neutron-wine`. Everything is exposed through a CLI; no GUI required.
- **Collider** — the launcher (Apache 2.0). GUI AppImage; finds installed
  apps, checks prefix health, launches. NOT installed here (no display).
- **Mud Hut** — the installer (Apache 2.0). CLI installer that gets Adobe
  apps onto the machine without hand-building a prefix.

## What is here (verified 2026-11-12)

- `neutron` — Neutron CLI **v1.0.0-beta.41** (published 2026-11-12,
  636,270 B, sha256 `a767611263ad9a6707d402e3319f3fbabef72301f6bfc627ffa6e0b646b5df38`
  — VERIFIED against the release's published SHA256SUMS).
- `mudhut` — Mud Hut **v0.3.10** (published 2026-11-02, 6,544,568 B,
  sha256 `9ae3b00a1fd6bfeb05f6a67f55c709402f3286b1da627c038128053a9511c863`
  — VERIFIED).
- Source: https://github.com/Nico-LaFoucate/Neutron (+ `/Collider`, `/Mud-Hut`).
- `./neutron --version` → CLI 1.0.0-beta.41, neutron-wine NOT installed,
  Mud Hut NOT installed (yet — see below).

## Current status board (neutronproject.org, crawled 2026-11-13 04:19 UTC)

Beta across the board. What the project itself reports for this release:

- **Illustrator — Beta: installs and runs.**
- **Animate — Beta: runs** ("canvas, panels and playback all work; home
  screen is sometimes blank — a bug that also happens on Windows — so
  start from File → New"). Adobe stopped updating Animate in 2024, so CC
  2026 installs the same app as 2025.
- Photoshop / Premiere Pro / Lightroom Classic / After Effects / Media
  Encoder — Beta, used for paid client work. Audition / InDesign — Beta,
  run. Dynamic Link — Beta, round trip works. Lightroom CC — Planned.

CONFLICT, recorded honestly: the @TheLinuxEXP CC 2026 compatibility
table (Oct 2026 video) marked **Animate NOT WORKING** (with Lightroom CC
+ Dynamic Link). The project's own current status board says Animate
runs. The board is the newer source and is what is cited here — but
neither claim is proven ON THIS VM, and neither is claimed as working
until Illustrator/Animate is actually launched and tested here.

Reference environment for those claims: CachyOS · KDE Plasma (Wayland) ·
RTX 5070 on nvidia-open · ntsync kernel. This VM is none of that
(Ubuntu 24.04, no GPU, no desktop session, kernel without ntsync).

## What `neutron doctor` says on this VM (2026-11-12)

```
Neutron doctor: 2 problems: wine, lib32 (2 warnings)
  PROBLEM  wine    neutron-wine isn't installed. Run `neutron setup` first.
  PROBLEM  lib32   the 32-bit C library is missing (/lib/ld-linux.so.2),
                   so Wine cannot start: Adobe's apps start 32-bit helper
                   processes. Install it: dpkg --add-architecture i386 &&
                   apt update && apt install libc6:i386
  warning  ntsync  your kernel has no ntsync (needs Linux 6.14+).
                   Adobe apps still run, but much slower.
  warning  gpu     the kernel lists no GPU in /sys/class/drm
```

Plus: `no Wayland or X11 session found: setup works, but the apps need
a desktop session to start in` (Xvfb exists on this VM and can provide
one), and `~/.local/bin is not on your PATH`.

## Where the install stands

1. `dpkg --add-architecture i386` — DONE.
2. `apt-get update` + `apt-get install -y libc6:i386` — RUNNING in the
   background (log: `i386-install.log`; expect `I386_DONE` or
   `I386_FAIL`). The amd64 update took ~14.5 min through the proxy, so
   this takes a while. `cabextract` is already installed.
3. `neutron setup` — NOT yet run. It refuses until the prereqs land
   (error_code 4, exact message recorded in `../CHECKPOINT.md`). When
   the i386 job finishes, run:
   ```sh
   cd ~/workspace/_fla-cutout-bank-20261112/tooling/neutron
   ./neutron setup --no-collider --no-ntsync --yes
   ```
   (`--no-collider`: the GUI launcher needs a display; `--no-ntsync`:
   this kernel has none.) Setup downloads the neutron-wine runtime
   from GitHub and installs Mud Hut + menu entries.
4. **The Adobe step — BLOCKED on the owner's account, by design.**
   Neutron installs the apps straight from Adobe and signs in with your
   own Adobe account ("Bring your own Adobe subscription — no Adobe code
   is distributed"). Running Illustrator or Animate needs the Creative
   Cloud installer + the owner's sign-in + an active subscription. The
   owner's CC access is NOT established. Do NOT ask for credentials,
   do NOT buy anything. Until that step happens (on the owner's call,
   with the owner's sign-in), no Adobe app is claimed as working here —
   the wired-up part is the engine, ready to go.

## If the owner later provides CC access

```sh
# After neutron setup completes:
./mudhut --help            # install Illustrator / Animate via Mud Hut
./neutron doctor           # should show 0 problems
./neutron apps             # list apps + install status in the prefix
xvfb-run -a ./neutron launch illustrator   # first launch test (headless X)
```

Record the launch (version banner, window opens, a file opens) before
claiming anything works. A working Illustrator here still runs without
a GPU and without ntsync, so expect it slow — it proves the route, it
does not prove a production workstation.
