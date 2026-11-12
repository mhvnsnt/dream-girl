# DREAM GIRL — REAL ANIME STUDIO PIPELINE: GAP AUDIT

> **Addendum (2026-11-11, ~2:30 PM CST, DreamBot wiring).** The body of this
> audit was taken against `main` @ `fd8190a` and is **stale** in several
> places. Leaving the original text intact as a historical snapshot; this
> box is the current correction:
>
> - **Script / storyboard / series composition are no longer MISSING.**
>   `episodes/ep01/script-part1-v1.md`, `script-part2-v1.md`,
>   `script-draft-v1.md`, `storyboard-e-konte-v1.md` (text e-konte, not
>   drawn manga pages), and `SERIES-COMPOSITION.md` landed in `355f56c`.
>   EP1 is three parts (~32:20). Part 2 still has no e-konte. Part 3 has
>   no separate script (it is the storyboard Acts 1–3).
> - **Locked design sheets were deleted in `881151f` and restored in PR #5**
>   (`0512a59`). See `docs/production/RESTORE-881151F.md`. Some CAST-locked
>   assets (Janae profile forefront portrait, Dion body+outfit and DEADBEAU
>   study, Montray close-up and body+outfit, full Terico v3 sheet) still
>   have no filename in git history.
> - **Agent-studio graph** now reads those real EP1 files (no more dangling
>   `episodes/ep01/script/ep01-….md` path). Stages still record handoffs;
>   they do not themselves draw frames. Smoke test + character/voice
>   validators run from a fresh clone via `./setup_toolchain.sh` and CI.
> - **CUT 001 draft** is still the disowned 6 s single-piece clip; CUT 001R
>   pieces exist, a finished production cut does not (yet).
> - **Voices:** 8 profiles PASS, 8/8 reference clips still MISSING.
> - **Toolchain on this box (2026-11-11 PM):** Blender 5.2.0 LTS at
>   `/workspace/dcc/blender-5.2.0-linux-x64/blender` (not 5.2.3/5.2.4).
>   ffmpeg 7.1.5 (not 8.1.2). Toon Boom Harmony not installed. Krita /
>   Tahoma2D / Rhubarb not preinstalled; pins live in `./setup_toolchain.sh`.


**Audit date:** 2026-11-11 (PM CT)
**Audited source:** fresh scratch clone at `/home/hatch/workspace/_deepwire-20261111/repo`
(`mhvnsnt/dream-girl`, main @ `fd8190a` — merge of agent-studio wiring)
**Auditor:** gap-audit lane (read-only on the clone; nothing committed)
**Method:** every listed doc read in full; file tree inventoried; repo-wide
greps for script / storyboard / layout / background / sound / voice / music /
delivery / resolution terms; `production/agent-studio/pipeline/graph.py` read
line by line; rig template + proof renders + CUT 001R piece inventories
counted on disk. A verdict of EXISTS requires a real artifact in the repo —
a doc *describing* a stage is not the stage existing. That distinction is
the whole point of this audit.

**Verdict key:** ✅ EXISTS · 🟡 PARTIAL · ❌ MISSING · 🔄 IN PROGRESS (by another lane)

**Path note:** several files the brief listed at repo root actually live under
`docs/production/` (`MUSE-OPERATING-RULES.md`, `CHARACTER-RIG-STANDARD.md`,
`EPISODE-PRODUCTION-CHECKLIST.md`, `ASSET-MANAGEMENT.md`,
`COLOR-AND-BACKGROUND-STANDARDS.md`, `REAL-DRAWINGS-AND-LIKENESS-LAW.md`,
`UNCENSORED-IMAGE-PIPELINE.md`, `templates/TIMESHEET-NOTES.md`). All were
read at their real paths. There is no `templates/` dir at repo root.

---

## 0. EXECUTIVE SUMMARY — the one-paragraph truth

The repo holds a **strong likeness-and-law system and one real, proven rig
template**, plus a **real but thin agent-orchestration graph** — and almost
nothing else of a working studio. What exists in artifact form: Tammy's
likeness lock (face/body/skin laws, V4 sheet of record, owner-approved Outfit 2
settei, rig kit, base body), the Blender Grease Pencil puppet template (37
bones, 24 drivers, 10-drawing mouth, 4-state eyes, 18 proof renders + 4
contact sheets), a large generated-art library (design sheets, wardrobes,
covers), and CUT 001R piece sets in mid-redraw. What does **not** exist in
any form: a script, a storyboard, a layout, a background plate, a genga or
douga drawing made for production, a composite, a finished cut, a schedule,
a shot tracker, a resolution/format delivery spec, any sound or music, and
any voice (now owned by the parallel voice-weights lane). EP1 currently
consists of **one 4-second cut order** (CUT 001R, puppet build not yet
started) and a filed draft that the repo itself disowns as method. The
2026-11-10 "100% production system" claim (see §22) covered the *paper*
system — laws, standards, checklists, tool lists — not a working pipeline.
The paper is unusually good paper. It is not a studio yet. The ranked build
order in §23 is what turns it into one.

**Scoreboard (24 disciplines):** EXISTS 3 · PARTIAL 10 · MISSING 10 · IN PROGRESS (other lane) 1.

| # | Discipline | Verdict |
|---|----|---|
| 1 | Series composition + episode structure | ❌ MISSING |
| 2 | Script (screenplay format) | ❌ MISSING |
| 3 | Universe / world bible | 🟡 PARTIAL |
| 4 | Art style guide | 🟡 PARTIAL |
| 5 | Likeness languages per character | 🟡 PARTIAL |
| 6 | Backgrounds + layout | ❌ MISSING |
| 7 | Storyboarding / e-konte | ❌ MISSING |
| 8 | Layout sheets | ❌ MISSING |
| 9 | Key animation / genga | ❌ MISSING |
| 10 | In-between / douga | ❌ MISSING |
| 11 | Cleanup / inking / shiage | ❌ MISSING |
| 12 | Coloring | 🟡 PARTIAL |
| 13 | Compositing | ❌ MISSING |
| 14 | FX | 🟡 PARTIAL |
| 15 | Camera + editing | 🟡 PARTIAL |
| 16 | Sound design + music | ❌ MISSING |
| 17 | VOICES | 🔄 IN PROGRESS (voice-weights lane) |
| 18 | Post-production + delivery specs | 🟡 PARTIAL |
| 19 | QA gates per stage | 🟡 PARTIAL |
| 20 | Production schedule + shot/cut tracking | ❌ MISSING |
| 21 | Asset management + naming | 🟡 PARTIAL |
| 22 | Rig / puppet system | 🟡 PARTIAL |
| 23 | Agent-studio orchestration (bonus) | 🟡 PARTIAL |
| 24 | Tool wiring (named vs installed) | 🟡 PARTIAL |

---

## 1. SERIES COMPOSITION + EPISODE STRUCTURE — ❌ MISSING

**What exists:** `docs/VISION.md` (42 lines) states the packaging (diary/pink,
B&W manga intro pulling into color), the presence rules (Tammy = mystery
center who rarely appears; side characters carry the show; Janae more present
from ~EP5), and the cadence influences (DBZ × Naruto × Sailor Moon × Yu Yu
Hakusho × JoJo × MHA). `docs/BIBLE.md` adds the production order
(sheets → manga storyboard → anime) and the hierarchy (Tammy is main even
while rare).

**What is missing — everything structural:**
- No episode list. No season/episode count, no EP1–EPn titles or loglines.
- No EP1 story: no premise, no beats, no scene list. The only EP1 content
  defined anywhere is CUT 001R (4 seconds, Tammy idle in her room).
