# TIMESHEET TEMPLATE — how to fill it

**Source spec:** STUDIO-STRUCTURE.md §3.3; FREE-TOOLS.md §3.2.
**Generator:** `make_timesheet.py` — `python3 make_timesheet.py <CUT> <SECONDS>`
writes `timesheet-template.csv` (144 rows = 6s @ 24fps per page, bold line every
24 rows = one second, page-break marker rows between pages).

## The rules (not suggestions)

1. **One row = one frame. 24 fps.** Cut length is written as seconds+frames
   (e.g. 5+06 = 5 seconds + 6 frames).
2. **Genga column starts AND ends on a keyframe.** Rows 1 and N are marked KEY
   in the template. A cut whose genga column does not start and end on a key
   does not enter production (template H3).
3. **Keyframes = circled numbers, guides = triangles, in-betweens = tick marks,
   hold = long straight line** — in the CSV, write KEY / GUIDE / INB / HOLD in
   the Genga cell. The Tahoma2D X-sheet shows the same marks graphically.
4. **Layer columns A, B, C, FG, FX.** A is closest to the background. Each cell
   names which drawing of that level shows on that frame. A hold is the same
   drawing number repeated across frames.
5. **Camera column** carries the camera move in field language
   (e.g. "12 field to 7 field, 2 north 3 east") — the move is executed in
   satsuei, never painted into the BG.
6. **SFX/dialogue column** carries the sound cue or the loose dialogue idea for
   that frame. For Dream Girl, dialogue here is a LOOSE IDEA only — the final
   lines come later, after the episode is seen (STUDIO-DEEP-DIVE.md §1).
7. **Sheet number** is the page (one page = 6 seconds = 144 frames).

## Paper record vs live X-sheet

- This CSV is the PAPER record. It lives in the cut's `00-pre/` folder
  (`timesheet.md` / `timesheet.csv`) whether the cut is drawn in Tahoma2D or
  Blender.
- The LIVE timesheet is the Tahoma2D/OpenToonz X-sheet (FREE-TOOLS.md §3.1):
  columns hold levels, rows are frames, a cell names which drawing shows.
  The Tahoma2D PDF export is the preferred paper source when the cut lives
  there.
- A spreadsheet does not drive anything. Someone translates it into Blender
  keyframes / Tahoma2D cells by hand, and the translation is checked against
  this file at H3.
- Blender's Dope Sheet is NOT a timesheet (keyframes on tracks, not a
  per-frame exposure grid). Do not call it one.
