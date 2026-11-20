# Browser Brief — Animation Paper v5.0 Beta 3 (free Linux beta)
Lane D, 2026-11-20. For the parent's browser task. NOT tested by this lane.

## URL
- Download page: http://animationpaper.com/download/
- Home: https://animationpaper.com/
- Version: v5.0 Beta 3 (latest), free during beta. Final release planned as ~US$79 one-time (do NOT buy anything).
- System requirements (from the download page): 64-bit system, 4 GB memory or more, GPU recommended, drawing tablet/pen recommended. Linux: x86_64 or ARM64.

## Exact steps
1. Open http://animationpaper.com/download/ in the browser.
2. Scroll to the Linux section. NOTE: a text fetch of this page on 2026-11-20 showed the section headings (Windows / Mac / Linux) but NO direct download URL was exposed in the page text — the download buttons are not plain links. The browser task must click the actual Linux download button on the rendered page.
3. Click the Linux x86_64 download (NOT ARM64 — this box is x86_64).
4. If a form / email signup appears before the download, STOP and record it exactly (what it asks, whether it can be skipped) — do not invent an email or sign up for anything.
5. Save the file when the browser prompts.

## What to expect
- File: exact filename NOT known in advance (not exposed in page text) — RECORD the actual filename, e.g. something like `AnimationPaper-5.0-Beta-3-linux-x86_64.*`. Likely an AppImage, .deb, or .tar.gz.
- Size: unknown — RECORD it. (For scale: the tool is a full 2D animation app; expect tens of MB.)

## How to verify it landed
- Path: `~/workspace/browser_downloads/sess-<id>/browser-download-<timestamp>-<n>-<filename>` (from the browser task completion receipt).
- Run: `ls -la <path>`, `sha256sum <path>`, `file <path>` — record size + sha256 + file type in the parent checkpoint.
- Do NOT install/run it in the browser task; the smoke-test lane runs it afterwards.

## If it fails
- Record the EXACT failure: button missing? click does nothing? download never starts? paywall? Include the URL of any page it redirects to and a screenshot if possible.