- No series arc, no per-episode arcs, no character arcs.
- No runtime target per episode (no minutes-per-episode anywhere in the repo).
- No cold-open / act structure / title-card placement (the logo and mark are
  locked — `designs/logo/mark-a-ring.png` — but where they appear in an
  episode is undefined).
- The intro concept (B&W manga over moving pink) is described, never
  boarded, timed, or cut-listed.

**Evidence:** `episodes/` contains exactly one episode dir (`ep01/`) with
exactly one cut order; grep for `episode length|runtime|season|act ` returns
nothing structural. `episodes/ep01/PRODUCTION-PLAN.md` lists CUT 001R then
"CUT 002+ — set by the manga storyboard" — i.e. the structure after cut 1
does not exist yet.

---

## 2. SCRIPT (SCREENPLAY FORMAT) — ❌ MISSING

**What exists:** nothing. No script file, no screenplay, no treatment, no
beat sheet, no dialogue document exists anywhere in the repo. There is not
even a `script/` directory (`find` for `*script*` returns only the
`scriptwriter.yaml` role file and `build_puppet_template.py`).

**What is paper-only:** `production/agent-studio/pipeline/graph.py` has a
`script()` node — but read the code: it returns a one-line string,
`"[{cut_id}] script beat from owner order: {owner_order[:120]}"`. It
*labels* the owner's order a script beat; it does not write, format, or
store a screenplay. The `scriptwriter.yaml` role exists as a CrewAI-style
definition (goals/backstory, must-read-first list) with no script template,
no format spec (no sluglines, no dialogue format, no page/frame timing
convention), and no output ever produced through it.

**What is missing:**
- Screenplay/format standard (there is no agreed format at all — not
  screenplay, not scriptment, not beat sheet).
- EP1 script, or even a one-page EP1 treatment.
- Dialogue: no character dialogue exists in the repo except passing lines
  quoted in CAST.md owner rulings. (Per the brief: script dialogue is
  character dialogue; the owner records dialogue himself / voices are now
  AI voiceover per §17 — either way, there is no dialogue *text* to voice.)
- No script↔storyboard↔timesheet linkage (nothing to link yet).

**This is the single largest gap.** Every downstream stage (storyboard,
layout, genga, VO) is blocked on it in the real pipeline order, and the
current workaround — "CUT 002+ set by the manga storyboard" — assumes a
storyboard that itself assumes a script that does not exist.

---

## 3. UNIVERSE / WORLD BIBLE — 🟡 PARTIAL

**What exists:** `docs/BIBLE.md` (500 lines) is a strong *show-law* bible:
two art languages (diary-primary vs buckle-secondary, with the hard rule
that characters never look like buckles), presence rules, hierarchy, skin-tone
lock, likeness lockdown, body fidelity, stats law, logo/mark, cover system,
fan-service doctrine, anatomy standard, route-switching law. `docs/CAST.md`
(1,432 lines) carries the living record: character directions, power-source
mapping for Quezada (Stand light-bodies — see §14), Dion's forms + black-blood
law, crew structure ("The Dream Girls"), locations in passing (Tammy's room,
Quickie Mart cap for Montray).

**What is missing:**
- No world document: no setting bible, no location list with settei, no
  geography, no timeline/calendar, no rules of the world (what Stands are,
  what they can/can't do, who can see them — Quezada's power mapping in
  CAST.md is the only powers material, and it is character notes, not world
  rules).
- No location settei for any place (Tammy's room is CUT 001R's background
  and has no plate, no design, no prop list — see §6).
- No "series bible" consolidating BIBLE.md + CAST.md rulings; the two files
  overlap and the newest ruling wins by convention, which is a process, not
  a document.
- The sketchbook show language (REAL-DRAWINGS law §6c — sketchbook
  characters come to life from Tammy's book) is logged as story language
  with no world rules attached.

**Verdict rationale:** the *laws* of the universe exist and are unusually
well-recorded; the *world itself* (places, powers, rules, timeline) does
not exist as a bible. PARTIAL, leaning on the strong law layer.

---

## 4. ART STYLE GUIDE (line / color / shading; two art languages; Ito detail vs Sanrio wash) — 🟡 PARTIAL

**What exists:**
- `docs/BIBLE.md`: the two-language law (diary-primary / buckle-secondary),
  the dark/light poles (Junji Ito detail + Tokyo Ghoul/Psycho-Pass darkness
  vs bright washed pastel Sanrio), the Ito formula (simple beauty design +
  one identity anchor + detail density as a separate close-up pass).
- `docs/COLOR-AND-BACKGROUND-STANDARDS.md`: color-consistency rules (lock
  hex codes, style plates per lighting condition, no color drift), the
  primary-language color note.
- `docs/research/COVER-DESIGN-NEGATIVE-SPACE-2026-11-10.md`: real,
  sourced cover-design research (ma/yohaku, obi, graded sunburst→halftone,
  sparkle/petal diagonal) — the strongest research artifact in the repo.
- The EP1 cover v3 (`designs/cover-layout-v3.png` + layered
  `designs/cover-ep1-default.ora`) is an approved, saved style exhibit.

**What is missing:**
- No single style-guide document. The rules are scattered across BIBLE.md,
  COLOR-AND-BACKGROUND-STANDARDS.md, VISION.md, and CAST.md rulings.
- No measured line spec: no line-weight rules, no outline treatment
  (the 3D head uses inverted-hull outlines because Blender's Line Art
  modifier generates 0 strokes headless in 4.5.3 — see §22; the 2D line
  standard is unwritten).
- No shading spec: no cel-shading steps, no shadow-color rules, no
  highlight rules. The Outfit 2 settei carries a "color/shadow key" as an
  image, not as written values.
- No hex palette file anywhere (grep for `color*|palette` finds only the
  standards doc; the `assets/color-codes/` dir the asset doc recommends
  does not exist). Color codes are said to be "locked in settei" — they live
  inside generated images, not as checkable values.
- No style plate per lighting condition exists (day/night/interior/power-up
  plates are prescribed, none produced).
- The Ito-vs-Sanrio balance has no operational rule: when a shot goes dark,
  how far do colors drop? "Colors swallowed by shadow" is a direction, not
  a spec. No reference frames demonstrating the two poles on the same
  character.

---

## 5. LIKENESS LANGUAGES PER CHARACTER (forefront sets) — 🟡 PARTIAL

**What exists — this is the repo's strongest discipline:**
- `docs/BIBLE.md`: face specs (Tammy full spec; Quezada full spec incl.
  branch mark, full neck tattoo, lettered hands), body specs (Tammy, Janae),
  anchor lists for all 7 cast members, likeness tiers, likeness languages
  (multiple accepted languages coexist; only rejected renderings are dead).
- `production/agent-studio/characters/*.json` (8 files: tammy, janae, ozzie,
  quezada, montray, boochie, terico, freakyt) + `schema/character.schema.json`
  + `validate_characters.py` — validator run at wiring time: **8/8 PASS**.
  Each spec carries anchors, skin/body locks, forefront likeness file paths,
  canon rules. Tammy's spec is the most complete (likeness languages,
  EARRING LAW, base-body sheet of record, voiceNotes).
