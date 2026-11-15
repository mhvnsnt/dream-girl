# CHECKPOINT — CUT 109 fill lane (BOOCHIE, THE DARK POLE) — 2026-11-15
Workdir: ~/workspace/_cut109-fill-20261115/ (QUOTA-BLOCKED at lane start — all /home/hatch writes fail Errno 122 despite 28G free; working copy in /tmp/_cut109-fill-20261115/ until the wall clears, then move in)
Staging target: ~/workspace/_panels-fill-20261114/repo on branch cuts/panels-fill
  → episodes/ep01/cut109-boochie-dark-pole/ — commit + push, NO MERGE, no PR.
Report back to coordinator (parent) only — do NOT deliver to owner directly.

## CUT (storyboard-e-konte-v1.md § CUT 109, manga p.10 panel 2, P-029)
18s | 432f @24fps | 1920x1080 | twos. FIRST DARK-POLE CUT.
- Night. Boochie under a streetlight, dragon-pattern jacket catching the light, pitching the same scheme (rhyme of CUT 104, day) — lighting is the DARK POLE: Tokyo Ghoul / Psycho-Pass-style 2D darkness, deep drowned-out darks, colours swallowed by shadow, hard dramatic light on glasses + grin. Street black except a single lit window. Shadow stretches long and WRONG (Ito edge — too many fingers; deliberate drawing choice, flagged F-05/A-07, not a mistake).
- Camera: MS, low angle, slow push-in (darkness closes in; BG darkens 10% across the cut — GRADE move in satsuei, not a lighting change on the character).
- Timing: Pitch f1–288 (fast schemer mouth shapes); shadow stretches f289–384 (twos); grin in the dark f385–432 (hold + glint layer).
- Line [PH]: "night's when the story sells itself. you just gotta be standing there when it does." VOX-BOOCHIE slick, slower at night, conspiratorial, cackle held back; in f1–288.
- SFX: streetlight hum f1–432 (low, synthesized stand-in, disclosed).
- Notes: NO buckle language. Drawings: 216 on twos for 432f, 12 drawings/sec minimum, MEASURED.

## KONTE RECONCILIATION (gate note)
Konte §7 table lists CUT 109 as 160 + 16 FX = 176 drawings. 176/18s = 9.78/sec — BELOW the 12/sec house floor (MUSE-OPERATING-RULES: minimum on twos = 12 unique drawings/sec). This pack follows the lane brief: 216 unique drawings = 12.00/sec. Logged, not silent.

