# VALERIE BARE-BODY SHEETS — ROUND 2 MANIFEST (quality loop run 17, 2026-11-13 ~02:30–03:00 CT)
Lane: valerie bare-body sheets round 2. Workdir: ~/workspace/_valerie-basebody-sheets-20261112/
Branch: basebody/valerie-2d-sheets (new commit on 043b7c07). No merge, no PR.

## OWNER ORDER
2026-11-13 01:07 CT: "bare body character sheets like we did for Tammy and Janae" —
multi-view sheet layout, teeth (yaeba fangs), right hair.

## WHAT ROUND 2 DELIVERED
- **valerie-basebody-full-sheet-v1.jpg** (2048×1560, 462,758 B) — the FIRST assembled
  Valerie multi-view sheet, Janae-layout: header + FRONT / 3/4 / SIDE / BACK row +
  Panel 01 head plates + Panel 02 modular hair layers + Panel 03 deconstructed
  rig pieces, pink background (240,199,203 sampled from the Janae sheet), labeled.
  Assembled with PIL compositing (layout only — likeness comes from the pieces).
  Script: r2/assemble_sheet.py (re-runnable; head/side panels slot in automatically
  when r2/headpanel.png / r2/side.png exist and pass gates).
- **Pieces (byte-identical copies of the proven r1 views, pulled via GitHub API
  from branch basebody/valerie-2d-r2 @ 426bc60a, blob SHAs verified):**
  - pieces/valerie-base-back.png (1280×1280, 533,563 B) — SKIN-TONE + BODY ANCHOR, untouched.
  - pieces/valerie-base-front.png (640×1280, 422,331 B) — round-1 front, skin matched to back.
  - pieces/valerie-base-threequarter.png (1280×1280, 935,476 B) — round-1 3/4 r1b, no eye visible.
- **Evidence (generated/r2/, UNUSED as art):** headpanel-v1.webp, headpanel-v2.webp,
  side-v1.webp + per-job logs; qwen_headpanel_run.py + headpanel-qwen.log.

## SHEET OWN-EYES GATE (round-2 lane, 02:55 CT)
- PASS as an assembled sheet of the proven pieces: header fits, all four view labels
  present, Panels 02/03 are honest labelled crops of the FRONT + BACK views, no
  invented anatomy anywhere on the sheet, no failed generation staged as art.
- LIMITS (stated on the sheet itself): SIDE VIEW = OWED placeholder (no clean side
  profile); Panel 01 HEAD = OWED placeholder (no teeth/fangs plate); 3/4 crops at
  the knees (feet owed, noted under the label). The sheet is a real Tammy/Janae-style
  layout built from real pieces — but it is NOT a complete sheet until the two owed
  panels land.

## TIER: V2 → V2 (held, not raised)
- Before: V2 (standalone views, no sheet). After: V2 — the sheet layout gap (a) is
  CLOSED (a real assembled sheet now exists), but gaps (b) head/teeth panel and
  (c) side view are still open, and (d) 3/4 knee-crop remains. Weakest phase still
  PRODUCTION. The loop must not re-label this V3: a sheet with two OWED panels is
  not a complete sheet. It IS usable as a working base-body reference (front/back
  full views + hair/piece panels), which the standalone views were not.

## ROUND-2 GENERATION LOG (all own-eyes gated; all FAILED pieces are evidence only)
| Job | View | Source | Denoise | Model | Seed | Result |
|---|---|---|---|---|---|---|
| d05eb07f | head panel v1 | portrait-2 square crop | 0.45 | Grapefruit Hentai | 2112914096 | FAIL — teeth+fangs hold, but EYES DRAWN (glowing orange), elf ears invented, straight hair, pale skin. |
| d651c13d | head panel v2 | portrait-2 square crop | 0.35 | Grapefruit Hentai | 719552803 | FAIL — teeth+fangs hold again, but EYES DRAWN again, elf ears + cat-ear/horn shapes, wavy-not-curly hair, pale skin. |
| Qwen-Image-Edit (HF Space) | head panel | portrait-2 square crop | — | Qwen-Image-Edit | — | FAIL, no image — AppError "requested GPU duration (240s) larger than maximum allowed" (free GPU quota out). One try only, per brief. |
| 9834503f | side v1 | r2 frame c3-f48 | 0.35 | Grapefruit Hentai | (see log) | FAIL — side profile head-to-feet, but body is a BLACK SILHOUETTE (skin near-black), bent-over pose, wavy-not-curly hair. |

## DIAGNOSIS (for the next lane / parent)
- Grapefruit Hentai cannot render yaeba fangs WITHOUT also drawing anime eyes +
  elf/cat ears: both head-panel attempts held teeth/fangs but broke the eyes-never-drawn
  lock at denoise 0.45 AND 0.35. The fangs prompt itself seems to trigger the
  vampire-anime prior. Horde single-view is CLOSED for the head panel (2 attempts,
  same failure family) — do not burn a third.
- Qwen-Image-Edit Space is quota-blocked at time of try (02:46 CT). It may work
  later when quota resets; it is the only free route tried that edits the approved
  portrait directly instead of re-generating it.
- Side view: 0/2 across rounds (round-1 triptych, round-2 black silhouette). The
  model cannot rotate this body to a neutral standing side profile from the back frame.

## STILL OWED (single owed piece per the stop rule: the HEAD PANEL; side view second)
1. Panel 01 head/face plate: defined white teeth + yaeba fangs, broad prominent nose,
   full plump lips, NO eyes drawn (hair covers eyes), long voluminous wavy/curly black hair.
2. Side view: neutral standing side profile, head-to-feet, skin matched to back anchor.
3. 3/4 full head-to-feet (feet currently cropped at knees).

## OPEN ROUTES (parent/owner steps — NOT attempted from the VM, per brief)
1. Leonardo.Ai web app, free tier, Character Reference (leonardo/HOW-TO.md in this
   branch): portrait-1 as master. Needs a browser/phone session.
2. Gemini reconnect (custom.google-gemini returns 403) — parent's call.
3. Qwen-Image-Edit retry when its free GPU quota resets (script qwen_headpanel_run.py
   in this branch, ready to re-run; needs no new code).

## NEVER REUSE
- The 8 round-0 Horde files under generated/ (evidence only, all failed gates).
- generated/r2/headpanel-v1.webp, headpanel-v2.webp, side-v1.webp (evidence only).
- The REJECTED r2 originals (branch basebody/valerie-2d-r2 @ 33cbd9db: original front
  with hand-on-hip + lighter skin, original 3/4 with one eye visible). The pieces
  used here are the ROUND-1 re-generations @ 426bc60a (front r1, 3/4 r1b) + the back
  anchor (same pixels as r2 back, explicitly named the anchor by the round-2 brief).
- v1/v2 sheets (designs/valerie-basebody-v1.jpg + v2.jpg) — rejected, deleted, never reused.
