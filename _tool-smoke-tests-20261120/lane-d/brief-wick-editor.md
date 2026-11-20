# Browser Brief — Wick Editor (web editor, no install)
Lane D, 2026-11-20. For the parent's browser task. NOT tested by this lane (subagents cannot use the browser).

## URL
- Editor (direct): https://editor.wickeditor.com/
- Home (fallback entry, click Create): https://wickeditor.com/
- Free, open source (GPL-3.0), runs entirely in the browser, nothing to install. Verified live Nov 2026 (multiple sources).

## Exact steps
1. Open https://editor.wickeditor.com/ in the browser. Wait for the editor to load (canvas centre, tools left, timeline bottom).
2. If a welcome / splash / new-project dialog appears, dismiss it or click New Project.
3. Draw a short test on frame 1: select the Brush or Pencil tool (left toolbar), draw a simple shape (e.g. a circle) on the canvas.
4. Timeline (bottom): click frame 2 / add a new frame (Insert Frame / click the + / right-click frame), draw the same shape moved slightly (2-3 frames is enough).
5. Press Play in the timeline to confirm the shape moves.
6. Export: File menu (top) -> Export -> Animated GIF (most reliable). If offered, also try Video (MP4) as a second export.
7. Save the downloaded file when the browser prompts (do NOT open it in a viewer and close without saving).

## What to expect
- File: a `.gif` (and optionally `.mp4` / `.html` project export). Exact filename is whatever the browser assigns (e.g. `wick-project.gif` or `Untitled.gif`) — RECORD the actual name.
- Size: a 3-frame GIF should be tens of KB to a few MB. Anything 0 bytes = failed export.

## How to verify it landed
- Path: `~/workspace/browser_downloads/sess-<id>/browser-download-<timestamp>-<n>-<filename>` (get the exact path from the browser task completion receipt, not by guessing).
- Run: `ls -la <path>`, `sha256sum <path>`, `file <path>` — record size + sha256 in the parent checkpoint.
- Open the GIF and confirm the shape visibly moves across frames (own-eyes check).

## If it fails
- Record the EXACT failure: what loaded, what did not (blank canvas? export button missing? download never started?), with a screenshot if possible.
- Fallback: Flathub Linux build exists; GitHub source (Wicklets org, GPL-3.0) can be built locally — note in the report, do not build without a go-ahead.
