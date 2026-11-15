# CUT 108 — PRE-PRODUCTION PACK (gated)
Cut: CUT 108 — MONTRAY, THE KIDS DRAW HER | Panels P-027 + P-028 (manga p.09 panel 3 → p.10 panel 1)
Source: episodes/ep01/storyboard-e-konte-v1.md § CUT 108 | 20 s | 480 f @24fps
Method: GENERATED WAY (CUT 101 v4 method, as used for CUTS 102–107) — separately
generated 2D drawings, each its own generation, conditioned on the official sheets
as likeness-only reference, eye-gated, no interpolation, no AI inbetweeners, no
Blender renders, no PIL composite frames. DRAWN-WAY discipline for the crayon
drawing itself (G1/G2 transition method): wobbly true crayon lines, drawn per
cell, measured placement — never generated-clean.
Status: PACK COMPLETE — lane-gated 2026-11-14 (coordinator gate still open: see §7).
Route: Horde first (r2:false, nsfw:true, one real attempt, then route-switch);
built-in generation as the v4-proven fallback. Gemini 403 — do NOT use.

## 1. KONTE RECONCILIATION — GATE NOTE (read first)
The konte lists P-027 at f1–480 AND P-028 at f385–480 (overlapping panels —
the manga shows two viewpoints of the same last 4 seconds, same pattern as
CUT 102's two f1–480 panels). RESOLUTION (this pack): ONE continuous 480f
timeline, beats in story order, CUT TO the ECU for the last 4s. The grin-fade
acting beat plays f289–384 (lean-in + grin fading into curiosity, twos) and
its payoff lands over the ECU in f385–480 with Montray's line "...everybody?"
(VOX-MONTRAY, bright→quiet). The ECU is the turn made visible: the camera
leaves his face and lands on what the kids drew.
TIMING DEVIATION (disclosed, not silent): konte says P-028 on THREES (96f/3=32).
Sequential threes would give 192 (f1–384 twos) + 32 = 224 unique = 11.2/sec —
BELOW the 12/sec house floor. This pack puts P-028 on TWOS (48 drawings): the
crayon shimmer is drawn per cell (crayon texture / paper grain / line wobble
changes every drawing — the shimmer IS the per-cell change). Total 240 unique
= 12.00 drawings/sec measured. If the coordinator rules threes stand, the cut
re-tiles at 224 and the tier drops, disclosed.
Manga pages p.09/p.10 are placeholders ("PANEL NOT YET DRAWN") — konte text
is the source of record for both panels.

## 2. CUT SPEC (per docs/production/templates/CUT-SPEC-TEMPLATE.md)
- cut_id: 108 | slug: montray-the-kids-draw-her | title: MONTRAY, THE KIDS DRAW HER
- panels: P-027, P-028 | duration_s: 20 | frames: 480 | timing: on twos throughout
  (P-028 threes per konte superseded — see §1)
- method: drawn douga (generated way, CUT 101 v4 grid method) + drawn-way crayon
  discipline | rig_version: null (drawn cut, no rig)
- characters: Montray Brooks — anchors: long thick dark dreadlocks, short beard +
  mustache, dark brown skin (LOCKED, never lightened), lean skater build, big grin
  energy; white Champions cap (CUT 102 in-cut continuity — white cap, "CHAMPIONS";
  v1 sheet shows black cap in teacher look, CUT 102 established white; follow
  CUT 102); white patched jumpsuit; gold chains; pink board w/ wave+star graphic.
  Kids x2: background characters, drawn simply, NO likeness locks — match CUT 102's
  kids (boy: blue hoodie + blue shorts, short dark hair; girl: yellow jacket +
  pink shorts, dark hair in pigtails w/ pink ties). Crayon Tammy (the kids'
  drawing, not the character): big round eyes (v1 eyes, simplified), royal BLUE
  hair, bat-wing heart choker (simple), tiny CROSS under one eye, warm brown
  skin held even in crayon — a CHILD'S drawing, simple wobbly crayon lines,
  PRIMARY language, NOT a buckle face (no glossy resin lips/lashes/cheeks).
- bg_plate: BG-A skate park late afternoon, high-angle MS (P-027) + BG-B sketchbook
  ECU paper (P-028) — painted 2D plates for the panel's own angle; cells carry
  their own BG per CUT101 v4 (full-scene cells); plates are the style/scale
  reference. Scale lock: per-plate (BG-A high-angle bowl-edge scale; BG-B ECU
  paper scale — the crayon figure fills the frame).
- multiplane_layers: FG bowl edge / concrete lip (closest) → MID kids + sketchbook
  + Montray leaning → BG park structures, trees, late-afternoon sky (farthest).
  P-028: FG crayon strokes / paper grain → MID the crayon Tammy → BG sketchbook
  paper (only layer; the paper is still, the crayon shimmers).
- camera: P-027 MS, HIGH ANGLE looking down at the sketchbook, slow push-in
  (progressive framing IN the drawings, never a post slide). CUT TO: P-028 ECU,
  LOCKED, straight-on to the sketchbook page. One horizon line per shot, shared
  by BG + character + props. One lighting direction per shot: late-afternoon sun
  from frame-left, low and warm.
- color_key_decision: FULL COLOUR (episode body; diary-pink accents only in
  transitions — none in this cut).
- color_sources: Montray canon colorway (v1 sheet: white jumpsuit, gold chains,
  dark skin, PINK board w/ wave+star graphic); Tammy crayon colorway (royal blue
  hair, warm brown skin, black choker, pink blush — from v4 sheet, simplified to
  crayon); park late-afternoon palette (concrete grey-warm, amber late sky, long
  shadows); sketchbook paper (warm white, crayon wax texture). Every colour
  traces to one of these — no unnamed colour.
- fx_layers: crayon strokes appearing on the sketchbook page (f001–288, twos —
  the drawing grows stroke by stroke); crayon texture shimmer (f385–480, twos —
  per-cell grain/wobble change); long-shadow drift as the sun lowers (drawn in
  cells, f001–384).
- dialogue_sfx: Kid line [PH] CAPTION ONLY, no VOX slot: "we all draw her.
  everybody does." (background characters are not voiced in EP1 — caption
  only, flagged §9 F-07 in konte). Montray line [PH]: "… everybody?"
  VOX-MONTRAY bright → suddenly quiet, grin gone from the voice; in f385–480.
  SFX: crayon on paper (soft scratch) f001–288; none in P-028. Audio cue IDs:
  TBD (no CUE-SHEET entry for 108 yet — GAP).
