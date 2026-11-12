#!/usr/bin/env python3
"""Prepare CUT 101 v3 assets: official-sheet textures, library BG plates, SFX."""
from __future__ import annotations

import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v3"
TEX = OUT / "textures"
BG_LIB = REPO / "production/backgrounds/ep01/quezada-room-morning"
V2_SFX = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v2/sfx"
V1_SFX = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v1/sfx"

from tools.cuts.pipeline_v2.extract_cut101_v3_textures import write_textures


def link_plates():
    dest = OUT / "plates"
    dest.mkdir(parents=True, exist_ok=True)
    for name in ("bg-room-v2.png", "mid-shaft-v2.png", "mid-shadow-v2.png", "fg-bed-v2.png"):
        src = BG_LIB / name
        dst = dest / name
        if dst.exists() or dst.is_symlink():
            dst.unlink()
        if src.exists():
            dst.symlink_to(src.resolve())
            print("plate", dst)
        else:
            print("WARN missing plate", src)


def copy_sfx():
    dest = OUT / "sfx"
    dest.mkdir(parents=True, exist_ok=True)
    src = V2_SFX if V2_SFX.exists() else V1_SFX
    if not src.exists():
        print("WARN: no sfx to copy")
        return
    for p in src.iterdir():
        if p.is_file():
            shutil.copy2(p, dest / p.name)
    print("sfx copied from", src)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    write_textures(TEX)
    link_plates()
    copy_sfx()
    print("PREPARE_DONE", OUT)


if __name__ == "__main__":
    main()
