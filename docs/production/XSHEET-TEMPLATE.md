# XSHEET — EP## SCENE ## (<location>, <time>: <beat arc>)

Filled example for TIMING-SYSTEM.md Part 4. Notation per
TIMING-SYSTEM §2.3 (hold ranges, cycle `⟳frames φphase`, BANK lines,
events `@sec / f#`). Sources: frame ranges from the cut's FRAME-MAP
(single source of truth for play order); audio events from the scene
bed's gate record when a bed exists (OWED until it does); system IDs
from the AMB catalogue when it exists.

**How to fill this template (read before writing a row):**

1. Copy this file to `episodes/ep##/timing/XSHEET-EP##-<NAME>.md` and
   fill the header FIRST — scene, fps (24, always), length, cuts,
   panels, frame map, selective-colour type, transition choice.
2. Frame ranges come from the frame map's play order (position N =
   frames 2N−1–2N on twos, or the assembly's measured ranges). If
   sheet and map disagree, THE MAP WINS — fix the sheet, never the
   map.
3. One table per cut. Every cut states: frame range, register
   (scene / calm / credits), rate segments (twos default, threes
   calm, ones action peaks only), holds WITH their moving parts,
   BANK lines, camera moves, selective-colour type, transition.
4. AUDIO column first in spirit: fill it from the bed / VOX-DIARY
   takes before timing picture to it. No bed yet = mark OWED, never
   guess a time.
5. Count honestly: record the cut's measured effective dps (unique
   drawings ÷ seconds) against the 12 dps floor. Below floor is a
   fact to record, not a number to round up.
6. Flags: anything that drifts, is owed, or is a known defect goes
   in the header flags AND in the cut table where it lands. Do not
   fudge a drift — anchor picture to the board, audio to the bed,
   and flag the gap for the animatic lock.

## Header

| Field | Value |
|---|---|
| scene | EP##-SCENE-##-<location>-<time> |
| fps | 24 |
| length | _ s = _ frames (f1–f_) |
| cuts | _ (_ s) · _ (_ s) |
| panels | P-___ · P-___ |
| frame_map | FRAME-MAP-####.md (repo path when landed; lane workdir until then) |
| selective_colour | type (a) / type (b) / non-canon change — per cut, in the cut tables |
| transition | sketch draw-on in / sketch-out / full-colour item on white / stars-symbols / logo card / diary-page family — per cut, in the cut tables |
| bed | BED-[LOC]-[TIME] (file: _) — OWED until beds exist |
| stems | _ — OWED until stems exist |
| finish | −14 LUFS / −1 dBTP (adopted target; gate PASS when a bed is gated) |
| dps | _ unique drawings / _ s = _ dps — BELOW / AT / ABOVE the 12 dps floor |
| flags | **F1** — _ |

Frame ranges (frame map × 24 fps): **CUT ___** f_–_ (_–_ s) ·
**CUT ___** f_–_ (_–_ s).

## Columns (composite order, top first)

FG · CHAR:Tammy · CHAR:Janae · CHAR:Quezada · CHAR:Ozzie ·
CHAR:Montray · CHAR:Boochie · CHAR:Terico · FX · AMB · BG · CAM ·
AUDIO

(Delete the CHAR columns for characters not in this scene. Keep the
order: FG first, BG second-to-last, CAM, AUDIO last.)

## Cut ___ — f_–_ · <beat in a few words>

| Column | Exposure |
|---|---|
| BG | f_–_ `BANK:<plate-id>` / plate ID — H▸plate |
| AMB | f_–_ `<AMB-ID> ⟳<loop-frames> φ<phase>` (loop length + phase; non-looping arcs charted as ARC with span, not a fake loop) |
| CHAR:<name> | f_–_ <rate>: <drawings> — <action>; holds list moving parts (breath, blink, hair/cloth settle) |
| FX | f_–_ `<FX-ID>` — <effect, rate: ones for bursts, twos for arcs> |
| CAM | <move ID + frame range> / H▸locked |
| AUDIO | <bed / VOX-DIARY caption range / SFX spot> — **EVENT @_.__ s / f___** <event> |

## Cut ___ — f_–_ · <beat in a few words>

| Column | Exposure |
|---|---|
| BG | |
| AMB | |
| CHAR:<name> | |
| FX | |
| CAM | |
| AUDIO | |

(Copy the cut table per cut in the scene.)

## Audio events — consolidated (bed timeline when a bed exists; VOX-DIARY / SFX ranges until then)

| @s | frame | Event | Status |
|---|---|---|---|
| _._ | f_ | _ | OWED / gated |

**Reconciliation note (template):** picture follows the frame map,
audio follows the bed. When a bed event label and a board frame range
drift, this sheet anchors each to its own source verbatim and flags
the drift here — when the animatic locks, either the board seconds or
the bed is re-cut, and this sheet is where that decision gets written
down. Events and their order are locked; only their frame addresses
change.

## DPS check (per cut — fill honestly)

| Cut | Frames | Unique drawings | dps | vs 12 dps floor |
|---|---|---|---|---|
| ___ | _ | _ | _ | BELOW / AT / ABOVE |