- drawings_target: 240 | drawings_used: 0 (production not started)
- assembly: null — next step §6.
- qc_status: PRE-PRO PACK lane-gated; production not started.
- disclosed_notes: §1 konte reconciliation + threes deviation; §7 gaps.
  Nothing hidden.
- sources: konte § CUT 108; BIBLE.md (Tammy face spec, skin-tone lock, two
  languages); CAST.md (Montray); v1 sheet
  designs/media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp;
  Tammy sheet of record V4
  designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp;
  CUT 102 in-cut continuity (grids/cells/g01/c01.png — kids + park + cap + board).
- status: SPEC ONLY (pack complete, no owner approval claimed).

## 3. KONTE / LAYOUT (scene-builder prompt — from the skill's chain)
SCENE: The Kids Draw Her
CUT: CUT 108 (P-027 + P-028)
DURATION: 20 seconds (480 frames @ 24fps, character on twos; crayon shimmer on twos)
STYLE: diary/pink + B&W manga + sketchbook; Sanrio x Sailor Moon packaging; Junji Ito
detail; late-afternoon amber over the skate park; the crayon drawing is a child's
wobbly crayon hand, NOT polished anime, NOT a buckle face

[0:00–0:12] MEDIUM SHOT, HIGH ANGLE looking down at the sketchbook, slow push-in —
composition: the two kids sit on the bowl edge, the open sketchbook between them
dominates the lower frame; Montray stands behind, leaning over them; his pink board
rests against the bowl at frame-right
The two kids from CUT 102 (boy in blue hoodie, girl in yellow jacket) sit on the
concrete bowl edge drawing in a sketchbook — and what they are drawing is TAMMY: a
child's crayon version of her, big round eyes, royal blue hair, a little choker,
drawn in simple wobbly crayon lines in the kids' hand. The drawing GROWS stroke by
stroke on twos — a crayon line appears, then another, the blue hair fills in, the
eyes get their shine. The kids' hands move with the strokes. Late-afternoon sun
from frame-left, long soft shadows. The camera pushes in slowly — IN the drawings,
each cell a little closer to the sketchbook.
Dialogue: none yet — the drawing is the line.