- Tammy forefront set: V4 sheet of record + Outfit 2 settei (owner verdict
  2026-11-11 08:59 CT: "This got her — she already looks like anime,
  likeness perfect") + rig kit + base body + 9 owner-accepted Horde
  portraits. Settei = canonical translation proof.
- Janae: locked face (v2 main figure), body-fidelity redo, nail sheets,
  buckle art as secondary language. Quezada/Dion/Montray/Terico/Boochie:
  design sheets + face close-ups + owner approvals/verdicts logged in
  CAST.md (Boochie + Terico approved 2026-11-10 21:15 CT).

**What is missing:**
- Coverage is uneven: only Tammy has production pieces, a rig kit, and a
  base body. No other character has a single production piece, rig, or
  mouth/eye library. Janae's base body was launched, not finished (see
  `BASEBODY-JANAE-*.md` checkpoints in the cut folder).
- The personal-LoRA-v2 lock (BIBLE Phase 0–5) is **STAGED, not trained**:
  "needs Kaggle T4 + 15–25 approved portraits." The lock is a plan, not an
  asset. Adapters (PuLID 0.733 / InstantID / IP-Adapter) are bootstrap only
  by the repo's own rule.
- Forefront sets are cited by path but live partly on a side branch
  (`designs/bootstrap-phase2/`, branch `bootstrap/tammy-phase2`) — the
  agent-studio checkpoint notes this; whether every cited file is on main
  was not re-verified in this audit.
- Open likeness items: the settei face draws a beauty mark where the Bible
  requires a cross tattoo under Tammy's eye (flagged, unresolved — owner
  has not ruled); Boochie's anchors are provisional pending a full-body ref
  he owes; Quezada's hand-letter glyphs are logged UNREADABLE, never
  invented (correct, but still a gap for hand drawings).

---

## 6. BACKGROUNDS + LAYOUT (multiplane, overscan, camera drift, bg plates) — ❌ MISSING

