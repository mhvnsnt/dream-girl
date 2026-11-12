# DREAM GIRL — the show

An anime show built from real people who volunteered to be turned into
characters (owner's Facebook casting call, Nov 2026).

**The package:** a diary you watch — pink, ribbons, Sailor Moon x Hello
Kitty energy aimed at a female audience. Intro = the cast as
black-and-white manga drawings over moving pink backgrounds; the
episode pulls into full color.
**The engine:** Dragon Ball Z x Naruto x Sailor Moon x Yu Yu Hakusho —
vibe and cadence, inspiration not imitation.
**The structure:** the side characters ARE the show. The main character
is a mystery who appears sometimes. Her seat is OPEN (owner casts her).

## Cast (living record: `docs/CAST.md`; latest owner ruling wins)
- **Tammy Fudo** (#1, production shorthand only) — the main character and
  the inspiration for the show. Mystery lead; appearances are parasocial
  (diary pages, glimpses). The intro is centered on her.
- **Janae Vanenburg II** (#2) — opposite presence pole; enters around
  episode 5. Her belt-buckle art is the show's SECONDARY language (logos,
  props, transitions — never character faces).
- **FREAKYT** — supporting; a real supporter of Janae's. No design sheet yet.
- **Quezada Christopher** — Stand user: blue + red spectral light-bodies
  (cape-jones afterglow tech cited as the effects source).
- **OZZIE BLACKHEART** (production name Dion Blackhart) — forms: BASE
  (durag) -> #BEAUWAY (wigged) -> #DEADBEAU (zombie). Black-blood law.
- **Montray Brooks** — the skateboarder (#universityofskate).
- **Boochie Boo** — Team Rocket-style comedic-relief anti-hero.
- **Terico Vega** — the refined one. No drag (owner correction).
Nick Morton and Waco Jones have lead files + refs; no character specs yet.

Docs: `docs/BIBLE.md` (the show's laws — read first), `docs/VISION.md`,
`docs/CAST.md` (living roster), `docs/WORK-LOG.md`,
`docs/production/RESTORE-881151F.md` (restore of designs deleted in 881151f).
Photos: `cast-refs/`. Locked sheets: `designs/`.
Mirror: casting also logged in mhvnsnt/mguide; this repo is the show's home.

## Run from a fresh clone

```sh
# Studio handbook (pipelines, new episode, toolchain restore):
#   docs/STUDIO-HANDBOOK.md
#   python3 tools/new_episode.py 2
#   ./toolchain/REASSEMBLE.sh --download --install   # exact Blender/Krita/Tahoma/Rhubarb pins
./setup_toolchain.sh          # discovers box tools, creates .venv, installs requirements.txt
# optional: ./setup_toolchain.sh --download-dcc   # Blender 5.2.0 (if missing), Tahoma2D 1.6.3, Krita 6.0.4, Rhubarb 1.14.0
.venv/bin/python production/agent-studio/validate_characters.py
.venv/bin/python production/agent-studio/voices/validate_profiles.py
.venv/bin/python production/agent-studio/pipeline/smoke_test.py
```

CI (`.github/workflows/ci.yml`) runs those three tests on every push/PR.
MiniMax H3 Image weights live on release `models-minimax-h3-w4a8-v1`;
reassemble with `models/REASSEMBLE.sh --download`.


## First cut — CUT 001R

Episode 1, CUT 001R v1: Tammy, colour-reveal performance. 4.00 s, 96 frames,
24 fps, 1920×1080, character animation on twos (48 cutout-puppet exposures,
not 48 newly inked genga). Layout follows `episodes/ep01/storyboard-e-konte-v1.md` §2.

```sh
python3 tools/cuts/build_cut.py cut001r
```

Output lives in `episodes/ep01/cut001r-tammy-puppet/cut001r-v1/`
(`dreamgirl_ep01_cut001r_v1.mp4`, `frames/`, timesheet, check frames,
PROVENANCE.md). Requires Blender (discovered by `./setup_toolchain.sh`).
See that folder's NOTES.md and PROVENANCE.md for honesty labels
(CUTOUT_PUPPET, SINGLE_ANGLE, MISSING_CLIP, SYNTHESIZED_STAND-IN, DERIVED_LIDS).
The pieces-v2 kit head is not used. Tammy's face is never AI-generated.