[0:12–0:16] CONTINUOUS, same high angle, closer now — composition: Montray leans
into the frame over the kids' shoulders, cap shadowing his eyes, the sketchbook
still center
Montray leans over the kids, his white Champions cap shadowing his eyes, his big
grin fading into curiosity as he really LOOKS at what they drew. His dreadlocks
fall forward as he leans. The kids keep drawing, unbothered. The push-in continues
in the drawings.
Dialogue (caption only, no VOX slot): "we all draw her. everybody does." [kid line,
caption only — background characters are not voiced in EP1]
SFX: crayon on paper, soft.

[0:16–0:20] CUT TO: EXTREME CLOSE-UP, LOCKED — composition: the crayon Tammy fills
the frame, sketchbook paper edge to edge, nothing else in shot
Extreme close-up of the crayon Tammy: big round eyes, royal blue hair, a tiny cross
under one eye — the kid remembered the cross. The crayon lines are wobbly and true.
The paper is still; the crayon texture SHIMMERS — grain and line wobble change on
twos, a living crayon drawing. This is the turn: the town is all drawing the same girl.
Dialogue: "… everybody?" [VOX-MONTRAY, bright → suddenly quiet, the grin gone from
the voice; voice ref TBD — no voice recorded, no audio claimed]
SFX: none — the quiet is the line.

REFERENCES — REPO PATHS:
- designs/media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp — LOCKED v1 sheet (Montray: white patched jumpsuit, Champions cap, dreads, short beard, lean skater build, pink wave+star board; owner APPROVED 2026-11-10)
- designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp — sheet of record V4 (Tammy: v1 eyes, v2 nose+lips, v3 body; royal blue hair, cross tattoo under one eye, bat-wing heart choker, warm brown skin)
- episodes/ep01/cut102-montray-bowl/grids/cells/g01/c01.png — in-cut continuity (the same kids: boy blue hoodie, girl yellow jacket; same park; white CHAMPIONS cap; pink board)
- docs/production/VOICE-WEIGHTS-SYSTEM.md — VOX-MONTRAY voice ref TBD (do not invent a voice tag); kid line is caption only, no VOX slot

HARD: The crayon Tammy is a CHILD'S drawing — simple lines, wobbly, crayon wax
texture — never a polished Tammy portrait, never a buckle face (no glossy resin
lips/lashes/cheeks, no grillz, no stars/crowns on the face). The cross under one
eye MUST be there in every P-028 cell — it is the likeness-lock proof. Montray's
cap stays on in every cell. Dark skin held on Montray AND on the crayon Tammy
(skin-tone lock, even in crayon). Kids are background children, fully clothed,
drawn simply — no likeness locks, nothing sensitive. No on-screen text except the
canon CHAMPIONS cap lettering. No still-pan: the push-in lives IN the drawings.

## 4. LAYOUT
- Camera: ONE camera per shot. P-027: MS high angle, push-in via progressive
  framing across cells (each grid a little closer). P-028: ECU locked, straight-on
  to the page for f385–480. One horizon line per shot (bowl-edge line / paper edge),
  shared by BG + character + props. One lighting direction: late-afternoon sun
  from frame-left, low and warm, long shadows.
- Framing: P-027 — kids + sketchbook dominate lower frame, Montray leaning in
  from top/behind, pink board at frame-right against the bowl. P-028 — the crayon
  Tammy fills the frame, paper edge to edge.
- BG layers: FG bowl lip / concrete edge → MID kids + sketchbook + Montray →
  BG park structures, trees, late-afternoon amber sky. P-028: paper only.
- Scale lock: per-plate — P-027 high-angle bowl-edge scale; P-028 ECU paper scale.

