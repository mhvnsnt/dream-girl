# Browser Brief — Arttista 2.7.2 Linux .deb (itch.io direct download URL)
Lane D, 2026-11-20. For the parent's browser task. NOT tested by this lane.

## URL (direct download link, given)
- https://arttista.itch.io/arttista/download/19179272
- upload_id: 19179272. Project page: https://arttista.itch.io/arttista
- Version: Arttista 2.7.2, Linux .deb.

## Exact steps
1. Open https://arttista.itch.io/arttista/download/19179272 in the browser.
2. Itch /download/ links usually go straight to the file, or land on a download page with a Download button — click it if so.
3. NOTE: itch /download/ holds a sticky 429 from curl on this VM's shared egress IP (itch 429-blocks curl all day). The browser session may clear it — or it may 429 too. If a 429 / "try again later" page appears, record the EXACT text + screenshot and stop (do not hammer refresh).
4. If a payment box appears (should not — this is a free download), enter $0 / "No thanks, just take me to the downloads". Do NOT pay anything.
5. Save the file when the browser prompts.

## What to expect
- File: a Linux .deb, Arttista 2.7.2. Exact filename NOT known in advance — RECORD it (likely `arttista_2.7.2_amd64.deb` or similar — do not assume, record the real name).
- Size: unknown — RECORD it.

## How to verify it landed
- Path: `~/workspace/browser_downloads/sess-<id>/browser-download-<timestamp>-<n>-<filename>` (from the browser task completion receipt).
- Run: `ls -la <path>`, `sha256sum <path>`, `file <path>` — record size + sha256 in the parent checkpoint. Confirm `file` reports "Debian binary package".
- Do NOT install it in the browser task; the smoke-test lane handles install/run afterwards.

## If it fails
- Record the EXACT failure: 429 text? login wall? download never starts? Screenshot if possible. Standing next route: hours-long cool-off + retry, or the owner's own download.
