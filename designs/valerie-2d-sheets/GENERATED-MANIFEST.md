# VALERIE BARE-BODY CHARACTER SHEETS — GENERATED MANIFEST
Lane: successor to c2ea4eb6 (interrupted 01:11 CT 2026-11-13). Workdir: ~/workspace/_valerie-basebody-sheets-20261112/
Owner order 2026-11-13 01:07 CT: proper Valerie bare-body CHARACTER SHEETS like Tammy's and Janae's Wave 1 sheets (multi-view layout on one sheet, piece-based), rejecting the R2 views and v1/v2 sheets.

## VERDICT: NO USABLE ART LANDED — HORDE ROUTE CLOSED (8 jobs, 0 usable)
Every file under generated/ is EVIDENCE ONLY, marked UNUSED. Never present as art, never use as conditioning/reference for the next route. The full per-job record (prompts, negatives, denoise, seeds) is in CHECKPOINT.md's JOB LOG table.

| File | Job | View | Result (own-eyes) |
|---|---|---|---|
| front-v1.webp (21,456 B) | c4e39a78 (Grapefruit, seed 3896393518) | front | FAIL — coherent figure but eyes drawn, bat-wing accessories, no teeth, arms hidden. |
| front-v2.webp (262,990 B) | ffca7f22 (WAI-ANI, seed 91681778) | front | FAIL — NULL OUTPUT, pure static/noise, no figure. |
| front-v3.webp (17,516 B) | bda4eecb (Grapefruit, seed 3503479556) | front | FAIL — fused double body, extra heads/arms, no mouth/teeth, straight hair. |
| front-v4.webp (24,310 B) | 6aadf322 (Grapefruit, seed 1128247094) | front | FAIL — THREE figures; wrong skin (one green), no teeth. |
| threequarter-v1.webp (30,986 B) | 66e6475b (Grapefruit, seed 4166775911) | 3/4 | FAIL — THREE figures, blank faces, black-triangle censor remnant. |
| side-v1.webp (12,344 B) | 19ead137 (Grapefruit, seed 3946897808) | side | FAIL — 3/4 back, not side; merged breast/buttock ball, missing arms, floating black ball. |
| back-v1.webp (20,708 B) | 45499ad3 (Grapefruit, seed 3881900632) | back | FAIL — TWO figures; left has horns+tail, right pale white-haired front. |
| front-v5.webp (14,304 B) | 5eab48b4 (Grapefruit, seed 4194697233) | front | FAIL — single figure (triptych cured) but skin near-black, straight hair + ear/horn shapes, eyes drawn glowing orange, no teeth, bell-sleeve remnants. |

## WHAT THE RUN PROVED
- Prompt fix that WORKED: dropping "character design sheet" + adding "solo, one single woman only, 1girl" cured the multi-figure outputs (v5 is a single figure). Keep that fix for any future text-prompted route.
- What did NOT work: Horde img2img (Grapefruit Hentai / WAI-ANI-NSFW-PONYXL) cannot hold Valerie's likeness locks — skin tone, curly hair, eyes-never-drawn, yaeba teeth. Do NOT re-run Horde for her.
- Hair of record (CORRECTION): the brief's gloss said "long straight" — WRONG. All 3 approved portraits + both r2 frames show LONG VOLUMINOUS WAVY/CURLY black hair covering the eyes. Build to the portraits, not the gloss.
- No side-view source exists anywhere: the r2 clips are 2.5–4s, front/back only. The side view must be model-rotated or drawn from the front/back anchors.
- Layout model: Janae's full sheet (designs/janae-basebody-full-sheet-v1.jpg) — 4-view bare turnaround + Panel 01 head plates + Panel 02 modular hair + Panel 03 deconstructed pieces.

## FILES STAGED HERE
- CHECKPOINT.md — full lane record (brief, rejections, study, job log, verdicts, next step).
- tools/horde_img2img.py — Horde img2img client (kept for the record; route closed for Valerie).
- leonardo/ — Leonardo.Ai CONNECTOR.md + HOW-TO.md + leonardo_api.py (NEXT ROUTE — see below).
- generated/ — the 8 evidence files + per-job logs above. UNUSED, evidence only.
- sources/ NOT staged — portraits already on main (designs/valerie-portraits/), r2 clips on branch cuts/valerie-007, frames extracted from those clips in the workdir sources/frames/.

## OPEN ROUTES (next step — needs a step this lane cannot take from the VM)
1. Leonardo.Ai web app, free tier, Character Reference (leonardo/HOW-TO.md): portrait-1 as master, Mid strength for turnaround views. Needs a browser/phone session — parent browser task or owner's phone. API needs a paid key — no card without the owner.
2. Gemini reconnect (custom.google-gemini returns 403) — parent's call; presents a secure card to the user.
3. Built-in generator: NOT retried — the bare-body refusal class is proven by 6 sibling lanes; rewording/bypassing a refusal is banned.

## NEVER REUSE
- R2 views (branch basebody/valerie-2d-r2, commit 33cbd9db) — rejected by the owner.
- v1/v2 sheets (designs/valerie-basebody-v1.jpg + v2.jpg) — rejected, deleted from main.
- Any file under generated/ in this directory — all 8 failed their own-eyes gates.

## ROUND 2 (quality loop run 17, 2026-11-13 ~02:30–03:00 CT) — SHEET ASSEMBLED, HEAD PANEL OWED
Method: composition-first — PIL-assemble the Janae-layout sheet from the PROVEN
round-1 views (pulled via GitHub API from basebody/valerie-2d-r2 @ 426bc60a),
generate ONLY the missing pieces by the proven single-view Horde method.
Delivered: designs/valerie-2d-sheets/valerie-basebody-full-sheet-v1.jpg (2048×1560).
Full record: MANIFEST-R2.md. Jobs:
- headpanel-v1 (d05eb07f, Grapefruit, denoise 0.45): FAIL — teeth/fangs hold, eyes drawn + elf ears + straight hair.
- headpanel-v2 (d651c13d, Grapefruit, denoise 0.35): FAIL — teeth/fangs hold, eyes drawn + elf/cat ears again.
- Qwen-Image-Edit fallback (one try): FAIL, no image — free GPU quota out (240s > max allowed).
- side-v1 (9834503f, Grapefruit, denoise 0.35, from c3-f48): FAIL — side profile but black-silhouette skin + bent-over pose.
Horde single-view CLOSED for the head panel (same failure family twice). Generation
stopped per the stop rule; head panel = single owed piece.
