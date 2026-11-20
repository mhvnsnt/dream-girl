# Browser Brief — TupiTube Desk 0.2.22 (Linux)
Lane D, 2026-11-20. For the parent's browser task. NOT tested by this lane.

## URL
- Downloads page: https://tupitube.com/pages/download-v2.php (also listed as http://tupitube.com/downloads)
- Install manual: https://www.tupitube.com/wiki/doku.php?id=install_tupitube
- Free and open source (GPL-2.0+). Stable release 0.2.22 (TupiTube Desk), Aug 2020. Project is no longer under active development (Wikipedia).

## Exact steps
1. Open https://tupitube.com/pages/download-v2.php in the browser.
2. Click the button labelled "Download TupiTube Desk" (Linux section if there are separate OS buttons).
3. NOTE: older install docs say the downloads page had a form to fill before the button worked; current docs say just click the button. If a form appears, record exactly what it asks and STOP before submitting anything — do not invent details.
4. Save the file when the browser prompts.

## What to expect
- File: a Linux bundle-installer shell script named like `tupitubeXXX_linux_x64.sh` (the XXX is the version, e.g. `tupitube0.2.22_linux_x64.sh`) — RECORD the actual filename. There are NO official .deb or .rpm installers for the latest version (per the official install manual).
- Size: unknown — RECORD it (expect tens of MB).

## How to verify it landed
- Path: `~/workspace/browser_downloads/sess-<id>/browser-download-<timestamp>-<n>-<filename>` (from the browser task completion receipt).
- Run: `ls -la <path>`, `sha256sum <path>`, `file <path>` — record size + sha256 in the parent checkpoint.
- Do NOT execute the .sh installer in the browser task (it asks for a user password to install video-format dependencies). The smoke-test lane handles install/run afterwards.

## If it fails
- Record the EXACT failure: page dead? button missing? form blocks? download never starts? Screenshot if possible.
- Fallback source (do not fetch without a go-ahead): GitHub repo github.com/xtingray/tupitube.desk — source can be compiled.
