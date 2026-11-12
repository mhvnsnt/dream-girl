# TIMING SYSTEM — the exposure sheet (xsheet) as a format, wired to douga + Blender/Grease Pencil

**Status:** CURRENT — Dream Girl production standard.
**Adapted from:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`
`show/production/TIMING-SYSTEM.md` (13,032 B) — the xsheet GRAMMAR
(ports) — and `show/episodes/EP01/timing/XSHEET-EP01-SCENE-04.md`
(the filled example — format only). No Mochiichao canon, species,
palette, or text is copied. The example in Part 4 times *our own*
EP01 intro cuts from *our own* frame maps and timesheets.
**Companion files:** `TIMING-STANDARD.md` (the bar the charts must
hit), `timing_rules.json` (machine-readable rules), `XSHEET-TEMPLATE.md`
(blank chart), `../episodes/ep01/timing/XSHEET-EP01-INTRO.md` (the
first filled chart).

House context this wires into:

- **Douga + puppet host: douga (generated frame-by-frame) + Blender /
  Grease Pencil puppet rigs — NOT Tahoma2D.** The xsheet is the
  classic exposure-sheet format as a *format* — fields, notation,
  and discipline. The grammar ports; the tool wiring does not. There
  is no `.tnz` scene, no `tcomposer` render step, no Rhubarb viseme
  route in Dream Girl. The sheet is the human/authored document at
  board and manifest stage; the cut assembly (ffmpeg per the douga
  lanes) is compiled from it by hand until a compiler exists.
- **Project frame rate: 24 fps.** Playback is 24 fps ALWAYS.
- **Audio-first, dialogue-first.** The voice session is the
  performance; animation serves it. House form: per-scene audio beds
  are built first and cuts are timed against them. **Honest state:
  no Dream Girl bed exists yet.** Until beds exist, the AUDIO column
  carries VOX-DIARY caption ranges and SFX cues, marked OWED where
  the take does not exist — never a guessed time. The xsheet's audio
  column is the spine the picture columns hang on, even while the
  spine is still being recorded.
- **Timings lock at the animatic, not before.** The xsheet is where
  the lock is recorded. The frame map (`FRAME-MAP-000A.md` /
  `FRAME-MAP-000B.md`) is the single source of truth for play order;
  the xsheet is timed FROM the map, never instead of it. If sheet
  and map disagree, THE MAP WINS.
- **Likeness standard (owner 22:08 CT, binding):** every character
  traces to the APPROVED portraits + APPROVED images + good clip art
  + good sheets. Selective colour changes palette only, never
  likeness. Every character on a chart traces to an approved
  portrait/sheet — the settei is the model sheet (Tammy V4, Janae
  d45, cast sheets), the own-eyes gate is the sakkan correction pass.

---

## PART 1 — THE TEARDOWN: exposure-sheet grammar

An exposure sheet is a grid: **rows are frames, columns are levels**
(one column per cel/level/layer of the scene), read top to bottom in
time. The animator writes, for each frame row, which drawing of each
level is exposed. Everything in limited animation is a consequence
of that grid:

1. **Hold** — one drawing exposed across many rows. A held level
   costs one drawing no matter how long it sits. The whole economy
   starts here: hold everything that isn't the point of the shot.
2. **Ones / twos / threes** — a moving level gets a new drawing
   every frame (ones: full motion, action beats, camera-critical
   moves), every 2 frames (twos: the TV default for character
   motion — Dream Girl's house floor, 12 drawings/sec), every 3
   (threes: slow, distant, or background-class motion, 8/sec). The
   choice *is* the budget line.
3. **Levels split so only what moves, moves** — head on one level,
   body held on another; mouth as a swap level on the puppet (our
   Blender/Grease Pencil mouth/eye/hand swap frames are exactly
   this); the moving part is redrawn, the rest is a hold with a long
   number.
4. **Cycles** — a short drawing sequence marked to repeat
   (`A-B-C-B` ×n). Banked cycles (walks, shimmer breathes, swirl
   arcs) are drawn once for the show. Our AMB cycle library is this,
   with prime-length loops and phase offsets as the house refinement:
   two cycles in one cut never share a length, and phase is set per
   cut, never copied from the previous cut.
5. **Bank cuts** — whole finished shots re-exposed in later episodes.
   On the sheet a bank cut is one line: the asset ID and its frame
   count — the cheapest cut in the show.
6. **Camera column** — pans/trucks/zooms written as frame-indexed
   moves against the held art: the background moves under held cels.
   Dream Girl's camera moves are the slow truck-in (CUT 000A), the
   Quezada lateral track, and the Ozzie slow push-in — all conveyed
   by framing shift across cells and written on the CAM column with
   their frame ranges. Unmeasured moves are charted as moves with NO
   number claimed (the track/push-in were NOT measured — see
   TIMESHEET-000B).
7. **Audio/dialogue column** — dialogue phonemes, SFX and music cues
   written against frame numbers, because the sheet is the contract
   between the recording and the drawings. In dialogue-first
   production this column is filled *first*.

## PART 2 — FIELD DEFINITIONS (the house xsheet)

### 2.1 Header (one per scene)

| Field | Meaning | Source of truth |
|---|---|---|
| `scene` | `EP##-INTRO` / `EP##-SCENE-##` ID | episode package |
| `fps` | 24 (project standard) | this spec |
| `cuts` | cut IDs + seconds + frame ranges (§2.3) | frame map, locked at animatic |
| `boards` | storyboard panels `P-###` (CURRENT at issue) — the panels this sheet was timed against | `episodes/ep01/storyboard/panels/` |
| `frame_map` | `FRAME-MAP-####.md` — the play-order source of truth | douga lane workdir / repo when landed |
| `selective_colour` | per-cut selective-colour type: (a) background ALL PINK or ALL B&W, CHARACTER full canon colourway; (b) CHARACTER all B&W, BACKGROUND full canon colours or pink; plus non-canon colour changes. Always back to pastel pink + B&W manga | owner 22:09 CT |
| `transition` | per-cut transition choice: sketch draw-on in / sketch-out / full-colour item on white / stars-symbols / logo card / diary-page family | owner 22:14 + 22:15 CT (show language) |
| `bed` | `BED-[LOC]-[TIME]` ID + bed file — OWED until beds exist | cue sheet when it exists |
| `finish` | −14 LUFS / −1 dBTP (ADOPTED TARGET — no bed gated yet) | adopted from the Diamond pull-in; beds owed |
| `dps` | measured effective drawings/sec per cut vs the 12 dps floor, counted honestly from the frame map | TIMING-STANDARD.md §2/§11 |

