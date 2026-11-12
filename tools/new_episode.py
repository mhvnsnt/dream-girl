#!/usr/bin/env python3
"""Scaffold episodes/epNN/ with the standard Dream Girl episode layout.

Usage (from repo root):
  python3 tools/new_episode.py 2
  python3 tools/new_episode.py 02 --title "THE WORKING TITLE"

Refuses to overwrite an existing episodes/epNN/ unless --force is passed
(and even then it will not delete files). See docs/STUDIO-HANDBOOK.md.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


README_TMPL = """# Episode {nn} — {title}

Scaffolded by `tools/new_episode.py`. Fill these in, in order:

1. `SERIES-COMPOSITION.md` — parts, runtime, episode function
2. `script-draft-v1.md` — the script
3. `PRODUCTION-PLAN.md` — cut order, rates, owner gates
4. `storyboard-e-konte-v1.md` — layout, angle, lens, timing, drawing rates
5. Register locations in `production/backgrounds/INDEX.md` (do not start a
   competing BG tree)
6. Build cuts under `cut*/…-v1/` and rebuild with
   `python3 tools/cuts/build_cut.py <cut>`

Pipelines, toolchain, and "how to run a cut" live in
`docs/STUDIO-HANDBOOK.md`.
"""

SERIES_TMPL = """# Episode {nn} — Series composition

**Working title:** {title}

- Runtime (target):
- Parts:
- Function in the series:
- Characters (locked sheets only):
- Locations (register in `production/backgrounds/INDEX.md`):

See `docs/STUDIO-HANDBOOK.md` and `episodes/ep01/SERIES-COMPOSITION.md` for the
shape of a filled-in document.
"""

PLAN_TMPL = """# Episode {nn} — Production plan

**Working title:** {title}

## Cut order

| Cut | Name | Duration | Rate | Pipeline | Notes |
|---|---|---|---|---|---|
| | | | | V2 drawn (default from CUT 002 onward) | Owner gate: |

Pipeline choice: `docs/STUDIO-HANDBOOK.md`. V1 puppet is only for simple
scenes and must be labeled CUTOUT_PUPPET. Do not overwrite a version
folder; add `v2/`.
"""

SCRIPT_TMPL = """# Episode {nn} — Script draft v1

**Working title:** {title}

INT./EXT. LOCATION — TIME

    CHARACTER
    Dialogue.

"""

BOARD_TMPL = """# Episode {nn} — E-konte / storyboard v1

**Working title:** {title}

For each cut record, at minimum:

- Cut number and name (episode-order)
- Duration, frame count, playback fps (24)
- Layout, camera angle, lens
- Timing (which frames, ones / twos / threes)
- Genga keys vs douga inbetweens
- Dialogue / voice id / SFX
- BG location key (from `production/backgrounds/INDEX.md`)

See `episodes/ep01/storyboard-e-konte-v1.md` for a filled example.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("episode", help="Episode number, e.g. 2 or 02")
    ap.add_argument("--title", default="(working title)")
    ap.add_argument("--force", action="store_true", help="write missing files into an existing folder; never delete")
    args = ap.parse_args()
    try:
        n = int(args.episode)
    except ValueError:
        print("episode must be an integer", file=sys.stderr)
        return 2
    if n < 1 or n > 99:
        print("episode must be 1–99", file=sys.stderr)
        return 2
    nn = f"{n:02d}"
    dest = REPO / "episodes" / f"ep{nn}"
    if dest.exists() and not args.force:
        print(f"REFUSING: {dest} already exists (pass --force to add only missing files)", file=sys.stderr)
        return 1
    dest.mkdir(parents=True, exist_ok=True)
    files = {
        "README.md": README_TMPL,
        "SERIES-COMPOSITION.md": SERIES_TMPL,
        "PRODUCTION-PLAN.md": PLAN_TMPL,
        "script-draft-v1.md": SCRIPT_TMPL,
        "storyboard-e-konte-v1.md": BOARD_TMPL,
    }
    written, skipped = [], []
    ctx = {"nn": nn, "title": args.title}
    for name, tmpl in files.items():
        path = dest / name
        if path.exists():
            skipped.append(name)
            continue
        path.write_text(tmpl.format(**ctx))
        written.append(name)
    print(f"episode ep{nn} at {dest}")
    print("  wrote:", ", ".join(written) or "(nothing new)")
    if skipped:
        print("  skipped existing:", ", ".join(skipped))
    print("Next: docs/STUDIO-HANDBOOK.md §2")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
