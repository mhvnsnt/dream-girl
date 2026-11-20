# Browser Brief — Septabee B31 TEST (DAW, not animation — in the smoke-test list anyway)
Lane D, 2026-11-20. For the parent's browser task. NOT tested by this lane.

## Background (why this one is awkward)
- Septabee is a FREE DAW (audio workstation) for Linux/Windows by solo dev Lost Robot, released 2026-09-01 as open early access ("violently unfinished"). It is NOT animation software, but it is on this sweep's list.
- Official site: https://septabee.nekoweb.org — intentionally horrible/broken-by-design 90s-style site that AUTOPLAYS MUSIC and makes you hunt for the click zone. MUTE THE TAB FIRST.
- Prior lane finding: downloads.septabee.com returned GCS 404 on direct probe, and the site was gated behind an unclickable splash.
- "B31" is the build tag to look for (community AUR package is at B_T31-1). Download is small: 15-25 MB (SonicState).
- Docs/wiki: https://septabee.miraheze.org/wiki/Main_Page — "Community Maintained Packages" are listed there.

## URL
- Start: https://septabee.nekoweb.org
- Download host (direct probe 404s — browser may behave differently): https://downloads.septabee.com

## Exact steps
1. MUTE the browser tab/site first (the site autoplays music).
2. Open https://septabee.nekoweb.org. Screenshot the landing/splash as found.
3. Look for the download entry: the site hides the click zone — move the mouse over the page / click around the splash elements (the CDM article describes hunting for the click zone "like it is 1994"). Try clicking any "download" text, bee/pomegranate graphics, and navigation elements.
4. If a download link appears, click the LINUX build (not Windows). If it points at downloads.septabee.com, let it run — the browser may clear what curl 404d on.
5. Save the file when the browser prompts.

## What to expect
- File: exact filename unknown — RECORD it. Look for "B31" in the name. Likely a .zip / .tar.gz / AppImage, 15-25 MB.

## How to verify it landed
- Path: `~/workspace/browser_downloads/sess-<id>/browser-download-<timestamp>-<n>-<filename>` (from the browser task completion receipt).
- Run: `ls -la <path>`, `sha256sum <path>`, `file <path>` — record size + sha256 in the parent checkpoint.

## If it fails (likely — record exactly what happens)
- Splash truly unclickable? No download link found after a thorough hunt? downloads.septabee.com 404 in the browser too? Record each step tried + screenshots.
- Fallbacks (report, do not pursue without a go-ahead): AUR package `septabee` (B_T31-1, maintained by Syntaxxor — its PKGBUILD sources downloads.septabee.com); the Miraheze wiki's Community Maintained Packages page; the Discord (link on the site/wiki).
