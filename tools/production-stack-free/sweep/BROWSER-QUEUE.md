# BROWSER-QUEUE — free-equivalents sweep 2026-11-20
Lane: free animation stack pull-in. These two items are VERIFIED REAL but
their downloads sit behind itch.io download buttons; curl to itch.io
from this VM returns a 0-byte body (attempted 2026-11-20, with and
without a browser user-agent), so no direct file URL could be extracted.
Needs the live browser. Do NOT claim either is down — the pages load
fine in the text fetcher; only the file links are gated.

## 1. Douga (keihoag) — FREE, Windows-only
- Page: https://keihoag.itch.io/douga
- What to confirm: the download file(s) listed above the fold
  ("downloads above" per the page text) — filename(s), size(s).
- What to pull: the Windows build zip (douga.exe, no installer).
  Stage the zip to Release production-stack-free-20261120
  (mhvnsnt/dream-girl) with --clobber; record size + sha256.
- Limits to record: Windows 10/11 64-bit only; beta, one author;
  free exports carry a small "made with douga.app" watermark (paid
  key removes it).
- Doc already staged: tools/production-stack-free/sweep/douga/README.md
  (branch tools/production-stack-free). Update it with the pulled
  filename/size/sha once downloaded — do not rewrite the verdict.

## 2. Arttista Evaluation Edition (Helmuth Schmitz) — proprietary, free evaluation tier
- Page: https://arttista.itch.io/arttista
- What to confirm: the Evaluation Edition download file(s) for Linux
  (and Windows/macOS if listed) — filename(s), size(s) — AND the full
  evaluation-terms sentence (the fetched text cuts off at "There are
  no time limits, disa…"). Read what the limits actually are.
- What to pull: the Linux build if freely downloadable without
  purchase/account. Stage to Release production-stack-free-20261120
  with --clobber; record size + sha256.
- Limits to record: proprietary licence; commercial licences via Steam
  / Microsoft Store; evaluation limits as found on the page.
- Doc already staged: tools/production-stack-free/sweep/arttista/README.md
  (branch tools/production-stack-free). Update it with the pulled
  filename/size/sha + the verified evaluation terms once downloaded.
