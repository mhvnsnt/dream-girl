# How we made it — the process, piece by piece

Owner (2026-12-18, verbatim): "Alright, what I need you to do is get all of how you've been making stuff
so far into the repo in your process. Pretty much each time we up the standard, create a gate, create a
standard, something that we cannot regress past, like underneath."

This is the working record of how each piece of EP01 CUT 001R was actually made, with the commands that
were run. The standards each piece must meet are in `docs/production/STANDARDS-LEDGER.json`; the gate
that holds each one is named beside it. **Rule: when a standard goes up, add it to the ledger with the
owner's words and a gate, put the gate in `.mspawn/still_works.txt` and CI, then run
`python3 tools/standards/ratchet.py --lock`. Nothing may drop below a locked standard.**

## 0. One command that checks everything

```
bash .mspawn/scripts/still_works.sh
```
Runs every gate below. CI (`.github/workflows/ci.yml`) runs the same gates on every push to main.

| Gate | Holds | Command |
|---|---|---|
| Blink | lid comes from above the top lashes and covers the eye; known-bad v3 must still fail | `python3 tools/blink/gate.py` |
| Drawing rate | real drawings per second per cut, counted from the frame map; also catches still pans/zooms | `python3 tools/drawings/gate.py` |
| Poster wall | no repeated poster, subject or look-alike on any wall | `python3 tools/posters/wall_gate.py` |
| Law scan | tweening, never AI frame interpolation | `python3 tools/standards/law_scan.py` |
| Ratchet | every standard keeps its gate; numbers only go up | `python3 tools/standards/ratchet.py` |

## 1. Backgrounds (room plates)

- **Sets** are built from code in `tools/bg/sets.py` (one function per location: `tammy_room`,
  `quezada_room`, `town_street`, `record_shop`, …) out of the shared kit in `tools/bg/anime_lib.py`.
- **Posters** on any wall come only from `tools/bg/poster_walls.py`, which hands out each wall's list in
  `production/backgrounds/textures/POSTER-WALLS.json` one at a time and stops the build if a wall runs out
  or the slot count changes. Never place a poster by formula (the old `poster_{k%12}` put 6 designs on
  37 slots; that's the repeat the owner saw). See §2.
- **Room items** (plushies, figures, boxes) come only from `tools/bg/room_items.py`, which hands out a room's
  list in `production/backgrounds/textures/ROOM-ITEMS.json` (each item names the photo of hers it was seen in)
  and stops on a repeat. Each item has its own Blender builder in `tools/bg/tammy_items.py`. The old shelf was
  12 copies of one procedural plush. Gate: `python3 tools/bg/room_items_gate.py`.
- **Render**: `tools/bg/render_plates.py <cut>` builds the set in Blender, renders BG and BOOK (foreground)
  passes from the cut's camera in `production/backgrounds/cuts.json`, paints them (`tools/bg/post.py`,
  Kuwahara brushwork, v002 look) and writes `production/backgrounds/plates/ep01/<cut>/EP01_<cut>_BG_v002.png`,
  `_BOOK_v002.png`, a preview, and refreshes `INDEX.md`, `plates.json` and `SHA256SUMS`.
- **Without a Blender binary** (cloud agents): `pip install bpy` into a venv, then
  `BLENDER=$PWD/tools/bg/blender_via_bpy.sh BPY_PYTHON=<venv>/bin/python python3 tools/bg/render_plates.py 001R`.
  The shim runs the same `-P` script through the bpy module under `xvfb-run` (EEVEE needs
  `libegl1 libgl1 libgl1-mesa-dri libgles2 xvfb`; poster Japanese text needs `fonts-noto-cjk`).

## 2. Posters

- Packs: Pack One `production/backgrounds/textures/poster_u00–u35` (36), Pack Three figure posters
  `tools/posters/make_posters_v3.py`, **Pack Four** `tools/posters/make_posters_v4.py` (24 new designs, 8
  layouts, 2026-12-18). Each generator is seeded: a second run is byte-identical.
- Make a pack: `python3 tools/posters/make_posters_v4.py` → `tools/posters/posters_v4/` + contact sheet.
  Look at the contact sheet before anything goes on a wall. Copy chosen files into
  `production/backgrounds/textures/`.
- Put them up: add each file to `pool` in `POSTER-WALLS.json` with its pack, a subject and its motifs (what the
  eye sees: moon, bunny, heart, skyline), then list it on exactly one wall. One poster, one wall, once; one
  motif per wall.
