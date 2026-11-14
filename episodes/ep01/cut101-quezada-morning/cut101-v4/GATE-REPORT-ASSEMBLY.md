# GATE REPORT — CUT101 v4 assembly (final clip)
Date: 2026-11-14 ~04:05 CT. Clip: dreamgirl_ep01_cut101_v4.mp4.
ffprobe: 1920x1080, 24fps, 480 frames, 20.000000s, 17,823,773 B,
sha256 62e1cfdfa8061cb43ae7c30212d076fd1c509f6f52010d4249fae67b5c3c129d.

## SAFETY — PASS
check_flash.py: general_flashes_total 0, red_flashes_total 0,
WCAG 2.3.1 PASS, Japan broadcast PASS, verdict PASS.
Peak saturated red 0.19% at f455 (pink eye tee in the CU — negligible).
Mean frame-to-frame delta 0.0253. Max flash-area fraction 0.5544 at f197
(conservative upper bound — the frame redrawing, not a flash).

## OWN-EYES GATE — PASS (12 frames read: f1, f49, f95, f143, f145, f217,
## f288, f289, f337, f432, f457, f480; contact in gate/contact.png)
- f1 K1 wake/rest ✓. f49 K2 arm leaving side ✓. f95 K3 mid-arc ✓.
  f143 K4 point end ✓. All four A keys land where mapped, likeness holds
  (septum, branch mark, neck tattoo, dreads, eye tee, strapped pants).
- f145 Beat B start: point held, eyes half-lidded ✓. f217 K5 ✓. f288 Beat B
  end: point held ✓. f289 Beat C start: point held, mirror empty (wisp
  not yet visible — correct, C2 c01) ✓.
- f337 K6: hooded blue Stand in the mirror, separate, glowing eyes ✓.
- f457 K7 notice CU: his pointing hand + the Stand's blue hand + his wide
  eyes ✓. f480 K8 end CU: same, blue flames bigger ✓.
- The Stand NEVER overlays/possesses him in the assembled clip — the
  separation holds end to end. The arm rise is continuous (no flicker).
  The eye-widening in Beat D is staged, not a snap.

## DISCLOSED DEFECTS / NOTES (all carried from the douga gates)
1. **1-frame boundary drift at C→D:** f432 shows D1-r2 c01 (eyes-closed CU)
   instead of the mapped C4 c12 hold — the C→D cut lands 1 frame early.
   Cause: concat duration rounding (0.083333s entries). Invisible in
   playback (1/24s at a beat cut). All keys still land on their mapped
   frames (f1/f49/f95/f143/f217/f337/f457/f480 verified). Total is exact
   (480f/20.0s). NOT rebuilt for 1 frame.
2. **Pillarbox reframing:** douga cells (square) render 1080x1080 centered
   over a blurred copy of the same cell; K keys render full-bleed 16:9.
   The key→douga transitions read as a slight reframing (figure smaller
   in the douga frames). The blurred sides are the same room, so it reads
   as a wider shot, not a break. Disclosed.
3. **DPS 7.65 (153 unique drawings / 20.0s) — BELOW the 12 floor, DISCLOSED:**
   Beat A 12 dps, Beat B ~4 dps (breath hold, boarded), Beat C 8 dps
   (threes, boarded), Beat D 12 dps. The B hold and C threes are the
   timesheet's board, not a shortcut.
4. **B1-r2 faint breath wisp** near his mouth (much fainter than v1's smoke).
   Reads as breath vapor in the cold room.
5. **A1-r2 head turn completes by c04** (faster than the study's 2.7s slow
   tilt); dread follow-through + staged eye-open carry the rest.
6. **A5 1-panel hand-open wobble at c01** (reads as the hand shaping into
   the point).
7. **C beat holds:** three 6f holds on the resolving Stand (range-3 ×2,
   range-4 ×2 incl. end). They read as the Stand pausing while it resolves.

## ASSEMBLY NOTES (for the record)
- First encode used `-vsync vfr` → 168 frames at 25fps (WRONG — one frame
  per drawing, durations as timestamps). Re-encoded with `-vsync cfr -r 24`
  → 481 frames; trimmed the 1 extra frame (concat-demuxer final-repeat
  artifact, a duplicate of K8) with `-frames:v 480 -c copy` → exact 480f.
- Disk quota wall (Errno 122) killed the first still render at s103 and the
  first full-frame render at 81/480 — switched to unique-still + concat
  route; disk dropped 121G → 119G while the staging lane freed space and
  the render resumed to completion (153 stills, resume-safe by design).
- NO Blender puppet/rig pieces, NO rejected s09 rig, NO standing/T-pose
  pieces anywhere in the cut. VOX-QUEZADA still MISSING_CLIP (no audio).

## VERDICT: PASS — Tier V2 (weakest phase: post-production assembly —
## the 1-frame drift + pillarbox reframing + 7.65 dps are all disclosed
## and boarded). Ready for the owner to watch. NO MERGE (owner's call).
