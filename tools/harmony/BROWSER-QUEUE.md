# BROWSER-QUEUE — Harmony-equivalents lane

Items this lane could not finish without the live browser. Parent: run these in a browser lane and report back; do NOT treat a fetch error as a site failure.

## 1. Animation Paper v5.0 Beta 3 — Linux download (free beta)
- URL: http://animationpaper.com/download/
- What to confirm: click the Linux download button (x86_64) and capture the direct file URL + filename + size. The fetched page text shows "Animation Paper v5.0 Beta 3 (latest version)", "Linux: x86_64 or ARM64", "Enjoy this beta-release of Animation Paper for free!" — but exposes NO direct download link (JS buttons). No direct URL was found by web search either.
- What to do with it: download the Linux file, record sha256, upload to release `harmony-equivalents-20261120` on mhvnsnt/dream-girl, and add `tools/harmony/animation-paper/README.md` on branch `tools/harmony-equivalents` (same template as the other tool READMEs).
- Context: proprietary free-while-in-beta (not open source); SourceForge lists a $79 one-time price for the eventual full version, while the site says one complete version, no separate pro licence. Log licence honestly. Pencil-test / rough hand-drawn tool: fast drawing/flipping, light table, X-sheet; colour layers + paint/fill are NOT in the beta (planned 5.1/5.2).
- Status: QUEUED 2026-11-20. Not a failure of the site — a fetch/text limitation.

## 2. TupiTube Desk — Linux download (form-gated)
- URL: http://maefloresta.com/portal/downloads.php (official download page per tupitube.com docs)
- What to confirm: whether a direct Linux installer exists without the email form, and its filename/size. Last stable 0.2.22 (2020-08-15), GPL-2.0-or-later, repo xtingray/tupitube.desk has NO GitHub releases.
- Only attempt if cheap: TupiTube is beginner-grade and 2020-stale; it is a nice-to-have, not a gap-closer. If the form is the only route, record that and close the item as form-gated.
- Status: QUEUED 2026-11-20, low priority.