### 2.2 Columns (left → right = composite order, top-most first)

The sheet records composite order *explicitly*; in the douga assembly
and the Grease Pencil composite the columns become levels in the same
order, and the sheet is the check that the assembly matches the board.

| Column | Contents | Notation home |
|---|---|---|
| `FG` | Foreground overlays (defocus crossings, FG diary-edge strips, torn diary edge) | `FG-…` |
| `CHAR:<name>` | One column per acting character (Tammy / Janae / Quezada / Ozzie / Montray / Boochie / Terico) | drawing numbers per §2.3; settei of record per character |
| `FX` | One-shot drawn effects: sparkle plates, light burst, speed-line burst | `FX-…` + effect asset IDs |
| `AMB` | Ambient motion: swirl arcs, shimmer breathe cycles, pink wash, speed-line drift | `AMB-…` cycles per §2.3 |
| `BG` | Plate / B-roll pair: pink diary plate, B&W manga room plate, pink wash plate | plate ID |
| `CAM` | Camera moves | move IDs + frame ranges |
| `AUDIO` | Bed, stems, VOX-DIARY captions, SFX spots — frame-anchored | caption/SFX ranges; OWED where the take does not exist |

### 2.3 Cell notation

- **Hold:** `H▸<drawing>` spanning a frame range: `f1–24 H▸Q-08`
  (drawing Q-08 held 24 frames — note: the v5 assembly holds Q-08
  12f; hold ranges are how the sheet stays readable: one line per
  exposure segment, never one line per frame). A hold lists its
  moving parts (breath, blink, hair/board settle) or it is dead air.
- **Ones/twos/threes:** a moving segment lists its rate:
  `f1–28 TWOS: L-01…L-07 + IBs (each ×2)` / `f95–105 ONES:
  xov-01…xov-11`. Mixed rates inside one segment must be split into
  sub-segments.
