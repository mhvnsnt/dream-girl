# Background / sets library

This folder is the show's **location plate library**. Cuts reuse plates
from here. Do not start a competing per-cut BG tree.

Ownership: the backgrounds/sets workstream, branch **`bg/ep01-locations`**.
If that branch is ahead of the branch you are on, read it before adding
or renaming locations. Cuts may *deposit* a plate they need now, so the
library can adopt it; they should not invent a second system.

Layout:

```
production/backgrounds/
  INDEX.md                          ← this file (cut → location → plates)
  epNN/
    <location-slug>/
      README.md                     ← perspective, lighting, source, honesty
      bg-*.png / mid-*.png / fg-*.png
```

## Cut → plates

| Cut | Episode | Location slug | Plates | Notes |
|---|---|---|---|---|
| CUT 101 (rebuild alias `cut002`) — Quezada, morning | ep01 | `ep01/quezada-room-morning/` | `bg-room.png`, `mid-shaft.png`, `mid-shadow.png`, `fg-bed.png` | Deposited by the CUT 101 v1 (Pipeline V2) work so this library can adopt it. Painted in-repo (Python/PIL), **NOT AI_PLATE**. Morning interior, window light from the left, tall mirror on the back wall, typographic posters (no faces), hook + chains, FG bed + pouch. Overscan 2560×1440 for the 50 mm push-in and CU ending. |
| CUT 101 v2 — Quezada, morning | ep01 | `ep01/quezada-room-morning/` | `bg-room-v2.png`, `mid-shaft-v2.png`, `mid-shadow-v2.png`, `fg-bed-v2.png` | Upgrade of the v1 plates (same location, not a second system). Painted in-repo by `tools/cuts/pipeline_v2/paint_room_v2.py`, **NOT AI_PLATE**. Morning window light, perspective floor, typographic/occult posters, hook + chains, shelf, FG bed + pouch, tall framed mirror (reflection/Stand are cels). v1 plates left in place. |

CUT 001R's diary-space plates still live next to that cut
(`episodes/ep01/cut001r-tammy-puppet/cut001r-v1/plates/` and `…/cut001r-v2/plates/`)
because they predate this library. A later backgrounds pass can adopt
them here; do not copy them until that pass lands, to avoid two
sources of truth.