## RULES (binding, read)
- [x] skills/dream-girl-scene-builder/SKILL.md (chain: idea→shots→timestamps→camera→actions→dialogue→references→prompt)
- [x] docs/BIBLE.md (dark pole = Junji Ito detail + Tokyo Ghoul/Psycho-Pass 2D darkness/lighting vs bright washed pastel Sanrio; STYLE ONLY, never cyberpunk/future)
- [x] docs/CAST.md (Boochie: tall afro, glasses, chains + cross pendant, dragon-pattern jacket, crossbody pouch; Sharp slick-pimp x Afro Samurai x Eddy schemer x yakuza flash; Team Rocket-style comic-relief villain, secret anti-hero; NO full-body photo exists — full body is extrapolation)
- [x] docs/production/MUSE-OPERATING-RULES.md (no still-pan; min twos; keys→douga→BG→effects→satsuei)
- [x] docs/CAST.md Boochie anchors (from CUT 104 PREPRO, verified): tall afro/mohawk shaved sides, clear-frame glasses, light mustache + chin scruff, layered chains + cross pendant, black-and-pink dragon happi over black hoodie, crossbody pouch, light-brown skin LOCKED, slim lean build. Face close-up v1 = DEFAULT likeness (owner APPROVED 2026-11-10 16:46 CT). Body/outfit sheet v1 APPROVED (owner ❤️ 2026-11-10 21:15 CT; printed "6'1"" is generator-invented, NOT canon — never cited).
- [x] CUT 104 GATE-REPORT.md + NOTES.md (same character, same pitch, day version — rhyme source)
- [x] CUT 107 GATE-REPORT.md (Horde 1 attempt blocked → built-in; /tmp staging under quota wall; JPEG q85 stills under /tmp)
- [x] CUT 108 CHECKPOINT.md (threes-vs-twos floor lesson; /tmp staging; fresh-request rule on output-write failure)
- [x] CUT-SPEC-TEMPLATE.md + TIMING-STANDARD.md (twos default, 12 drawings/sec floor, no interpolation, tweening only)
- GAP (standing, logged): docs/production/PREPRODUCTION-PIPELINE.md DOES NOT EXIST in the repo (re-verified by CUTS 102–108 lanes). Pre-pro built from CUT-SPEC-TEMPLATE + konte + TIMING-STANDARD instead.
- NEVER: interpolation/AI inbetweeners (ToonCrafter/AnimeInbet/EISAI/RIFE banned); Blender renders in cut; PIL composite frames; square crops; puppet rigs (none approved); stills with pans/zooms; hand-tooled shortcuts. One camera, one angle, one lighting direction shared by BG + key.
- SHOW-HIM-EVERYTHING: rejected/unused cells RETAINED, listed in DIFF-REPORT.
- FREE ROUTES ONLY: Horde first (r2:false, nsfw:true; 512x512 proven; 403s over 854px), built-in generation fallback (CUT 101 v4 method). Gemini 403 — do NOT use. Never a purchase list.
- ENVIRONMENT: quota wall flickers Errno 122 — retry until grep-verified; shell builtins (printf) when python writes fail; compute in /tmp, move in after wall clears. Media local_path webp can be phantom — recover via CDN URL in JSON sidecar, convert to PNG for cropping. If a generation fails on output write (Errno 122), do NOT repeat that exact request — fresh request with output_dir = workdir root, then move results in. Sparse checkout: run `git sparse-checkout add episodes/ep01/cut109-boochie-dark-pole` in the worktree before staging (may be quota-blocked — retry).

## METHOD (GENERATED WAY, CUT 101 v4 / CUT 104)
Separately generated 2D drawings, each its own generation, conditioned on Boochie's official spec/sheet as likeness-only reference, eye-gated, no interpolation. Keys first (genga), then douga grids of 12 cells, then BG plate, effects (streetlight hum glow, shadow stretch, glint layer), satsuei (fit-within-1080 over blurred self, JPEG stills, ffmpeg image2 @24fps, crf 18; BG grade darkens 10% across the cut on the blurred-surround layer + vignette mask on full-bleed keys — character untouched).

## PIPELINE / PROGRESS
- [x] Step 0: CHECKPOINT.md created (in /tmp until quota clears); required docs read (see RULES above).
- [x] Step 1: PREPRO.md (konte/layout/color script/timesheet, gated) — PASS (self-gate, lane lead). Own-eyes ref check: face-ref v1 PASS (2026-11-15).
- [x] Step 2: Horde ONE real attempt (512x512 A1 grid) — BLOCKED. Submitted id=6121b5b9-0753-4ecc-acde-d4c59b0f70a8, kudos 6.0, Animagine XL 3.1, queue 394→282, wait ~600s+, TIMEOUT at 180s, no file. Route-switching law → built-in generation (CUT 101 v4 method). SFX streetlight hum DONE (sfx/streetlight-hum-18s.wav, 18.000s ffprobe-verified, make_hum.py).
- [x] Step 3: Keys K1–K4 (built-in generation, eye-gated at full size) — ALL PASS.
- [x] Step 4: Grids A1–A13, B1–B5, C1–C3 (20 grids) + BG plate — all generated + eye-gated. Verdicts in FRAME-MAP.md. Mixed layouts: A5/A7/A11 4×3, A10/B2 4×4, C1 3×3. A8 soft pink gutters measured at lowered threshold + overlay-proved.
- [x] Step 5: True-boundary detection per grid + crop (crop109.py). C1 first mis-cropped 5×3 (35px gutters beat the 30px pair gap) — caught, fixed to pre-merged centers, re-cropped 3×3, contact-verified. Contact sheets a5/a8/a10/c1 own-eyes clean (no seams).
- [ ] Step 6: SFX hum done. Assembly RUNNING in workspace workdir (moved from /tmp after tmpfs filled at still 206/216; stills now q95). Next: ffmpeg encode 432f → diff report → gate report → stage + push.
- [ ] Step 7: GATE-REPORT.md + NOTES.md + PROVENANCE.md + README.md + SHA256SUMS + timesheet.csv; own-eyes check frames.
- [ ] Step 8: Move workdir into ~/workspace/_cut109-fill-20261115/ when quota clears; sparse-checkout add; stage to worktree branch cuts/panels-fill; commit + push (http.postBuffer=524288000 if push fails); NO MERGE, no PR.
- [ ] Step 9: Report back to coordinator with gated pre-pro pack, measured drawings/sec, finished cut path on branch, all disclosures.

## DRAWING BUDGET (216 unique, 12.00/sec)
- Beat A PITCH f1–288 (144): K1 f1 + A1–A12 grids (144 cells; K1 replaces A1c01, A1c01 spare).
- Beat B SHADOW STRETCH f289–384 (48): K2 f289 + B1–B4 grids (48 cells; K2 replaces B1c01, B1c01 spare).
- Beat C GRIN IN THE DARK f385–432 (24): K3 f385 + C1–C2 grids (24 cells; K3 replaces C1c01; K4 f431 replaces C2c12, C2c12 spare).
- Generated: 4 keys + 216 cells + 1 BG plate = 221 generations; slotted 216; spare 4 cells.
- Beat C "hold": grin POSE holds, glint + light shimmer change every drawing — 24 unique drawings, no repeated exposure (movement gate + 12/sec floor both hold).
- VOX-BOOCHIE: MISSING_CLIP (voice ref TBD — no held voice reference; lines are [PH]).
- SFX: streetlight hum f1–432 — SYNTHESIZED_STAND-IN owed at assembly (low hum, provenance logged).
