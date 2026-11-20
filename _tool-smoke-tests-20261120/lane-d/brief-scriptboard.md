# Browser Brief — Scriptboard v1.0.2 (Windows-only, itch.io)
Lane D, 2026-11-20. For the parent's browser task. NOT tested by this lane.

## URL
- Project page: https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app
- v1.0.2 devlog: https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app/devlog/1472850/scriptboard-update-v102
- Author: Keves (same author as AnimLab). Free script + storyboarding app. No AI, no account, no online access required. WINDOWS-ONLY ("requires a windows PC at the moment").
- Note: Windows may show SmartScreen for unsigned builds (author's note); the file can be checked on VirusTotal.

## Exact steps ($0 flow)
1. Open https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app in the browser.
2. Scroll to the Download / "Get Scriptboard" section.
3. Click Download. Itch.io free downloads: if a payment box appears, it is "name your own price" — enter $0 (or click "No thanks, just take me to the downloads" if that link appears). Do NOT pay anything.
4. If itch asks to log in, STOP and record it — do not create an account.
5. Download the v1.0.2 Windows build. Save the file when the browser prompts.
6. NOTE: itch 429-blocks this VM's shared curl egress IP all day (8 curl attempts failed) AND browser direct downloads never started in an earlier browser task (ce09dadb, ~15:01-15:17 EST) for the sibling AnimLab page. If this page also 429s or the download never starts, record the EXACT error/page state — the browser may clear what curl could not, or it may not.

## What to expect
- File: exact filename NOT known in advance — RECORD it (Windows .exe installer or .zip, v1.0.2).
- Size: unknown — RECORD it.

## How to verify it landed
- Path: `~/workspace/browser_downloads/sess-<id>/browser-download-<timestamp>-<n>-<filename>` (from the browser task completion receipt).
- Run: `ls -la <path>`, `sha256sum <path>`, `file <path>` — record size + sha256 in the parent checkpoint.
- Do NOT run it (Windows-only; this box is Linux). Running it is a later Wine step once Wine works — see Lane D checkpoint.

## If it fails
- Record the EXACT failure: itch 429 page? login wall? download never starts? Screenshot if possible.