**What exists:** prose only. `docs/ANIME-PRODUCTION-STANDARDS.md` (multiplane/
parallax, moving backgrounds, camera angles), `docs/COLOR-AND-BACKGROUND-STANDARDS.md`
(multi-layer fg/mid/bg, overscan, reuse per location, moving elements on
separate layers), `episodes/ep01/PRODUCTION-PLAN.md` (CUT 001R: "room bg plate,
2 parallax layers" + "slow real camera drift"), `docs/production/EPISODE-PRODUCTION-CHECKLIST.md`
("Background plates multi-layered for key locations").

**What is missing — everything:**
- Zero background plates in the repo. No `backgrounds/` directory, no
  location folder, no `fg.png`/`mid.png`/`bg.png` for any location.
- Tammy's room — the *only* location CUT 001R needs — has no design, no
  plate, no prop list, no color script. ("Pink, ribbons, plush shelf" in
  the production plan is a shopping list, not a plate.)
- No overscan anywhere (nothing is painted wider than frame).
- No multiplane setup (no layer stack, no parallax speeds, no Blender
  scene or OpenToonz file).
- No location settei, no prop settei (tablet has a piece; the room's props
  do not exist).
- The full-photo anime conversions (BIBLE: "ALL of Tammy's reference
  pictures — backgrounds included — get converted to full anime scenes")
  are an owner directive with no delivered background output in the repo.

---

## 7. STORYBOARDING / E-KONTE (storyboard IS a manga) — ❌ MISSING

**What exists:** the law, stated twice and clearly. BIBLE.md production
order: "The STORYBOARD is a MANGA — we are pretty much making a manga
first: storyboards look and feel like manga pages." ANIME-PRODUCTION-
STANDARDS.md stage 1: "E-konte / Storyboard — manga-style pages first.
Timing in seconds + frames." The LangGraph graph has a `manga_storyboard`
node (see §2 — it returns a one-line string, not panels).

**What is missing:** no storyboard file, page, panel, or thumbnail exists
for EP1 or any episode. No `storyboard/` directory. No e-konte template
(no panel-count, timing, or dialogue-placement convention). No manga pages
for EP1 — the manga that the anime is supposed to be built from has not
been drawn. The cover work (v3, approved) proves the team *can* do manga
layout; it has not been applied to storyboarding.

**Dependency note:** e-konte is blocked on §2 (script). It is also the
thing CUT 002+ is waiting on ("set by the manga storyboard").

---

## 8. LAYOUT SHEETS — ❌ MISSING

**What exists:** prose requirements only. MUSE-OPERATING-RULES.md
("Layout with camera notes + timesheet"), EPISODE-PRODUCTION-CHECKLIST.md
("Layout: camera angle, character placement, background notes, timesheet"),
PRODUCTION-PLAN.md ("layout (camera + staging)" as CUT 001R pipeline step 1).

**What is missing:** no layout sheet, no layout file, no layout template
for any cut including CUT 001R — whose pipeline *starts* with layout and
whose layout does not exist. No camera-angle plan, no character-placement
drawing, no background brief, no field/frame guide (no 16:9 field chart,
no safe-area, no overscan marks). No layout→genga handoff artifact.

---

## 9. KEY ANIMATION / GENGA (drawing counts per second, on-twos / on-ones) — ❌ MISSING

**What exists:** the standard, written three times over and genuinely
specific. ANIME-PRODUCTION-STANDARDS.md: on-twos = 12 drawings/sec
(standard), on-threes = 8, on-ones = 24 for action, with framerate
modulation inside a cut. PRODUCTION-PLAN.md: CUT 001R = 6 keys → 48
drawings on twos. REAL-DRAWINGS-AND-LIKENESS-LAW.md §2: the binding REAL
DRAWINGS test (a drawing counts only when line art itself is a different
drawing; rigid-piece slides, nudges, filter flicker do not count) with the
DIFF-REPORT.md gate. MUSE-OPERATING-RULES.md: "actual drawing changes at
anime rates (minimum on twos)".

**What is missing:** no genga drawing exists. No key poses drawn or
generated from settei for any cut. CUT 001R's 6 keys are planned, not
drawn — puppet build (step 2) has not started. The only "douga" in the
repo is the filed CUT 001 draft (see §10), which the repo itself rejects
as method. No timesheet exists for any cut (see §19).

**Honest note:** the standard here is real and enforceable — the
DIFF-REPORT gate is the best-written QA instrument in the repo. But a
gate with nothing to gate is paper. Drawing counts per second are
*specified* (12/sec on twos) and *unproduced* (0/sec so far).

---

## 10. IN-BETWEEN / DOUGA — ❌ MISSING

**What exists:** `episodes/ep01/cut001-tammy-weight-shift/douga/00.jpg`–`71.jpg`
(72 drawings, 6 seconds, 24 fps, on twos) + `dreamgirl_ep01_cut001_tammy-weight-shift_draft_v1.mp4`,
with an honest `NOTES.md`: "one painted figure, bent as a single piece,
sitting on a flat pink card in a portrait frame… no scene, no 16:9 layout
camera, no separate limb pieces, no multiplane. The body does not read as a
performance. Do not build the show on this pass." That self-rejection is
correct and is itself the evidence: the only douga in the repo is a filed
negative example.

**What is missing:** no production douga for CUT 001R (48 drawings planned,
0 drawn), no in-between process beyond the puppet (the puppet earns its
count via eye/mouth/hair swaps + redrawn in-betweens per the REAL DRAWINGS
law — none produced yet), no douga folder structure per the asset doc
(`episodes/ep01/` has no `genga/` or `douga/` dir for CUT 001R; the draft's
`douga/` is the only one and belongs to the rejected pass).

---

## 11. CLEANUP / INKING / SHIAGE — ❌ MISSING

**What exists:** the stage is named in ANIME-PRODUCTION-STANDARDS.md
("6. Shiage (ink/paint) — color") and in the per-cut pipeline
("clean/color (shiage)"). The redraw lane's method (clean flat cel,
settei style) is a shiage *direction* for pieces.

**What is missing:** no cleanup pass, no inking standard (line cleanup
rules, line-weight cleanup, gap closing for fills), no shiage workflow,
no tool assignment (who inks — Clip Studio? Grease Pencil? — is named as
a tool list, never as a wired step), no cleaned drawing exists. The piece
sets in `pieces-v2/` are generated/extracted art, not cleaned-up genga;
nothing in the repo has passed through a cleanup/inking stage.

---

## 12. COLORING — 🟡 PARTIAL

**What exists:** the color *law* layer is real. Skin-tone lock + body
fidelity are enforced per drawing (BIBLE.md, CAST.md verdicts). The Outfit 2
settei carries a color/shadow key. Generated art across `designs/` is
colored and owner-gated per file. The Horde route recipe pins cel shading
("detailed shonen anime illustration, clean cel shading").

**What is missing:**
- No written coloring spec: no cel-shading steps, no shadow/highlight
  rules, no day/night/interior/power-up color scripts, no style plate per
  lighting condition (all prescribed in COLOR-AND-BACKGROUND-STANDARDS.md,
  none produced).
- No hex palette (see §4) — coloring answers to images, not values.
- No shiage coloring pass on any animation drawing (nothing to color yet).
- The two light poles (diary-bright pastel vs Ito dark pole) have no
  coloring rules attached — e.g. how shadow colors are chosen when a scene
  goes dark is unwritten.

---

## 13. COMPOSITING — ❌ MISSING

**What exists:** prose + a plan. PRODUCTION-PLAN.md: "composite at 24 fps,
4 s = 96 frames. Deliver MP4 + a contact sheet of all 48 character drawings
+ the drawing-count card." ANIME-PRODUCTION-STANDARDS.md stage 7:
"Compositing — multiplane, effects, camera moves." Tools named:
After Effects, OpenToonz, Toon Boom Harmony, Blender (see §24).

**What is missing:** no composite exists (no composited cut, no MP4 except
the rejected draft), no compositing file/project (no .blend scene for CUT
001R, no OpenToonz project, no AE project), no comp template, no layer-stack
spec (character + bg + FX order is described in words, never built), no
render/export settings beyond "24 fps" and "MP4". The CUT 001R composite
is step 6 of a build whose step 2 has not started.

---

## 14. FX (sparkle / petal, Quezada Stand light-bodies) — 🟡 PARTIAL

**What exists:**
- Sparkle/petal: the cover research doc gives the FX a real grammar
  (sparkles/petals as emotion, not information; one diagonal near the color
  lead; graded sunburst→halftone). PRODUCTION-PLAN.md assigns CUT 001R an
  FX layer: "sparkle/petal layer on threes + one soft light sweep." The
  cover v3 ships diary sparkles/hearts as art.
- Quezada Stand light-bodies: CAST.md has a power-source mapping (his
  character is a Stand user; blue+red spectral light-bodies emanate from
  him). The concept is owner-defined and on record.

**What is missing:**
- No FX asset exists: no sparkle/petal element, no light-sweep, no FX
  sheet, no FX layer in any cut. The CUT 001R FX layer is planned, not
  made.
- No Stand FX design: no light-body design sheet, no color/behavior spec
  (how the blue/red bodies move, glow, interact), no FX test. The power
  mapping is character notes, not an effects bible.
- No FX timing convention (on threes is stated for sparkles; nothing else).
- No compositing home for FX yet (see §13).

---

## 15. CAMERA + EDITING — 🟡 PARTIAL

**What exists:** ANIME-PRODUCTION-STANDARDS.md lists the camera vocabulary
(low/high/dutch/tracking/truck/pedestal/tilt, pans, tracking, following,
slides on book layers) and the influence references (Yu Yu Hakusho/Naruto/
JoJo dynamic angles, impact frames, speed lines; Sailor Moon transformation
language; DBZ/MHA power auras, camera shake). PRODUCTION-PLAN.md specifies
CUT 001R's camera move: "slow real camera drift (camera moves, drawings
don't slide)" with 2-layer parallax + overscan. TIMESHEET-NOTES.md has a
Camera column convention. The 3D head turntable proves a camera can orbit a
character (front/40°/90°/back).

**What is missing:**
- No camera plan for any cut (no shot list with angles, no camera moves
  timed on a timesheet, no lens/field decisions).
- No editing: no cut list beyond CUT 001R, no edit decision list, no
  transition language (the intro's B&W→color pull has no timed transition
  design; the buckle art is named for transitions but no transition asset
  exists), no pacing/timing reference (no studied influence cut with
  timings — "study specific influence cuts for cadence" is prescribed,
  none filed).
- No resolution/field standard to plan cameras against (see §18) — camera
  work without a frame size is direction, not a plan.
- No camera test: the turntable is a rig proof, not a shot.

---

## 16. SOUND DESIGN + MUSIC — ❌ MISSING

**What exists:** two lines. ANIME-PRODUCTION-STANDARDS.md stage 8:
"Post — grade, sound." TIMESHEET-NOTES.md: a "Dialogue / SFX" column.
That is the entire sound content of the repo (grep for music/sound/SFX
across all docs returns only these plus the word "music" in the
anti-slideshow ban — "slideshow with music" as a failure mode).

**What is missing — everything:**
- No music direction (no genre, no temp tracks, no composer/route, no
  leitmotif per character, no intro/outro music plan).
- No sound design (no SFX list, no SFX library/route, no ambience plan
  for Tammy's room or any location).
- No audio post spec (no mix, no loudness, no format, no sample rate).
- No spotting notes (where sound goes in a cut) — there is no cut to spot.
- No sound role in the agent-studio crew (scriptwriter, visual director,
  QA validator, continuity keeper — no sound/music role, no sound node in
  the graph).

---

## 17. VOICES — 🔄 IN PROGRESS (parallel voice-weights lane — NOT this audit's build)

**Scope update applied (owner, 2026-11-11 13:14 CT — SUPERSEDES the
owner-records-only voice plan in the original brief):** the show's voices
are **AI voiceovers from a top-level PROSODY-capable voice-weights system —
one voice per character, fitted to them (anime voices).** A dedicated
voice-weights lane runs in parallel and owns the system build (selection,
per-character profiles, weights storage per the ONE-STORE RULE, proof
samples). **We do NOT build a competing voice system.** This audit therefore
marks VOICES as IN PROGRESS by that lane, and records only what this repo
must wire to receive it.

**What exists in this repo (voice-adjacent, not a voice system):**
- `production/agent-studio/characters/tammy.json` carries a `voiceNotes`
  field ("Little dialogue by design — shy, cute, irresistible; the mystery
  is the point") — a character voice *direction* line, not a voice.
- `docs/RIG-SYSTEM.md` §2 names the lip-sync integration point: the mouth
  library is driven by a Time Offset modifier / `MOUTH` int property, and
  "the Blender Rhubarb LipSync add-on works by keyframing exactly this
  modifier's frame offset, so a Rhubarb pass can drive Dream Girl puppets
  without rig changes." Rhubarb is **named, not installed, not wired, not
  tested** on this repo (and the Time Offset modifier itself is proven
  broken at render in Blender 4.5.3 per REAL-DRAWINGS law §6f — the 3D head
  abandoned it for swapped meshes; whether the GP template's FIX-mode
  offset renders correctly in 5.2.3 is asserted by the template proof, not
  by a lip-sync test).
- Phoneme mouth art exists as pieces: the template's 10-drawing Preston
  Blair library (REST/BMP/P/M/NSTD/F/V/O1/O2/U/W/Q/L/SMILE), the rig kit's
  phoneme mouths A/E/I/O/U/Smirk/Closed, and the Outfit 2 settei's A/I/U/E/O
  mouths. The *visual* half of lip-sync (mouth shapes) is further along
  than the *audio* half.
- Standing pipeline rule (PRODUCTION-PLAN.md, ANIME-PRODUCTION-STANDARDS.md):
  clips are built SILENT; voices/SFX/music are laid in post. That rule
  stands and is what the voice-weights lane plugs into.
- Owner gate rule: the owner gates every character's voice **by hearing
  samples** (per the 13:14 CT update). No samples exist yet in this repo.

**What this repo must wire (the voiceover sheet — our side, not the
voice-weights lane's):**
- A **VOICEOVER SHEET template** per cut: line | character | voice profile
  (name/id from the voice-weights lane) | prosody/emotion direction |
  take/sample status | owner sample verdict. No such template exists yet —
  it is a defined next build (see §23, rank 6).
- A lip-sync handoff convention: voice-weights lane delivers timed audio
  (+ phoneme/timing data if its system produces it); this repo's puppet
  consumes it via the mouth-library driver. The convention is unwritten.
- A per-character voice profile record (which voice-weights profile belongs
  to which character, with the owner's sample approval) — to live alongside
  `characters/*.json`, owned by the voice-weights lane's outputs, referenced
  here, never duplicated or re-decided here.

**What is NOT to be done here:** no voice model selection, no weights
training/storage, no TTS build, no competing casting. The earlier brief line
"owner records dialogue himself" is superseded by the 13:14 CT update and
must not be treated as the plan. **Never invent the owner's voice or write
words AS him for personal posts** — that standing rule is untouched by the
update (script dialogue is character dialogue; the voice-weights system
voices *characters*, not the owner).

---

## 18. POST-PRODUCTION + DELIVERY SPECS — 🟡 PARTIAL

**What exists:**
- Playback: **24 fps** — stated consistently (BIBLE, ANIME-PRODUCTION-
  STANDARDS, PRODUCTION-PLAN, TIMESHEET-NOTES). Drawing rates: on-twos
  (12/sec) standard, on-threes (8), on-ones (24).
- Delivery shape for CUT 001R: "MP4 + a contact sheet of all 48 character
  drawings + the drawing-count card" (PRODUCTION-PLAN.md).
- Post stages named: grade, sound (ANIME-PRODUCTION-STANDARDS.md stage 8);
  color/light language per cut (diary-bright pastel vs Ito dark pole).
- The cover pipeline has a real delivery rule (portraits sent separately,
  one file each, never batched — CAST.md).

**What is missing:**
- No resolution anywhere in the repo (grep for 1920/1080/720p/4K returns
  nothing as a spec; "16:9" appears once, as a MiniMax model capability,
  not a delivery standard). No aspect-ratio standard, no frame size, no
  safe-area.
- No format/codec spec (MP4 is named; codec, bitrate, color space, audio
  format are not).
- No delivery spec document, no platform/distribution plan (where episodes
  go — no platform named), no file-naming for finals beyond the asset doc's
  generic `show_ep##_cut###_stage_version.ext`.
- No color-grade spec, no conform/online process, no titles/credits plan
  (title card exists as logo art, not as a post element).
- No master/archive spec for finished cuts.

---

## 19. QA GATES PER STAGE — 🟡 PARTIAL

**What exists — the strongest paper layer after likeness:**
- Per-cut gates in docs: DIFF-REPORT.md (REAL-DRAWINGS law §2 — pixel-diff
  % + named change per consecutive drawing pair; transform-only pairs FAIL),
  contact sheet eye-check, timesheet real-count rule.
- Rig gates: tight-crop piece sheet + reassembly vs source + joint-gap test
  at ±8° (REDRAW-CHECKPOINT.md); Gumball-derived rig-ready criteria
  (view comp assembled, eye library + assembled blink cycle, mouth library
  NEUTRAL + HAPPY phoneme sets, limbs split with front parts).
- Likeness gate: every Tammy render checked against sheet v6 + identity
  anchors BEFORE the owner sees it (REAL-DRAWINGS law §6d — born from the
  v1 whitewashed head kill).
- Owner gate as executable code: `graph.py` `owner_gate()` is a real
  LangGraph `interrupt` — execution pauses until approve/reject; the smoke
  test proved it stops and that `cast_log` does not run pre-verdict.
- QA roles: `qa_validator.yaml` + `continuity_keeper.yaml`; QA checks in
  `graph.py` `qa()` verify skinLock + anchors + forefront likeness per
  character from the JSON specs.
- "Activity is not outcome" law (REAL-DRAWINGS §6e): only finished,
  correct, usable work counts.

**What is missing / paper-only:**
- No DIFF-REPORT.md exists in any cut folder (no cut has reached the gate).
- No QA checklist artifact per cut (the episode checklist is a doc of
  checkboxes, not a filled record for any cut).
- No gate record for CUT 001R's completed step (the step-1 pieces were
  owner-REJECTED — the gate worked via the owner, not via the documented
  pre-owner checks, which did not catch the mask-cut problem; the lesson is
  logged, the pre-check did not prevent it).
- No per-stage gate *owners* or sign-off records; gates are enforced by
  parent review + owner verdict, which is a person, not a process artifact.
- The graph's `qa()` is a metadata check (reads skinLock/anchors from JSON);
  it cannot judge a drawing. The real QA is eye-checks, which are real but
  unrecorded as a procedure (who checks what, in what order, with what
  tooling).

---

## 20. PRODUCTION SCHEDULE + SHOT / CUT TRACKING — ❌ MISSING

**What exists:** a cut *order* for EP1 (CUT 001R first; CUT 002+ TBD) and a
sequencing rule (one cut at a time, owner approves each cut before the next
starts). CAST.md + WORK-LOG.md carry dated work logs (a history, not a plan).

**What is missing — everything:**
- No schedule: no dates, no deadlines, no milestones, no episode air
  target, no per-stage time estimates (the "speed targets" in
  MUSE-OPERATING-RULES.md — "a week should take 1–2 days" — are
  aspirations, not a schedule).
- No shot/cut tracker: no cut list with status per cut (no spreadsheet,
  no tracker file, no `shots/` dir). The only cut with a status is CUT 001R
  (step 1 done-then-rejected, redraw in progress) and the filed CUT 001
  draft.
- No episode progress board; no dependency tracking (script → board →
  layout → genga… has no dates attached).
- No capacity/owner-verdict turnaround tracking (the owner gate is the
  critical path and has no SLA or queue).

---

## 21. ASSET MANAGEMENT + NAMING — 🟡 PARTIAL

**What exists:** `docs/production/ASSET-MANAGEMENT.md` — a genuinely good
recommended structure (`episodes/ep01/{script,storyboard,layouts,timesheets,
genga,douga,backgrounds,characters,composites,final,notes}`, `assets/{
characters,backgrounds,props,color-codes,style-plates}`), a naming convention
(`show_ep##_cut###_stage_version.ext`, e.g.
`dreamgirl_ep01_cut015_genga_v2.png`), version-control rules (lock settei,
label rejects), and the cut-bag concept (timesheet + layout + keys + notes
per cut). Naming in practice: `DG_TAMMY_FRONT_<PART>` piece naming follows
the Gumball pattern and is used in `pieces-v2/pieces-kit/`; wardrobe
extractions follow `wardrobe<N>/piece_NN.png`.

**What is missing:**
- The recommended structure **does not exist on disk**: `episodes/ep01/`
  has no `script/`, `storyboard/`, `layouts/`, `timesheets/`, `genga/`,
  `douga/`, `backgrounds/`, `characters/`, `composites/`, or `final/`
  directory. There is no `assets/` directory at all. The doc describes a
  tree nobody built.
- Naming is inconsistent in practice: the draft cut uses
  `dreamgirl_ep01_cut001_tammy-weight-shift_draft_v1.mp4` (close to
  convention), the redraw pieces use `DG_TAMMY_KIT_FRONT_*` / `DG_TAMMY_FRONT_*`
  (two prefixes in play), wardrobe extractions are unregistered `piece_NN.png`
  with an ID/naming pass explicitly still owed (REDRAW-CHECKPOINT.md:
  "do not quote '57' or '104' as the production piece count").
- No asset index / manifest (no file listing what assets exist, where, at
  what version, with what status). `designs/` holds ~100+ files with no
  index (the TAMMY-LOOKS-INVENTORY.md in the cut folder is a start, not a
  repo asset index).
- No color-codes dir, no style-plates dir (see §4/§12).

---

## 22. RIG / PUPPET SYSTEM — 🟡 PARTIAL (the most real system in the repo; with an unresolved fork and known blockers)

**What exists — real and proven:**
- `rig/build_puppet_template.py` (575 lines, deterministic rebuild-from-code)
  → `rig/DG_PUPPET_TEMPLATE.blend` + `rig/DG_TEST_PUPPET.blend`, Blender
  **5.2.3 LTS** headless under `xvfb-run -a env -u PYTHONPATH`.
- Verified by structural dump: **37 bones** (Gumball tree + CTRL_MOUTH/EYES/
  VIEW/GAZE), **24 drivers**, mouth = 10 drawings in Preston Blair order
  behind FIX-mode Time Offset driven by `CTRL_MOUTH`, eye sandwich
  (white/pupil/lines/lid × L/R) = 4 states behind Time Offset driven by
  `CTRL_EYES`, `POSES_LIBRARY` action (STD_STAND/WAVE/AKIMBO/HEAD_TILT),
  view sets FR/TQ/BK sharing one armature, `PUPPET` root-empty spin handle
  (the §6.5 gotcha fix — armature-only rotation was proven a no-op).
- `rig-proof/`: 18 PNGs + 4 contact sheets, eye-checked: turntable (base TQ /
  FRONT / spin 40° / spin 90° edge-on / BACK), mouth strip ×6, eye set +
  gaze-right, poses WAVE/AKIMBO. `rig/render_proof.py` ships the corrected
  proof script. `docs/RIG-SYSTEM.md` (227 lines) documents the full grammar
  with sources (Gumball XFL measured from the owner's own files,
  Mochiichao house standard, Blender Manual, Blender Studio).
- `docs/puppet-structure-gumball.md` + `rig/gumball-structure.json`
  (56 symbols): the measured Gumball reference the template is wired from.
- CUT 001R piece sets (see blockers below) are the first real character
  art for the template.

**Known blockers (CUT 001R, from REDRAW-CHECKPOINT.md — read, not inferred):**
1. **Step-1 pieces owner-REJECTED 2026-11-11 08:42 CT** (geometric-mask
   separation: visible oval head mask-cut, limbs split by straight lines —
   "not industry standard"). The `pieces/` set (12 files) is SUPERSEDED;
   puppet renders built on them are void. Standing lesson: reassembly math
   (coverage 1.0000, mean abs diff 0.12) does NOT make a separation good.
2. **Redraw lane state (2026-11-11 PM):** painterly set (38 pcs, joint test
   pass; final reassembly visual unverified) + clean settei-style O1 set
   (25 pcs, 3 gates run) + O2 set (14 pcs — **torso lace-panel hole fill
   still owed**: ~50,127 interior transparent px; blue hair shows through
   the chest; "DO NOT present O2 as finished") + KIT set (21 pcs — assembly
   + joint test pass, bare ears verified, brows sit slightly high, residual
   noted) + wardrobe 03-panel extractions (**104 extracted comps incl.
   12 header-label fragments + unknown bleed comps; ID/naming pass pending;
   registration onto canvas NOT done**). **Puppet build (step 2) has not
   started.** No Tammy puppet `.blend` exists — only the template and the
   test puppet.
3. **Kit assembly blockers, resolved but recorded:** hoop earrings on the
   head base (EARRING LAW: no earrings anywhere — the kit's base heads
   wrongly show hoops; v2 fix verified numerically: ZERO opaque px in hoop
   zones, skin readings at sample points); boots floating under bare feet
   (the brief's wording; in the checkpoint the legs/boots issue is the
   pelvis-to-legs 15px seam band at y1215–1230 + boots with ankle stubs as
   the overlap solution — the seam is flagged for the rig stage, not yet
   proven in a puppet).
4. **TQ view set not built** (FRONT set only; TQ is "the NEXT set after
   this one"); no side (SD) set exists in the donor or the grammar.

**The unresolved fork — the audit's sharpest finding in this discipline:**
`docs/RIG-SYSTEM.md` builds **flat Grease Pencil cutout puppets**. But
`docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md` §6a (owner law,
2026-11-10 19:42 CT) rules the flat GP cutout "a cute little trick for a
five year old, not anime" and orders **3D-that-looks-2D**: 3D toon mesh +
Line Art outlines + cel shader + EEVEE, with the §6b test-puppet
retirement ("too simple, elementary, amateur… never appears in a proof
visual again"). §6f records the 3D Tammy head v6 as PROVEN (turntable
front/40°/90°/back + mouth/eye swaps, anchors PASS) — **but** with two
honest limits: Blender's Line Art modifier generates **0 strokes in 4.5.3
headless** (outlines are inverted-hull, not the Ghibli Line Art path) and
the Time Offset modifier is **proven broken at render in 4.5.3** (mouth
0.0% even at face close-up; swaps moved to swapped 3D meshes). Meanwhile
PRODUCTION-PLAN.md (2026-11-11, the *newest* production order) builds CUT
001R on the **GP cutout template** again. So the repo currently carries
**two rig methods under two owner orders of different dates**, and the
newest cut order uses the method the earlier law called a five-year-old's
trick. This fork needs an explicit owner ruling or a parent decision
recorded before CUT 001R's puppet build — building the puppet on the wrong
fork burns the lane. (Note also: `rig-proof/` still ships renders of the
retired test puppet; per §6b those should not appear in proof visuals.)

**Also missing:** per-character puppets (0 of 7 cast rigged; Tammy's is
step 2, not started); pose libraries beyond 4 test poses; any puppet in a
shot; any animation test on the template with real character art.

---

## 23. AGENT-STUDIO ORCHESTRATION (bonus — read per brief) — 🟡 PARTIAL

**What exists — real code, thin nodes:**
- `production/agent-studio/pipeline/graph.py`: a real LangGraph `StateGraph`
  (intake → script → manga_storyboard → art_route → qa → owner_gate →
  cast_log) with `InMemorySaver` checkpointer and a real `interrupt` at the
  owner gate. Smoke test passed (exit 0; stops at owner gate; cast_log does
  not run pre-verdict; resume-approve → shipped + logged).
- `production/agent-studio/characters/*.json` (8) + schema + validator:
  8/8 PASS (see §5).
- `production/agent-studio/roles/*.yaml` (scriptwriter, visual_director,
  qa_validator, continuity_keeper + `crew.yaml`).
- `opencode.json` (repo root): read-first law, checkpoint law, landing
  protocol, owner gate, route-switching, hard stops.
- `docs/production/AGENT-STUDIO.md`: honest disposition map (wired /
  phone-side documented-only / not wired + why). The phone-side items
  (Mobile-Harness, AndroidHarness, Termux+OpenCode, etc.) are correctly
  marked as not installable from the repo side.

**What is paper-only / thin:**
- The graph's `script()` and `manga_storyboard()` nodes return one-line
  placeholder strings (see §2/§7). `art_route()` picks a route string by
  keyword; its `art_assets` entry is literally
  `"{cut_id}-asset-pending-via:{route}"`. `qa()` reads JSON metadata; it
  cannot judge art. The graph is a **real state machine around stub
  workers** — the orchestration exists, the work inside the nodes does not.
- No node does genga, douga, background, composite, sound, or voice work.
  The graph's stage list ends at cast_log; there is no layout, animation,
  compositing, or post node at all.
- `SKILLS.md` routes are real docs/scripts where they point at real things
  (Horde route, rig standard, clean extraction) and pointers where they
  point at plans (LoRA pipeline, MiniMax H3 — see §24).

---

## 24. TOOL WIRING (named vs installed) — 🟡 PARTIAL

**What exists in the repo (real):**
- `tools/image-routes/horde_client.py` + `horde_wai.py` — the exact Horde
  clients that ran the 9 accepted hero portraits (denoise 0.45/0.52).
- `rig/build_puppet_template.py` + `rig/render_proof.py` — real, run,
  verified (Blender 5.2.3, borrowed from another lane's restored copy;
  the archive download was crawling and killed).
- `production/agent-studio/validate_characters.py`, `pipeline/graph.py` +
  `smoke_test.py` — real, run, passing.
- `designs/build_cover.py` / `build_cover_v3.py` — real, rerunnable cover
  builders; cover v3 approved.
- Extraction tooling: rembg venv + background-distance keying scripts
  (`pieces-v2/build_kit.py`, `extract_wardrobes.py`, `verify_kit.py`) —
  real, run, with measured results.

**What is named but NOT wired (tool list ≠ toolchain):**
- `docs/PIPELINE-TOOLS.md` lists 16 tools (ComfyUI + LoRA + ControlNet +
  IP-Adapter/PuLID, Clip Studio Paint EX, Photoshop, Toon Boom Storyboard
  Pro/Harmony, Krita, Blender, OpenToonz, TVPaint, Live2D, After Effects,
  RETAS, Spine, Character Creator/iClone, Anima checkpoints). Of these,
  **none is installed, configured, or proven running from this repo** except
  Blender (borrowed copy) and the ComfyUI/Horde routes (used via external
  services/venvs, not in-repo installs). "All tools above can be
  installed/wired on the production machine" is a claim about the future,
  not a state.
- OpenToonz — the named exposure-sheet/timing backbone — has no project,
  no install record, no test in the repo. Toon Boom / Clip Studio / TVPaint
  / Live2D / After Effects: no licenses, no installs, no files.
- ComfyUI LoRA training: no workflow files in the repo, no trained LoRA
  (see §5). MiniMax H3: diffusion + VAE downloaded, text encoder pending,
  GitHub release pieces + TeraBox "in progress" — landing in pieces, not
  a working tool.
- Gemini connector: dead (revoked key, 403). Kontext/Qwen Spaces: quota-bound
  fallbacks. The route-switching law exists because routes keep dying;
  the law is real, the stable toolchain is not.

---

## 25. THE 2026-11-10 "100% PRODUCTION SYSTEM" CLAIM — HONEST READING

The claim, as recorded in `docs/production/README.md` ("Core system is
complete. Muse can now operate as a production studio instead of inventing
process"), was true about **one thing** and false about the thing it sounds
like.

**What it actually covered (real, and valuable):**
- The law layer: BIBLE.md + CAST.md rulings + the production-standards docs
  + the operating rules + the checklists. A new lane can open the repo and
  know what is banned (still-pans, mask-cuts, whitewashing, slimming,
  crop-slides), what the rates are (24 fps, on-twos), what the gates are
  (DIFF-REPORT, joint test, likeness gate, owner gate), and what the
  character locks are. That is a genuine achievement for one day's work
  (2026-11-10) and it has already caught real failures (the CUT 001
  draft self-rejection, the mask-cut rejection, the v1 head kill).
- The likeness pipeline design (Phase 0–5) and the image-generation routes
  (Horde recipe proven on 9 accepted portraits; Argon settei canon).
- The rig template + its proof set (built 2026-11-10, verified by
  structural dump + renders).
- The agent-studio wiring (2026-11-11): real graph, real specs, real
  validator, real owner-gate interrupt.

**What was paper-only (a doc describing a stage is not the stage existing):**
- Every animation stage (storyboard, layout, genga, douga, cleanup, shiage,
  compositing) — described in ANIME-PRODUCTION-STANDARDS.md and the episode
  checklist, with zero artifacts, zero templates, zero tool installs.
- Backgrounds, sound, music, delivery specs — one line each or less.
- The script — the graph has a node named `script`; there is no script.
- The "production system" had produced, as of the claim, **zero seconds of
  finished anime**. As of this audit (2026-11-11 PM) it still has: zero
  seconds finished, zero cuts composited, zero puppets of any cast member
  built, one cut ordered (CUT 001R, step 2 not started).
- The tool list (16 tools) was presented as "wired for Muse"; the wiring
  was links + names, not installs.

**The fair sentence:** on 2026-11-10 the repo got a **100% complete set of
production *rules* and a working *rig template* and *image routes*** — not a
100% production *system*. The coordinator should retire the "100% production
system" phrasing wherever it appears (it appears in README.md's status line
and in the memory of the claim) and replace it with the staged truth: laws
+ likeness + template + routes DONE; script → board → layout → animation →
composite → post NOT STARTED. Nothing in this audit diminishes the law
layer — it is the reason the failures so far were caught instead of shipped.
It just does not make episodes by itself.

---

## 26. RANKED BUILD ORDER — what must exist before EP1 can be made drawing-by-drawing

Ranked by dependency (each rank unblocks the next; do not start a rank whose
inputs are missing — that is how the mask-cut pieces and the filed draft
happened).

1. **Resolve the rig fork (§22).** Owner or parent ruling, recorded: GP
   cutout template (PRODUCTION-PLAN.md, newest order) vs 3D-that-looks-2D
   (REAL-DRAWINGS law §6a, older order, with the Line Art 0-strokes limit
   on record). Until this is decided, CUT 001R's puppet build must not
   start — it is the most expensive step to redo. (Decision, not work.)
2. **EP1 script + series composition (§1, §2).** Episode list, EP1 beats,
   scene list, dialogue text (character dialogue, in screenplay or agreed
   beat format), runtime target. Without this there is nothing to board.
   Owner is the author/gate; the scriptwriter role + graph `script()` node
   need a real template and a real output.
3. **EP1 manga storyboard / e-konte (§7).** Manga pages with timing
   (seconds + frames) per cut, from the script. This is what sets CUT 002+
   and the whole cut list. Template + first boards.
4. **Shot/cut tracker + schedule (§20).** Cut list with status per cut,
   dependencies, owner-gate queue. Even a single markdown table, kept
   current, unblocks coordination. Schedule with real dates once the
   script exists.
5. **Tammy puppet, FRONT set, on the decided fork (§22, §5).** Finish the
   redraw lane's open items in order: (a) O2 torso hole fill; (b) kit
   assembly into the puppet (parent lane); (c) wardrobe ID/naming +
   registration when called; (d) TQ view set after FRONT gates pass with
   the owner. Rig-ready criteria from CHARACTER-RIG-STANDARD.md are the
   exit gate. Then one puppet per speaking character, in story order.
6. **Voiceover sheet template + voice-weights handoff (§17).** The sheet
   (line/character/voice profile/prosody-emotion/take-sample status/owner
   verdict) and the lip-sync handoff convention with the parallel
   voice-weights lane. The lane owns voices; this repo owns the sheet and
   the mouth-library consumption. Do this now (cheap, parallel-safe) so
   voice samples have somewhere to land when the lane delivers.
7. **Layout sheets + timesheets (§8, §9).** Layout template (camera,
   placement, bg brief, field/frame) + timesheet template (or OpenToonz
   exposure-sheet decision — see rank 9). First layouts for CUT 001R once
   the board exists.
8. **Background plates for Tammy's room (§6).** Location settei + fg/mid/bg
   plates with overscan + parallax plan. First location only; other
   locations follow the script's scene list.
9. **Tool decision + install (§24).** Pick the timing/compositing backbone
   and prove it running: OpenToonz (exposure sheets, free, Ghibli lineage)
   or Blender-only (Grease Pencil timeline + compositor) — one backbone,
   installed, with a hello-world cut through it. Stop carrying 16 named
   tools; carry the 3–4 actually installed. (ComfyUI/LoRA training decision
   rides here too: Kaggle T4 slot for LoRA v2.)
10. **CUT 001R end-to-end (§9–§13).** Layout → 6 genga keys → douga to 48
    drawings on twos (with redrawn in-betweens, not slides) → shiage →
    bg plates → FX layer (sparkle/petal on threes + light sweep) →
    composite 96 frames → MP4 + 48-drawing contact sheet + drawing-count
    card + DIFF-REPORT.md → owner verdict. This is the pipeline proof;
    nothing else scales until it lands.
11. **Coloring spec + style plates (§4, §12).** Hex palette file, cel-shading
    rules, style plate per lighting condition (day/night/interior/dark-pole)
    on Tammy. Needed before CUT 002 multiplies the color surface.
12. **Delivery spec (§18).** Resolution, aspect, codec, audio format,
    platform, file naming for finals, master/archive rule. Cheap to write,
    expensive to retrofit — write it before CUT 001R's composite, not after.
13. **Sound design + music (§16).** Music direction, SFX list/route, spotting
    process, audio post spec. Can start after CUT 001R picture locks; cannot
    finish before the voice-weights lane delivers timed audio.
14. **FX design for Quezada Stand light-bodies (§14).** Design sheet +
    behavior/color spec + test, when his first cut enters the tracker.
    (After CUT 001R; his power is not in EP1's first cut.)
15. **Asset tree + index (§21).** Build the ASSET-MANAGEMENT.md tree for
    real, move existing files into it, publish an asset index. Do this
    when CUT 001R lands so the second cut inherits structure instead of
    improvising it. (Deliberately late: reorganizing mid-redraw would churn
    the lanes.)

---

## 27. WHAT THE COORDINATOR MUST WIRE NEXT (short list)

1. **Get the rig-fork ruling** (rank 1) — one owner/parent decision, recorded
   in BIBLE.md or PRODUCTION-PLAN.md, before any puppet-build lane launches.
2. **Commission the EP1 script** (rank 2) — brief the scriptwriter role with
   a format template; the owner authors/gates. No downstream lane starts
   until a script exists.
3. **Stand up the cut tracker** (rank 4) — one file, one owner; every lane
   reports cut status there, not in chat memory.
4. **Wire the voiceover sheet + voice-weights handoff** (rank 6) — template
   file + a named contact point with the parallel voice-weights lane; the
   owner gates each voice by hearing samples.
5. **Pick and prove the timing/compositing backbone** (rank 9) — OpenToonz
   or Blender-only; one install, one hello-world cut, no more 16-tool list.
6. **Retire the "100% production system" phrasing** (§25) — replace with the
   staged truth in README.md and in lane briefs, so no lane plans against a
   system that does not exist yet.
7. **Close CUT 001R's open blockers in order** — O2 torso hole fill, kit
   assembly into the puppet, wardrobe ID/naming pass — and do not present O2
   as finished until the hole fill lands (REDRAW-CHECKPOINT.md's own words).
8. **Do not build a voice system here** — the parallel voice-weights lane
   owns selection, profiles, weights storage (ONE-STORE RULE), and proof
   samples. This repo's only voice work is the voiceover sheet (§17).

---

## APPENDIX — SOURCES CHECKED (all paths relative to the audited clone)

- `docs/BIBLE.md` (500 lines), `docs/CAST.md` (1,432 lines), `docs/VISION.md`
- `episodes/ep01/PRODUCTION-PLAN.md`, `episodes/ep01/cut001r-tammy-puppet/CHECKPOINT.md`,
  `episodes/ep01/cut001r-tammy-puppet/REDRAW-CHECKPOINT.md`,
  `episodes/ep01/cut001-tammy-weight-shift/NOTES.md`
- `docs/ANIME-PRODUCTION-STANDARDS.md`, `docs/PIPELINE-TOOLS.md`, `docs/RIG-SYSTEM.md`
- `docs/production/README.md`, `MUSE-OPERATING-RULES.md`, `CHARACTER-RIG-STANDARD.md`,
  `EPISODE-PRODUCTION-CHECKLIST.md`, `ASSET-MANAGEMENT.md`,
  `COLOR-AND-BACKGROUND-STANDARDS.md`, `REAL-DRAWINGS-AND-LIKENESS-LAW.md`,
  `UNCENSORED-IMAGE-PIPELINE.md`, `templates/TIMESHEET-NOTES.md`
- `production/agent-studio/` — `characters/*.json` (8), `pipeline/graph.py` (read in full),
  `pipeline/smoke_test.py` (referenced), `roles/*.yaml`, `SKILLS.md`,
  `schema/character.schema.json`, `validate_characters.py`, `CHECKPOINT.md`
- `opencode.json`, `docs/production/AGENT-STUDIO.md`
- `rig/` — `build_puppet_template.py`, `render_proof.py`, `DG_PUPPET_TEMPLATE.blend`,
  `DG_TEST_PUPPET.blend`, `gumball-structure.json`, `CHECKPOINT.md`
- `rig-proof/` — 18 PNGs + 4 contact sheets (counted on disk)
- `episodes/ep01/cut001r-tammy-puppet/pieces-v2/` — `kit/` (21 files),
  `pieces-kit/` (21 files), `proofs/` (3 PNGs), `wardrobes/` (104 comps),
  `gen/` sheets A–G; `pieces/` (12 files, SUPERSEDED)
- `episodes/ep01/cut001-tammy-weight-shift/douga/` (72 jpgs) + draft MP4
- `docs/WORK-LOG.md`, `docs/puppet-structure-gumball.md`,
  `docs/research/COVER-DESIGN-NEGATIVE-SPACE-2026-11-10.md`
- Repo-wide greps: script/storyboard/e-konte, voice/music/sound/SFX/dialogue,
  1920/1080/4K/delivery/schedule, background/multiplane/overscan/layout/composite,
  color/palette; directory search for script/storyboard/layout/background/sound/
  final/composite dirs (none found); `git log` (main @ `fd8190a`).

**Voice scope update incorporated:** owner 2026-11-11 13:14 CT — AI voiceovers
from a top-level prosody-capable voice-weights system, one voice per character,
built by the parallel voice-weights lane; voiceover sheet wired here (§17).