- Retired: `poster_0–11` (6 templates saved twice). Kept on disk, never on a wall.
- Gate: `python3 tools/posters/wall_gate.py` (also self-tests that the old wall would fail).

## 3. Character pass (Tammy puppet)

- `episodes/ep01/cut001r-proof/render_character_pass.py` renders the 96 character frames from the Tammy
  2D puppet into `layers/character/`. The puppet's drawings are her locked V4 sheet; her face is never
  AI-generated. FX and stars: `layers/fx/` merged by `merge_fx_stars.py` into `layers/fx_merged/`.
- Honest count: the puppet is six fixed drawings moved on twos; only the blink changes art. The frame map
  in `drawings.json` ("exposures") is the authoritative count. The puppet alone was 7 drawings in 96 frames.
- **Douga (Dec 18 2026)**: `python3 tools/douga/douga_redraw.py episodes/ep01/cut001r-proof/douga.json` traces
  her hair on every puppet frame and draws it fresh on the follow-through and breath curve into
  `layers/character_douga/` (face and body untouched; her painted head kept above `keep_above_y`). Then
  `python3 tools/douga/gaze_redraw.py episodes/ep01/cut001r-proof/douga.json` draws her eyes at each gaze
  position into `layers/character_gaze/`, then `python3 tools/douga/breath_redraw.py episodes/ep01/cut001r-proof/douga.json`
  draws her breath into `layers/character_breath/`, then `python3 tools/douga/mouth_redraw.py episodes/ep01/cut001r-proof/douga.json`
  draws her soft smile into `layers/character_mouth/`. The composite uses `--body-seq layers/character_mouth`.
  Count now 96 drawings in 96 frames (24/s). Gate: `python3 tools/douga/douga_gate.py
  episodes/ep01/cut001r-proof/drawings.json --sheet` (writes `DIFF-REPORT.md` and `contact-sheet-douga.jpg`).
  Method and what is still owed (gaze f49–61, body breath, mouth): `docs/production/DOUGA-METHOD.md`.

## 4. Composite

```
R=episodes/ep01/cut001r-proof
python3 -c "from PIL import Image; Image.open('production/backgrounds/plates/ep01/001R/EP01_001R_BG_v002.png').convert('RGB').resize((1920,1080),Image.LANCZOS).save('$R/layers/bg_001r_1920.png')"
blender -b -P tools/comp/v4_comp_template.py -- --bg $PWD/$R/layers/bg_001r_1920.png \
  --body-seq $PWD/$R/layers/character --fx-seq $PWD/$R/layers/fx_merged --book-seq $PWD/$R/layers/book \
  --tod morning --start 1 --end 96 --out-dir $PWD/$R/comp_frames --push-in 1.04 \
  --vignette-mask $PWD/$R/vignette-mask.png --no-glare
```
(Use `tools/bg/blender_via_bpy.sh` in place of `blender` where there is no binary.) The push-in is a
camera move on top of animated frames, never motion by itself.

## 5. Blink

- `blink.json` beside the frames names the eyes, the open frame, the closed frame and the lid schedule.
- Redraw: `python3 tools/blink/render.py episodes/ep01/cut001r-proof/blink.json blink_v4` (finds the eyes,
  redraws the lid from her own pixels, lid travels from above the top lashes).
- **After any re-composite, redo the blink** — the blink frames are drawn on the comp frames.
- Gate: `python3 tools/blink/gate.py`. Method: `tools/blink/README.md`.

## 6. Encode

```
cd episodes/ep01/cut001r-proof
# f1–72 and f89–96 from comp_frames, f73–88 from blink_v4
ffmpeg -framerate 24 -i <linked frames>/f_%04d.png -c:v libx264 -crf 14 -pix_fmt yuv420p dreamgirl_ep01_cut001r_v5_picture.mp4
```
Record size and sha256 in the cut's README. No audio: voice, casting and lip sync come after the
animation is finished (owner, 2026-12-14).

## 7. Before showing the owner

1. `bash .mspawn/scripts/still_works.sh` passes.
2. Look at the frames yourself (contact sheet or stills) against the canon sheets.
3. Report the real numbers (drawings per second, what's missing), lead with the watchable thing.
4. Log the owner's words verbatim in `docs/WORK-LOG.md`, merge to main, push.
