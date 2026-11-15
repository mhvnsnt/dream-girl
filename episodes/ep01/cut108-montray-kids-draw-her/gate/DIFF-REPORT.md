# DIFF REPORT — CUT 108 (MONTRAY, THE KIDS DRAW HER)

Show-him-everything: every generated grid and cell is retained in `grids/` — nothing silently discarded. This is the honest read on what passed, what failed, and what was banked but not used.

## Grids (30 generated, 1792x1344 webp, 4x3, 12 cells each — except G11, 1920x1280)

| Grid | Result | Notes |
|---|---|---|
| G01 | 0/12 FAIL | Duplicate Montray; blue-haired girl-kid / Tammy-as-kid bleed |
| G01-r2 | 8/12 | c01,02,03,05,09,10,11,12 slotted (A) · c04,c06,c07,c08 FAIL blue scribble on boy's face · c12 spare |
| G02 | 0/12 FAIL | Same bleed; girl blue hair + cross on her own face; structure right |
| G02-r2 | 3/12 | c01,02 slotted (A) · rest FAIL blue bleed onto Montray's dreads/cap + boy's hair, growing across grid · c12 spare |
| G03-r2 | 7/12 | c01,02,04,05,07,08,11 slotted (A) · c03,c10 FAIL mark on girl's face · c06,c09,c12 FAIL boy blue hair |
| G04 | 12/12 PASS | Montray leans in, cap shadows eyes, grin softening; kids look up; drawing complete w/ necklace + plus mark → **Beat B** |
| G05 | 0/12 | Boy BLACK-hoodie family; c03 face mark, c07 duplicate girl, c09–11 Montray blush/praying drift — banked as a family, never mixed in |
| G06 | 12/12 | BROWN-hoodie family — banked spares only |
| G07 | 12/12 | GREY-hoodie family; kids look up, Montray grin softening — best lean-in acting so far — banked spares |
| G08 | 12/12 | GREY family; kids hold up page, Montray leans in studying it — Beat B acting — banked spares |
| G09 | 5/12 | c01,04,05,08,12 slotted (A) · rest FAIL blue eye-rings on kids' faces |
| G10 | 6/12 | c01–04,09,12 slotted (A) · c05–08 blue on girl, c10 scribble over girl's head, c11 floating scribble · c09 spare |
| G11 | 10/12 | Montray draws WITH the kids — clean + charming · c02 boy out of frame, c05 plus on girl's cheek FAIL · c03,c07 pink crayon smudge on girl's cheek = PASS-WITH-NOTE |
| G12 | 12/12 PASS | Kids hold up finished page — blue crayon face w/ plus mark + necklace + pink cheeks, consistent; Montray leans in, grin softening → A late |
| G13 | 7/12 | c01,02,05,09,11,12 slotted (A) · c03–04 boy wears Montray's cap, c07 boy scribbled over, c08,c10 scribble on Montray's jumpsuit/cap · c06 tiny blue mark on jumpsuit = PASS-WITH-NOTE, spare |
| G14 | 4/12 | c01,03,05,09 slotted (A) · rest FAIL boy flips to second girl |
| G15 | 10/12 | Kids look up, Montray points at drawing, grin softening — Beat A→B bridge · c03,c09 kids-only cutaways = spares → **Beat B** |
| G16 | 12/12 PASS | Close on the page, drawing grows stroke by stroke — late-Beat-A push-in → A late |
| G17 | 9/12 | c01–06,08,09,12 slotted (A) · c07,c10,c11 FAIL blue cheek marks on boy |
| G18 | 12/12 PASS | Kids laughing + pointing, Montray thumbs-up, big grin → A late |
| G19 | 12/12 PASS | Kids hold up page, Montray leans in studying it — chin-rub, grin fading into curiosity · c01–03 → A late · c04–12 → B spares |
| G20 | 12/12 PASS | Close on page, face grows circle → smiley → blue scribble → necklace → pink cheeks; "hair" becomes a blue sunburst halo in rows 3 — childlike, disclosed → A late |
| G21 | 12/12 PASS | Drawing grows; cheek smudges on c06–08/c10–12 = PASS-WITH-NOTE → A |
| G22 | 12/12 PASS | THE acting beat — grin fades across the grid, kids look up talking → **Beat B** |
| G23 | 0/12 | Acting perfect (chin-rub curiosity) BUT a plus mark bled onto Montray's cheek in EVERY cell + pink plus on girl's cheek — retained as spares |
| G24 | 12/12 PASS | Montray points, grin → thoughtful → warm smile → **Beat B** |
| G25–G28 | 0/48 — NO FILES | **Beat C ECU grids: all failed on output write (quota wall). See GATE-REPORT §7. Nothing to show — the failure is the report.** |
| G29 | 12/12 PASS | Kids draw, Montray grins, smiley grows to full face w/ necklace + plus → A |
| G30 | 12/12 PASS | Montray leans in pointing, grin fading to quiet curiosity → **Beat B** (c11,c12 slotted; c01–c10 B spares) |
| G31 | 6/12 | c01–05 slotted (A) · c06 pink scribble over faces, c07 plus marks on kids' cheeks, c08–11 blue swirl halo around girl's head — drawing escaped the page · c12 spare |
| G32 | 9/12 | c01,02,03,04,06,07,09,10,12 slotted (A) · c04,c06,c07,c09,c10 tiny cheek smudges = PASS-WITH-NOTE · c05 plus on girl's cheek, c08,c11 blue scribble on boy's face FAIL |

## Totals
- **Blue-family banked: 216 cells. Slotted: 192 (A 144 + B 48). Spares: 24** (A spares 5: G01-r2 c12, G02-r2 c12, G10 c09, G13 c06, G31 c12 · B spares 19: G19 c04–c12, G30 c01–c10).
- **Non-blue spares (never mixed into the cut):** G06 brown 12, G07 grey 12, G08 grey 12, G05 black 0 usable (12 failed cells retained).
- **Failed/rejected cells:** retained in `grids/cells/` (all 360 cells cropped, including failed-grid cells) and in the source grid webps. Nothing deleted.

## Prompt fixes learned (do not repeat the early mistakes)
Cropped single-figure Montray teacher ref (full sheet has 2 figures → duplicate Montray); NO Tammy sheet image in Beat A/B (it bleeds blue hair + cross onto the girl kid); never "two big eyes" (blue eye-rings bleed onto kids' faces); never "ALL hair BLACK" repeated (bleeds black/grey onto the boy's hoodie); blue = crayon on paper only + boy's blue hoodie, never on hair/faces; "ONE boy, one girl — never two girls, never two boys" (boy flips to a second girl in laughing grids). Winning formula (G29/G30, 12/12): CUT 102 cell first, cropped Montray teacher ref second, "smiling crayon face" (no eyes wording), explicit one-boy-one-girl.

## Honest read for the owner
The cut plays: the kids really draw, the drawing really grows, and Montray's grin really fades into curiosity in Beat B. The weakest cells in the cut are the early ones — the drawing's hair colour flips and the page count (one vs two pages) wobbles — but it reads as kids mid-drawing, not as a mistake. The thing that is NOT here is the ending: the ECU of the crayon Tammy and the quiet "… everybody?" turn. That is Beat C, and it is owed, not hidden.