- **Cycle:** `⟳<loop-frames> φ<phase>` after the cycle ID, e.g.
  `AMB-SHIMMER-01 ⟳72 φ+0` — loop length and phase offset come from
  the AMB catalogue (prime, non-commensurate loops; two cycles in one
  cut never share a length). Phase is set per cut, never copied from
  the previous cut — that is what keeps banked cycles from visibly
  synchronising across an episode. Non-looping arcs (the Y swirl,
  24f build → peak → resolve → dissipate) are charted in AMB as an
  ARC with its span, not a cycle — never fake a loop length for one.
- **Bank:** `BANK:<asset-id>` with the frame range; a bank segment
  needs no drawing numbers (the asset *is* the drawings). A bank
  segment is never counted toward a scene's new-drawing volume.
- **Acting overrides ambient:** when a character acts on an element
  that also has an ambient cycle, the AMB column shows `→ ACTING`
  for the overlap and the CHAR/FX column takes the element over.
- **Events:** audio and story events are anchored in both seconds
  and frames: `@5.0s / f121`. Frame = ⌊t × 24⌋ + 1.
- **Caption zone:** cuts carrying a VOX-DIARY diary caption mark
  `CAP` in the AUDIO column with the caption's in/out frames; no
  foreground crossing may intersect the caption zone for those rows.
  Diary handwriting inside the art is illegible by design — no
  invented text is ever drawn in.