## 5. COLOR SCRIPT
- Late afternoon: amber-warm sky (deeper than CUT 102's pale morning), concrete
  warm grey with long shadows from frame-left; jumpsuit white (warm shade, never
  blown); skin dark warm brown held; board hot pink deck (the frame's pink pop);
  dreads near-black with warm rim light.
- Sketchbook: warm white paper; crayon Tammy in wax crayon — royal blue hair
  (heavy crayon fill), warm brown skin (light crayon wash, never lightened),
  black choker line, pink blush scribble, tiny black cross under one eye.
- Kids: boy blue hoodie + blue shorts; girl yellow jacket + pink shorts (CUT 102
  continuity). Light arc: f1–288 amber holds steady → f289–384 sun lowers a
  touch, shadows lengthen → f385–480 ECU paper, warm even light, crayon shimmer.
- Colour sources (rule 2): Montray canon colorway, Tammy v4 colorway as crayon,
  park late-afternoon palette, sketchbook paper, FX layer (crayon strokes/shimmer).

## 6. TIMESHEET (frame map — the timing truth; 240 drawings target)
| Beat | Frames | Rate | Drawings | Action |
|---|---|---|---|---|
| A kids draw (P-027) | f001–288 | twos | 144 | Kids draw crayon Tammy; strokes grow on twos; slow push-in in drawings |
| B Montray leans in (P-027) | f289–384 | twos | 48 | Leans over, cap shadows eyes, grin fades into curiosity; kid caption line |
| C ECU crayon Tammy (P-028) | f385–480 | twos* | 48 | CUT TO ECU; crayon shimmer drawn per cell; "...everybody?" VOX-MONTRAY |
| TOTAL | f001–480 | — | 240 | 12.00 drawings/sec |
*konte says threes for C; twos per §1 reconciliation (floor).
Grid plan: 20 grids × 12 cells (4x3) = 240 cells. A = G01–G12, B = G13–G16,
C = G17–G20. Keys = first cell of each beat (A1/B1/C1) + BG plate.
Assembly: CUT 101 v4 concat route — unique-still JPEG frames, ffmpeg image2
@24fps, -vsync cfr -r 24, crf 18, 1920x1080, exactly 480f, NO -shortest.
Frame: blurred-fill pillarbox (CUT 101 v4 route) — cell scaled to cover,
blurred + darkened fill; sharp cell fit to 1080 height, centered. Static
composite, not a move.

## 7. GAPS / OPEN ITEMS (never silently filled)
- G1: docs/production/PREPRODUCTION-PIPELINE.md does NOT exist in dream-girl
  (verified by CUTS 102–107 lanes). Pack built from CUT-SPEC-TEMPLATE +
  konte + TIMING-STANDARD instead.
- G2: Montray face close-up v1 file NOT found in designs/ (CAST.md claims
  GOOD/ACCEPTABLE lock). Likeness refs = v1 sheet + cast-refs photos + CUT 102
  in-cut cells only.
- G3: Montray body+outfit sheet v1 owner verdict PENDING (per CAST.md).
- G4: No CUE-SHEET audio cue IDs for CUT 108; VOX-MONTRAY voice ref TBD
  (no voice reference held — lines are [PH], voice ref TBD per skill).
  Kid line is CAPTION ONLY, no VOX slot (background characters not voiced
  in EP1 — konte §9 F-07).
- G5: Konte f-number overlap + threes deviation (§1) — coordinator ruling invited.
- G6: Cap colour: v1 sheet teacher look shows a BLACK Champions cap; CUT 102
  established a WHITE Champions cap in-cut. This cut follows CUT 102 (white)
  for continuity — flagged, not silent.
- G7: VOX + SFX are MISSING_CLIP until recorded (per DELIVERY-SPEC).
- G8: "CUT 101 v4" named in the brief does not exist on disk (latest is
  cut101-v3, per CUT 107 lane) — the method is the v4 method as practiced
  by CUTS 102–107, not a file on disk.

## 8. TECHNIQUE vs LOOK (REAL-DRAWINGS law §5)
Technique: Horde crowdsourced SDXL img2img/text2img grids (free route) +
built-in generation grids (4x3 = 12 douga cells, CUT 101 v4 / CUT 106 route)
+ ffmpeg concat assembly (CUT 101 v4 route). Look: Dream Girl's own —
diary-pink accents, Junji Ito line detail, DBZ×Naruto×Sailor Moon×Yu Yu
Hakusho engine. The crayon drawing is drawn-way: wobbly true crayon lines,
measured placement, "sits on vs floats above" own-eyes check — the crayon
Tammy sits ON the paper, never floats above it.
