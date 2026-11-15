# NOTES — CUT 110 TERICO, THE SONG

Lane notes, 2026-11-15. The full record is CHECKPOINT.md; the gate verdict
is GATE-REPORT.md; the slot map is FRAME-MAP.md; the measured diffs are
DIFF-REPORT.md.

## What happened, in order
1. Pre-pro pack written and self-gated PASS (konte/layout/color script/
   timesheet skeleton; 3 keys + 22 grids = 267 generated, 264 slotted,
   3 spare — the spare count moved during gating; final: 262 unique used,
   17 unused, 1 spare c1c01).
2. Horde attempt 1 BLOCKED (HTTP 403 KudosUpfront, 24.19 kudos for a
   1344x768 request). Route-switching law -> built-in generation, 26 calls.
   Gemini 403 — not used. No purchase, no card.
3. Generation: 3 keys + 23 grids (22 + A1 v1 re-do) + 1 BG plate. All
   eye-gated at full size vs the locked Terico v3 sheet + face close-up v1
   + real photo (leather jacket + bow tie).
4. Crop: all 23 grids on TRUE detected borders (pair gap 35 — the border
   pairs are 31px apart, CUT 109's gap 30 missed them). Manual lines: b2
   (no detectable borders — even 4x3 division), b4 (outer top/left edges
   estimated from siblings — the vinyl touches the frame edge), b5 (right
   edge = image edge). Contacts b2/b4/b5/a5/c2 eye-checked: NO seams.
   276 cells. Disk quota wall flickered once mid-crop (Errno 122 at b1) —
   retried, nothing lost.
5. Frame map: Beat A grid order; Beat B angle-ordered (U->R45->R90->X->
   L135->L90->L45); Beat C smile arc (c1->c2->c4 peak->c5->c3->c6).
6. Assembly: 262 stills (JPEG q95), 528 frame links, image2 fixed 24fps,
   crf 18, exactly 528f, no -shortest. Quota wall flickered again at still
   s124 — retried, 262/262 done. Service restarted once mid-retry (a
   duplicate exec was sent by mistake); state checked on disk, resumed.
7. Diff: intra 266/266 ~0%, boundary 261/261 real changes, 0 near-zero.
   Flash bar fails at f241 (37.88%, the cutaway cut) and f245 (22.76%,
   key->cell settle) — both single beat-boundary steps, no strobe.
8. SFX: crackle 6s + murmur 6s synthesized (no library pull). First mux
   with -itsoffset collapsed both clips to 0-6s — caught by per-second RMS
   check, rebuilt with adelay, re-verified (silence 0-10s, crackle 10-16s,
   murmur 16-22s).
9. Own-eyes gate on 10 frames from the DELIVERED mp4: PASS-WITH-NOTES.

## Decisions worth remembering
- Beat B is angle-ordered, not row-major. Row-major would have read as
  jitter (the generator's angles jump around inside each grid). The
  angle-sorted pass reads as a slow stepped turn.
- K2 stays full-bleed even though the f245 reframing step costs the strict
  flash bar. Shrinking K2 to cell framing would have gutted the CU.
- A10's B&W wash is slotted at the beat end (line lands quiet), not cut.
  It reads as a deliberate manga-wash landing, and cutting it would have
  cost the beat a drawing.
- The two holds land at the turn's natural beats (K2 settle, upside-down
  peak) — never mid-sentence, never mid-smile.

## Open items (not blockers for this cut)
- VOX-TERICO still MISSING_CLIP. When a Terico voice reference lands, the
  line ("this one's for the girl nobody knows — and everybody knows.",
  f1-240, [ASSUMED] wording) needs a v2 mux.
- If the owner wants the Beat B turn smoother, the fix is a targeted
  re-generation for the missing 135deg intermediates — not interpolation.

## ROUND 1 (2026-11-15, quality-loop run 109)
- The three run-109 gaps are fixed and re-measured (see GATE-REPORT.md).
  Nothing else in the cut moved: K1/K2/K3, all v1 A1–A9/C1–C6 cells, the
  261/261 real boundary changes, the f241 hard cut, and the SFX placement
  are all untouched and re-verified.
- Generation lottery log: a10 needed 2 tries (r2 framing pop, r3 clean);
  b7 needed 3 tries (v1 mirrored, r2 label too large, r3 chirality+scale
  right). The chirality lock ("cross under her LEFT eye = RIGHT side of
  the label") only held when stated explicitly; the scale lock ("label
  about two-fifths of the panel height") only held when stated numerically.
  Both are now prompt patterns for future label work.
- Render lesson (new, for all cuts): cropped cells carry panel-border
  slivers on all four sides (border pairs straddle the crop lines). The
  v1 pillarbox render hid them; any full-bleed render exposes them as
  full-height lines. Fix: trim ~14px per side in render_still before any
  fit/crop. The A/C pillarbox renders had the same slivers at the frame
  edges (visible in v1's f528) — trimmed there too.
- Quota wall: live 02:32–~09:00 CT, every /home/hatch write failed. The
  round ran entirely in /var/tmp + /tmp and staged only after the wall
  cleared. Nothing was deleted to make room, per the brief.