- **B&W-manga rule (Dream Girl's Forest-rule equivalent):** in B&W
  manga passages the BG column is a B&W manga plate hold and the
  CHAR column carries full canon colour (selective-colour type (a));
  the inverse (type (b) — character all B&W, background full canon
  colours or pink) is charted explicitly per cut, never accidental.
  The intro ALWAYS comes back to pastel pink + B&W manga and ends
  on the title card (CUT 000F, P-012).

**Tween brackets (Dream Girl's smear-bracket equivalent).** Dream
Girl tweens with clean solid drawings — squash/stretch, overshoot,
anticipation — never interpolation. A tween device is a CHAR-column
entry with the device code in the action note and the bracket frames
marked: [bracket-open] on the clean anticipation frames, the device
peak (e.g. `TW-OVERSHOOT`, `TW-SQUASH`, with its audio spot) on its
frame, [bracket-close] on the settle frames. Composite-stage gate: a
frame-diff pass flags any tween device whose bracket frames are
missing or blended. CUT 000A's worked tween devices: L-01-IB
(anticipation), L-04-IB (squash/stretch mid-swing), L-06-OV
(overshoot), L-09-IB (fan overshoot).

### 2.4 Douga + Blender/Grease Pencil wiring

- One xsheet per scene maps 1:1 to one cut assembly; columns →
  levels in recorded composite order; holds → repeated cells; cycles
  → the banked level with its loop set at the cut's phase; mouth/eye
  swap frames for puppets land on their CHAR column keyed to the
  VOX-DIARY timing (voice first, flaps fitted after — afureko).
- The per-cut manifest fields (frame ranges, register, rate segments,
  holds, bank references, camera moves, selective-colour type,
  transition choice, caption ranges) are generated *from* the locked
  xsheet — the sheet is the human document, the manifest is its
  compiled form. If they disagree, the sheet wins until the animatic
  lock is re-run.
- Assembly: ffmpeg from the frame map's play order (the douga lanes'
  assemble scripts); the xsheet header's frame ranges are the
  assembly ranges. The v5 assembly script enforces the rejection list
  (no replaced/excluded cells in the SEQ) before delivery.

## PART 3 — ECONOMY RULES (the planned-animation discipline, house form)

1. Default character motion is **twos (12 dps — the house floor)**;
   **ones** are spent only on action beats and camera-critical moves
   (the intro has two boarded ones-spends: the CUT 000A sparkle FX
   on ones and the CUT 000B speed-line burst on ones — the spend is
   visible because it is rare).
2. A level that does not change the story in this cut is a **hold**.
   Blinks and weight shifts are micro-motion, not re-draws.
3. Every cycle built for a cut enters the AMB catalogue with an ID
   or it does not ship (no orphan cycles) — BANK-first: MAKE only
   when no banked cycle fits.
4. The xsheet is where reuse is counted: a `BANK:` line is a saved
   build. Konte §7 drawing targets (CUT 000A 176, CUT 000B 220) are
   the volume the charts must account for — honestly, never faked.
5. Dialogue first: the AUDIO column is filled from the scene bed /
   VOX-DIARY takes (which exist before picture lock) and CHAR mouth
   segments are timed to it, never the reverse.
6. **Per-effect timing (owner 22:25 CT):** each effect/motion gets
   the frames IT deserves — quick sparkle a few frames, swirl many,
   transformation many. The chart records the per-beat timing; no
   uniform 3–5f default.

## PART 4 — WORKED EXAMPLE: EP01 INTRO (CUT 000A + CUT 000B) timed

Filled in full as [`XSHEET-EP01-INTRO.md`](../episodes/ep01/timing/XSHEET-EP01-INTRO.md);
summary and the honest flags:

- Intro: "The diary opens" → "The cast, as manga". 2 cuts,
  **assembly 608f = 25.33s** at 24 fps (konte 648f = 27.00s).
  Frame ranges from the frame maps + v5/assembly play orders:
  000A f1–288 · 000B f289–608 (cut-local f1–320).
- Header globals: selective-colour type (a) throughout — Tammy /
  Quezada full canon colour against B&W manga / pink backgrounds;
  transition language sketch draw-on in, sketch-out between scenes,
  pink wash into CUT 000C; finish −14 LUFS / −1 dBTP (adopted target,
  no bed gated yet).
- Columns exercised: BG (pink diary plate, B&W manga room plate,
  pink wash plate), AMB (Y swirl arc, SH shimmer cycle, pink wash),
  FX (X sparkle plates, X-12 light burst, SL speed-line burst),
  CHAR:Tammy (lift/settle/thumb/draw-on), CHAR:Quezada (point arc +
  head tilt), CHAR:Ozzie (grin → wild laugh → head dip), CHAR:Montray
  (rise → handplant → squash → ride out), CAM (slow truck-in, Quezada
  lateral track, Ozzie slow push-in — the last two unmeasured, no
  number claimed), AUDIO (VOX-DIARY caption ranges + SFX "SKRRRT —",
  all OWED as takes).
- **Flag F1 (honest dps):** CUT 000A v5 measures 83 unique drawings /
  12s = 6.92 dps and CUT 000B ≈ 5.25 dps — both BELOW the 12 dps
  floor. The sheet records the real numbers; in-between work toward
  the floor is going-forward work, not a claim.
- **Flag F2 (frame-map home):** the frame maps live in the douga
  lanes' workdirs, not on main yet. The sheet is built from them and
  cites them; when they land on main the sheet's source line updates
  to the repo path.
- **Flag F3 (thumb reset):** S-11/S-12 show the thumb back at the TOP
  of the right page after T-03 ends at the bottom edge — a reset,
  flagged, no lift-back frame added unless the owner asks.
- **Flag F4 (audio):** no beds, no beat map, no gated takes exist yet
  for the intro. AUDIO events below are VOX-DIARY/SFX ranges from the
  timesheets, marked OWED.

## Coverage notes (honesty)

- The xsheet grammar is the standard exposure-sheet format as
  documented in the classic playbook tradition and the Diamond spec
  this adapts; this pass synthesises from the Diamond spec +
  Dream Girl's own frame maps, timesheets, and owner orders rather
  than re-reading donor playbook files directly.
- Douga + Grease Pencil mapping is written against Dream Girl's
  verified facts (24 fps always, twos house floor, douga lanes'
  ffmpeg assembly, rejection-list enforcement). A machine-readable
  xsheet→assembly compiler does not exist yet; the sheet is currently
  a human/authored document compiled into the cut manifest by hand —
  the manifest fields it feeds already exist in spec (Part 2).
- Cycle loop lengths in frames use the AMB catalogue's published
  second-values × 24, rounded; exact frame counts lock when each
  cycle asset is built. The Y swirl arc (24f) and the SH shimmer
  (threes) are charted from the timesheets, not from a cycle
  catalogue that does not exist yet.
