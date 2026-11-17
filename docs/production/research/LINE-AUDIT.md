# DREAM GIRL PRODUCTION LINE — AUDIT vs THE V4 SHOW BAR
**Audit date:** 2026-11-14 ~10:02–10:40 CT · **Auditor:** audit lane (read-only; no merges, no repo edits)
**Workdir:** `~/workspace/_dg-production-line-v4-20261114/audit/`
**Repo clone audited:** `~/workspace/dream-girl/` (HEAD `c7754ec` at audit time; branch not recorded — clone state as found)
**Tier definitions (per brief, not redefined):** V3 = the floor for the show (all phases show-level). V4 = V3 + full secondary motion (hair/robe/cloth), clean effects, consistent across cuts, in all three phases. V5 = real anime (V4 + full production grammar: timing, acting, camera). V6 = beyond the ceiling.

## 0. HEADLINE FINDING — THE V4 BAR AS STATED CANNOT BE MEASURED ON A 24 FPS TIMELINE

The brief sets the V4 bar at **42+ drawings/sec**. Every deliverable on disk plays back at a **24 fps master** (ffprobe-verified, §2). At 24 fps the maximum possible number of distinct exposures per second is **24 drawings/sec (on ones)** — one new drawing per frame. **42 drawings/sec exceeds the frame budget of the timeline itself.**

That leaves only three readings, and the line must pick one before any cut can be gated V4 on dps:
- **(a) 48 fps master** — playback moves to 48 fps, where 42 dps is reachable (and the scene-builder skill's "12 → 24 → 40/48+ dps" sketchbook-to-real ramp already implies a 48 fps top register). Nothing on disk plays at 48 fps today; every assembly, safety check, and gate assumes 24 fps.
- **(b) Summed per-layer counting** — character + hair + cloth + effects layers each contribute drawings in the same second, and the total is summed (e.g. 12 body + 12 hair + 12 cloth + 6 FX = 42). No doc defines this counting rule, and no gate report counts this way — all dps figures on record are single-layer unique-drawing counts.
- **(c) The bar is mis-set** — 42 dps was meant as an aspiration, not a measurable rate.

Until the parent picks (a) or (b) and writes the counting rule down, **no cut can pass or fail V4 on dps** — the number is unmeasurable. Everything in §4 is therefore computed two ways: at the brief's 42 dps, and at the repo's own documented 12 dps floor (on twos), so the parent can see both.

A second calibration fact: real TV anime does **not** run a flat drawings-per-second rate. TIMING-STANDARD §9 (sourced): a TV episode runs ~300 cuts and **4,000–5,000 drawings for ~21 minutes** of story; Victory Gundam production interview: ~3,500 drawings per episode (one director used ~6,000 and was scolded). A flat 12 dps × runtime already overcounts real TV by ~6×, because real TV buys its density with **holds, bank material, and modulation** — not by drawing every second at full rate. A flat 42 dps bar is ~20× real TV episode volume (§4). The V4 bar needs a **holds/banks economy written into it**, not just a bigger flat number.

---

## 1. METHOD DOCS — WHAT THE LINE IS SUPPOSED TO DO vs WHAT ACTUALLY HAPPENS

Read in full (or, for TIMING-STANDARD, in full at 474 lines; REAL-STUDIO-GAP-AUDIT in full at 1,035 lines). Repo clone `~/workspace/dream-girl/`.

### 1.1 `docs/ANIME-PRODUCTION-STANDARDS.md` (53 lines)
**Says:** 24 fps playback; on twos (12 dps) standard, threes (8) slow, ones (24) action; framerate modulation inside a cut; timesheets (144f = 6s); 8-stage pipeline (e-konte → layout → settei → genga → douga → shiage → compositing → post); multiplane/parallax, moving backgrounds, planned camera angles; banned: a still held 3+ s with only pan/zoom/lighting.
**Actually happens:** the rate rule is honoured as a *target* and missed as a *measurement* — every measured cut is below 12 dps (§2). The 8 stages exist as docs; stages 6–8 (shiage, compositing, post) have no wired tool running on episode cuts. Multiplane exists only in BG plates (BOOK layers, §5); douga cuts are flat single-layer stills concatenated in ffmpeg, not multiplane composites.

### 1.2 `docs/production/ANIME-FPS-AND-CONSISTENCY.md` (119 lines, v1.1, 2026-11-11)
**Says:** twos default (12 dps), threes calm, ones peaks; per-action grounded frame budgets (blink 4–12f, head turn 10–16f, walk step 12f, etc.); settei → layout → enshutsu → genga → sakkan → douga → douga-check → shiage → satsuei; timesheet + frame map are the control documents; **tweening, not interpolation** (owner 22:36 CT binding): each inbetween a clean solid drawing on a tween curve, never a blend; per-effect timing (sparkle 2–6f, swirl 24–36f, transformation 12–31 s measured).
**Actually happens:** the per-beat timing tables are real and used (CUT101 V4 beats are boarded A 12 dps / B ~4 dps hold / C 8 dps threes / D 12 dps). The sakkan role is played by the owner's eye + lane eye-gates, not by a staffed role. **No satsuei (compositing) stage runs.** The tweening rule is honoured in method (no RIFE/interpolation on cel layers) but the *result* is not tweened motion — it is discrete generated drawings with redraw variance dominating the motion step (TIMING-STANDARD §2: redraw variance ~30–60 mean|diff| per detailed full-colour cell).

### 1.3 `docs/production/PIPELINE-V2-DRAWN.md` (128 lines)
**Says:** official cuts are separately drawn cels: genga keys + douga inbetweens, clean line art freshly stroked from on-model construction, shiage (flats + cel shadow + highlight, locked to model colours), composite over an anime-standard BG with a real camera move / multiplane + SFX. Method of record: pose a 3D toon rig → render clean line art + cel → clean and lock colour. AI inbetweeners (ToonCrafter, AnimeInbet, RIFE-anime) **not used on likeness-locked faces**. Every cut ships `DIFF-REPORT.md` + key-pose contact sheet. Tools: Blender Grease Pencil, Krita or Tahoma2D as frame source.
**Actually happens:** CUT101 V4 follows the *counting* half (distinct drawings, DIFF-style gating by eye, contact sheet) but **not the construction half**: keys and douga are built-in generations conditioned on neighbouring keys + the official sheet — no 3D toon rig render underlies them (the CUT101 V4 checkpoint explicitly records the Blender puppet/rig route as DEAD for this cut by owner order, and "NO rig pieces used"). No `DIFF-REPORT.md` was found in the CUT101 V4 folder (gates are `GATE-REPORT-DOUGA-A.md` + `GATE-REPORT-ASSEMBLY.md`, eye-judged, not pixel-diff reports). No shiage pass is recorded for any douga cut — cells ship as generated, not as flats + cel shadow + highlight locked to model colours. No BG composite: CUT101 V4 frames are square cells pillarboxed over a blurred copy of themselves, not cels over a BG plate.

### 1.4 `docs/production/TIMING-STANDARD.md` (474 lines, CURRENT)
**Says:** headline unit = new drawings/sec; floors: credits/chibi 8 dps, scene body 12 dps, action accents 24 dps, **≤ ~3 dps = FAILED class**; hold cap 24f (1 s) unless a charted dramatic choice; one timing chart per scene; beat maps for every scored piece; a timing-profile checker (§11) that reports effective dps, hold distribution, longest near-static run, interpolation/uniform-rate flags.
**Actually happens:** the floors are the honest yardstick — and both measured intro cuts are BELOW BAR by the doc's own numbers: CUT 000A v5, 83 unique / 12.00 s = **6.92 dps**; CUT 000B, 70 usable / 13.33 s = **≈5.25 dps** (TIMING-STANDARD §2/§11, XSHEET-EP01-INTRO.md F1). **Only one filled timing chart exists in the repo** (`episodes/ep01/timing/XSHEET-EP01-INTRO.md`, 000A + 000B only). **No beat map exists for any piece. No timing checker exists** — §11 is a specification, not a tool; all dps figures are hand-counted from frame maps. No audio bed exists at all (VOX-DIARY owed).

### 1.5 `docs/production/REAL-STUDIO-GAP-AUDIT.md` (1,035 lines, audit 2026-11-11 PM, main @ `fd8190a`, with a 2026-11-11 ~14:30 addendum)
**Says (scoreboard, 24 disciplines):** EXISTS 3 · PARTIAL 10 · MISSING 10 · IN PROGRESS 1. MISSING at audit time: series composition, script, backgrounds+layout, storyboard/e-konte, layout sheets, genga, douga, cleanup/shiage, compositing, sound+music, schedule/tracking. The "100% production system" claim (2026-11-10) is judged false as a system — true only as a *rules* layer.
**What changed since (addendum + this audit's file checks):** script + series composition now EXIST in text form (`episodes/ep01/script-part1-v1.md`, `script-part2-v1.md`, `script-draft-v1.md`, `storyboard-e-konte-v1.md` — text e-konte, not drawn manga pages — `SERIES-COMPOSITION.md`; EP1 = three parts, ~32:20). Background plates now EXIST (42 BG + 14 BOOK PNGs counted in `production/backgrounds/`, §5). Storyboard/e-konte, layout sheets, genga/douga-as-studio-stages, cleanup/shiage, compositing, sound/music, schedule/tracking remain as the audit found them: **described, not built**. The rig fork the audit flags (§22) is still unresolved on paper: GP cutout template vs 3D-that-looks-2D under two owner orders of different dates — and CUT101 V4 resolved it *for one cut only* by owner order (douga way, no puppet), not as a line decision.

### 1.6 `docs/production/STUDIO-TOOLCHAIN.md` (230 lines, v2, 2026-11-11 ~14:25 CT)
**Says:** Blender Grease Pencil is the rig/animation core; Tahoma2D for cleanup/in-betweening/compositing; Krita for manga templates; Rhubarb lip sync; Natron for node compositing (Blender compositor default for puppet cuts); RIFE/RealESRGAN for upscale/interp; ffmpeg proven. Status column is honest: most tools IN FLIGHT (download/extract retrying through a disk-write wall) or BLOCKED (OpenToonz — no /dev/fuse, no Linux build; Tahoma2D carries the role).
**Actually happens:** as of this audit, Blender + ffmpeg are the only tools with proven runs on episode cuts. Tahoma2D now exists on local disk (`~/workspace/tools/tahoma2d/`, plus wire-in workdirs `_tahoma2d-wirein-20261112`, `_disk-stage-20261113/stage-tahoma2d-wirein-20261113`) but **no CUT101/intro/AMV gate report records a Tahoma2D pass** — the douga cuts were built with the built-in generator + ffmpeg concat, not through Tahoma2D cleanup/composite. Natron: no installed copy found (only a `natron-card-look-kit` under `~/workspace/proof-verify/tools/`); STUDIO-TOOLCHAIN still lists it IN FLIGHT. Rhubarb: no voice audio exists to lip-sync to. See §5.

### 1.7 `docs/production/BG-PIPELINE.md` (167 lines, v2)
**Says:** full anime BG department chain (bijutsu settei → art board per TOD → layout/BG genzu → BG painting → BOOK overlays → satsuei); 2D vs 2.5D vs 3D rule table per shot type; v002 "TV BG" look (real lights, no ink lines on BGs, Kuwahara brushwork, per-TOD grade LUT); hybrid comp template `tools/comp/build_hybrid_shot.py`.
**Actually happens:** this is the most-built pipeline section after likeness. 42 BG plates + 14 BOOK plates exist in the repo; `tools/bg/render_plates.py`, `build_set.py`, `make_sheets.py`, `post.py`, `tools/comp/build_hybrid_shot.py` are real code. Honest status (§5 of the doc): sets are "procedural blockout-to-mid-detail… read as anime BG *layouts / mid-quality BGs*, not yet as hand-painted feature-film BGs (no hand paint-over pass)". **No douga cut on disk composites its characters over these plates** — CUT101 V4 uses blurred-cell pillarbox, not the BG plates; the hybrid comp proof is a template/proof, not a cut.

### 1.8 `docs/production/EPISODE-PRODUCTION-CHECKLIST.md` (30 lines)
**Says:** per cut — storyboard/e-konte with timing, layout, target rate decided, keys from settei/rig, actual drawing changes at target rate, multiplane layers, composite with effects only after motion is correct, reject if still + pan; delivery at 24 fps with correct holds, on-model, files in layouts//genga//final/.
**Actually happens:** used as a checklist, not enforced by tooling. The "composite with effects" and "multiplane layers" boxes cannot be ticked for any douga cut on disk. File layout `layouts/genga/final/` per episode does not exist on disk for EP01 douga cuts (cuts live in lane workdirs + branches).

### 1.9 `docs/PIPELINE-TOOLS.md` (55 lines)
**Says:** 16 tools (ComfyUI+LoRA+ControlNet+IP-Adapter/PuLID, Clip Studio Paint EX, Photoshop, Toon Boom Storyboard Pro/Harmony, Krita, Blender, OpenToonz, TVPaint, Live2D, After Effects, RETAS, Spine, Character Creator/iClone, anime checkpoints). "All tools above can be installed/wired on the production machine."
**Actually happens:** per REAL-STUDIO-GAP-AUDIT §24, of the 16 only Blender is installed/proven from the repo and the Horde routes run via external services. The doc is a shopping list, not a toolchain. It names no compositing/satsuei owner and no cleanup owner.

### 1.10 `skills/dream-girl-scene-builder/SKILL.md` (203 lines)
**Says:** idea → shots → timestamps → camera → actions → dialogue → references → one copy-paste generation prompt; timestamps tile exactly at 24 fps; twos default, ones action peaks, threes labelled slow beats; one horizon line per shot; likeness lock binding (anchors per character, skin-tone lock, body fidelity); logo composited in post, never generated; sketchbook-to-real transition ramps **12 → 24 → 40/48+ dps** as colour bleeds back.
**Actually happens:** the skill is the most-used pre-production instrument (it is how scenes get directed), and its rate language is followed at plan level. Its 40/48+ dps top register is the only place in the repo where a >24 dps number appears — and it is never reconciled with the 24 fps master (see §0). Voice refs: **0 of 8 held** (skill states this outright) — every dialogue line in every generated prompt is `voice ref TBD`.

---

## 2. MEASURED DELIVERABLES

All four files probed with ffprobe by this audit (full-decode frame counts). Sizes match the gate reports byte-for-byte. dps figures are taken from gate reports / frame maps / timesheets — **not re-derived by pixel-diff here** (no timing checker exists, TIMING-STANDARD §11).

| Deliverable | File (as found on disk) | Res / fps / frames / duration (ffprobe, this audit) | Unique drawings / dps (source) | Compositing? | Gate verdict / known defects |
|---|---|---|---|---|---|
| **CUT101 V4** (best current episode cut) | `_cut101-v4-20261113/episodes/ep01/cut101-quezada-morning/cut101-v4/dreamgirl_ep01_cut101_v4.mp4` — 17,823,773 B, sha256 `62e1cfdf…` | 1920×1080, 24 fps, **480f, 20.000 s** | **153 unique / 20.0 s = 7.65 dps** (GATE-REPORT-ASSEMBLY.md) — beats: A 12 dps, B ~4 dps (boarded hold), C 8 dps (threes), D 12 dps | **NO** — ffmpeg concat of stills; square douga cells 1080×1080 centred over a blurred copy of the same cell (pillarbox); keys full-bleed 16:9; no BG plate, no multiplane, no grade pass, no FX comp | Own-eyes PASS, Tier **V2** (gate's own grading; weakest phase: post-production assembly). Defects disclosed: 1-frame C→D boundary drift (f432, concat rounding); pillarbox reframing key→douga; B1 faint breath wisp; A1 head turn fast by c04; A5 1-panel hand wobble; C holds. Safety PASS (0 flashes). **No audio — VOX-QUEZADA MISSING_CLIP.** |
| **S1 intro v1** (assembly of 6 cuts + poster) | `_intro-assembly-20261113/dream-girl-intro-v1.mp4` — 63,982,325 B, sha256 `a2bab9db…` | 1280×1280, 24 fps, **2391f, 99.625 s** | **Overall dps UNMEASURED** (no unique-frame count for the assembled file). Per-segment dps from their own records: 000A v5 6.92 dps (83/12.0 s); 000B ≈5.25 dps (70/13.33 s); 000C v1 3.93 dps (36/9.17 s — v3, the version in the intro, dps UNMEASURED); 000E 6.61 dps; 000F 19.00 dps; 000D v1 dps UNMEASURED; 000A v6 (the version in the intro) dps UNMEASURED | **NO** — ffmpeg concat demuxer, stream copy; poster segment pillarboxed (1240×1754 portrait → 905×1280 + black pad); no grade, no FX comp, no audio | Gate PASS (7 midpoint frames read, segment order verified, I-frame at every boundary). 99.625 s vs 90 s target (~10 s over; owner judges trim). No audio on any segment. Valerie + Montray not in the poster (FRAME-MAP). |
| **AMV v1** (Quezada "ROCKSTARSH!T") | `_quezada-reel-230-20261112/assembly/quezada-amv-v1.mp4` — 98,215,504 B, sha256 `66541d5f…` | 1280×1280, 24 fps, **3600f, 150.000 s** | **dps UNMEASURED as a whole** (19 segments of mixed sources: CUT101 V2, video-ramp, douga v1, Stand demos, turnaround, beats; per-segment rates not consolidated). Gate's own tier: "Lane D / V2-level intro-usable material, NOT V5/V4" | Edit assembly only (ffmpeg concat + mux); no satsuei; song + V2 room-tone bed 0:00–0:20 only; talking-shot voice absent by construction | Own-eyes PASS (55 frames read, 18 clean hard cuts). Safety PASS (15 general flashes, 11 red, max 2/s). Disclosed: ramp subtitle "…you're early." burned in 0:20–0:22.5; douga v1 red shirt; forearm glyphs read as invented kanji; 000B pink letterbox bands inside source; last ~13 s silent closing hold. |
| **AMV v2** (edit pass on v1) | `_quezada-reel-230-20261112/assembly/quezada-amv-v2.mp4` — 78,240,259 B, sha256 `bb2da96f…` | 1280×1280, 24 fps, **3600f, 150.000 s** | **dps UNMEASURED as a whole** (same 19-segment timeline; 2 card swaps of 36f each; content identical to v1 except cards + split grade) | Edit assembly only; split-screen grade reworked (close 2×, grain, contrast 0.90, hue s=0.88); audio byte-identical to v1 (MD5 `fa41d23d…`) | Own-eyes PASS. Safety PASS on deliverable (21 general / 6 red flashes, runs 0.0 s) — **after 3 failed safety rounds**: CRF-24 recompression itself created chained flashes (red run 3.083 s, general run 2.5 s) before the grade fix. Disclosed: white dread tips read as void (255,254,255 vs 255 void — unfixable in ffmpeg in this build); poster at 0:25–0:30 not the brief's 0:45–1:15 (hook douga unkeyable); split bands read as same image at different scales in full-frame moments. Tier V2 (gate's own grading; weakest phase: post-production assembly). |

**Pattern across all four:** playback specs are consistent and verified (24 fps, exact frame counts, safety PASS on all four). **Drawing density is the failing axis everywhere it is measured** — best measured cut 7.65 dps vs the repo's own 12 dps floor (64% of floor) and vs the brief's 42 dps bar (18% of bar). No deliverable has compositing in the satsuei sense; "assembly" everywhere means ffmpeg concatenation, not a composite. No episode cut has any audio.

**Recent gate reports found (all read or listed):** CUT101 V4 `GATE-REPORT-DOUGA-A.md` + `GATE-REPORT-ASSEMBLY.md`; intro assembly gate (checkpoint + `gate/` + `gate-strip.jpg`); AMV `GATE-REPORT-AMV-V1.md`, `GATE-REPORT-AMV-V2.md`; scene gates for guardian-formation, point-variations, battle-beats, talking-shots, fill-in-12s, B2 (`GATE-REPORT-B2.md`). Every gate is an **eye gate + safety check**; none is a tool-measured dps/composite gate, because the measuring tool does not exist.

---

## 3. PHASE-BY-PHASE GAP LIST

Tier caps use the brief's tiers. "Caps at" = the highest tier the show can credibly claim while this gap stands.

### 3.1 PRE-PRODUCTION (konte / boards / timing)

| # | Gap | Measurement that proves it | Caps at | What closes it |
|---|---|---|---|---|
| P1 | **No timing checker.** TIMING-STANDARD §11 specifies it; none exists. Every dps number on record is hand-counted from frame maps. | TIMING-STANDARD §13.3: "No timing checker exists yet"; XSHEET-EP01-INTRO.md F1/F2 flags. | V2 — no cut can be *proven* at any tier; gates rest on eye + hand counts | Build the §11 checker (span structure → effective dps, hold distribution, longest near-static run, interpolation/uniform-rate flags) and run it on every deliverable; publish the numbers per cut |
| P2 | **One filled timing chart in the whole repo.** XSHEET-EP01-INTRO.md covers 000A + 000B only. Every other EP01 scene has no chart. | `episodes/ep01/timing/` contains exactly one file (listed this audit). TIMING-STANDARD §13.2. | V2 — uncharted cuts cannot claim a rate, a register, or modulation | One xsheet per cut before production, per TIMING-STANDARD §6; frame maps staged on main (currently in lane workdirs — XSHEET F2) |
| P3 | **No beat map, no audio bed, no voice refs for any piece.** | TIMING-STANDARD §13.1; scene-builder skill: voice refs held **0 of 8**; CUT101 V4: VOX-QUEZADA MISSING_CLIP; intro v1: no audio on any of 7 segments | V2 — V4 requires clean effects + consistency "in all three phases"; a silent show cannot pass post-production at any tier above V2 | First beat map + first audio bed (EP01 intro bed is the named first artefact); voice-weights lane delivery + voiceover sheet per cut (REAL-STUDIO-GAP-AUDIT rank 6) |
| P4 | **E-konte is text, not drawn manga pages.** Script + series composition now exist (gap-audit addendum), but `storyboard-e-konte-v1.md` is text; Part 2 has no e-konte; Part 3 has no separate script. | Gap-audit addendum (2026-11-11 ~14:30); `episodes/ep01/` listing this audit | V3 — the show's own law says the storyboard IS a manga and sets CUT 002+; without drawn boards there is no boarded cut list to execute | Drawn manga e-konte per part (Krita template exists — STUDIO-TOOLCHAIN §2 — but no board pages filed); Part 2 e-konte; Part 3 script |
| P5 | **The 42 dps bar is undefined as a measurement** (§0). No doc defines whether it means 48 fps playback or summed per-layer counting. | This audit §0: 24 fps master caps distinct exposures at 24/s; no doc reconciles 42 dps with 24 fps | V3 — the floor itself cannot be gated; lanes work to the 12 dps repo floor while the brief demands 42 | Parent decision, written into TIMING-STANDARD: (a) 48 fps master, or (b) per-layer summed counting rule with the layers named; then re-issue the bar |

### 3.2 PRODUCTION (keys / douga / cleanup / colour / backgrounds)

| # | Gap | Measurement that proves it | Caps at | What closes it |
|---|---|---|---|---|
| R1 | **Drawing density is 40–64% of the repo's own 12 dps floor, 9–18% of the 42 bar.** Best measured: CUT101 V4 7.65 dps; 000A v5 6.92; 000B ≈5.25; 000C v1 3.93; 000E 6.61. (000F 19.00 is a title card, not scene motion.) | §2 table; TIMING-STANDARD §2/§11 | V2 — V3 requires the floor (12 dps) as a *measured* fact, and V4 requires 42 | Throughput + method change, §4 — more drawings per lane-hour alone does not close a 5.5× gap to 42; the counting rule (§0/P5) and the holds/banks economy must be settled first, or the gap is uncloseable by volume |
| R2 | **No cleanup / shiage stage runs.** No Tahoma2D pass, no line cleanup, no flats + cel shadow + highlight pass on any douga cut. Cells ship as generated. | PIPELINE-V2-DRAWN requires shiage; no gate report records one; STUDIO-TOOLCHAIN: Tahoma2D IN FLIGHT at doc date (extraction retrying) | V2 — V3 demands "clean topology" and V4 demands clean effects; raw generated cells are neither cleaned nor colour-locked per drawing | Wire Tahoma2D (now on disk, §5) into the douga path as the cleanup/composite stage with a proof cut; define the shiage checklist per drawing (line close, flat, shadow, highlight, palette check vs settei hex — no hex palette file exists yet, REAL-STUDIO-GAP-AUDIT §4/§12) |
| R3 | **No secondary motion is designed or measured.** Hair/robe/cloth follow-through does not exist as a stage; what moves is redraw variance between fresh generations. | TIMING-STANDARD §2: redraw variance ~30–60 mean\|diff\| "dominates the motion step, so in-betweens add steps but cannot shrink them below that floor"; CUT101 V4 gate: "dread follow-through" is named as carrying a beat, not as a measured layer | V2 — V4 is *defined* by full secondary motion (hair/robe/cloth); zero secondary-motion layers = V4 impossible by definition | A secondary-motion layer in the method (hair/cloth drawn as their own timed layer with its own timing, e.g. settle 10–20f after an action per ANIME-FPS §2) + a per-layer count so it can be gated |
| R4 | **Faces are not held by a tool — only by eye-gating.** No LoRA v2 trained (needs Kaggle T4 + 15–25 approved portraits; STAGED not trained per gap audit §5); likeness rests on prompt conditioning + full-size eye-gates + owner verdicts. Redraw variance is the documented failure mode. | REAL-STUDIO-GAP-AUDIT §5; TIMING-STANDARD §2 (variance floor); CUT101 V4 checkpoint: grids gated cell-by-cell, with FAIL/PARTIAL rounds (A3-r2 0/12, C3 0/12) | V2 — V3 requires "faces held, likeness locked" as a *system* property, not a per-cell inspection lottery | Train/land the personal LoRA v2 (or a named equivalent) and measure face-hold rate (usable-first-pass % per grid) before/after; until then the yield stays ~64% (§4) |
| R5 | **Rig fork unresolved as a line decision; only one cast member has a rig template, zero have a production puppet.** Template: 37 bones, 24 drivers, 10-drawing mouth, 4-state eyes (gap audit §22). CUT101 V4 explicitly rejected the puppet route for that cut by owner order. | REAL-STUDIO-GAP-AUDIT §22; CUT101 V4 checkpoint ("NO rig pieces used", "Blender puppet/rig version… DEAD for this cut") | V2 — V3 needs clean topology + consistent cuts; the line currently has two methods and no ruling on which one the show is | Recorded parent/owner ruling: douga-first (current CUT101/intro method) vs GP cutout vs 3D-that-looks-2D — one method of record for episode cuts, with the other two scoped to intro/packaging only |
| R6 | **Backgrounds are mid-quality layouts, not finished plates — and no cut uses them.** 42 BG + 14 BOOK plates exist, but BG-PIPELINE §5: "read as anime BG *layouts / mid-quality BGs*, not yet as hand-painted feature-film BGs (no hand paint-over pass)". `production/backgrounds/ep01/` shows one location dir (`quezada-room-morning`) in this audit's listing. | Plate counts this audit; BG-PIPELINE §5 | V3 — show-level backgrounds are part of the V3 floor ("composited", multiplane); unpainted plates + zero cuts composited over them = floor not met | Paint-over pass per hero plate (Krita/CSP, named in BG-PIPELINE §5 as the next step); first douga cut actually composited over its plate (see O1) |
| R7 | **No per-cut layout sheets.** No layout file for any douga cut (camera, placement, BG brief, field/frame guide). | REAL-STUDIO-GAP-AUDIT §8 (MISSING, unchanged since); EPISODE-PRODUCTION-CHECKLIST requires layout per cut | V2 — V4/V5 camera grammar cannot exist without a layout stage | Layout template + first layouts for CUT101's successor cut; field/frame + safe-area standard (no resolution/field standard exists either — gap audit §18) |

### 3.3 POST-PRODUCTION (compositing / satsuei, effects, sound, final)

| # | Gap | Measurement that proves it | Caps at | What closes it |
|---|---|---|---|---|
| O1 | **No compositing stage exists. This is the weakest phase on every recent gate — by the gates' own words.** CUT101 V4 gate: "weakest phase: post-production assembly". AMV v2 gate: same verdict. What runs is ffmpeg concat of stills, not satsuei: no layer stack, no multiplane moves, no grade, no light/bloom pass. | §2 table (compositing: NO on all four deliverables); both gate reports' tier lines | V2 — V3 requires "composited" as a floor condition; V4 requires it "in all three phases". A concat is not a composite. | Stand up ONE compositing owner: Natron (install + proof comp — currently not installed, §5) or Blender compositor (named default, no comp scene for any douga cut) or Tahoma2D `.tnz` composite (CUT 001R proof exists per STUDIO-TOOLCHAIN §2). First proof: one douga cut (CUT101 V4 material) re-composited with BG plate + multiplane + grade, gated own-eyes vs the concat version |
| O2 | **No effects stage.** No sparkle/petal element, no Stand FX design sheet, no FX timing on any cut (gap audit §14, unchanged). Quezada's Stand in CUT101 V4 is drawn into the cells, not composited as an effect layer. | REAL-STUDIO-GAP-AUDIT §14; CUT101 V4 gate (Stand "separate" is a drawing achievement, not an FX layer) | V2 — V4 requires "clean effects"; there is no effects layer to judge clean | FX design sheet for the Stand light-bodies (behaviour/colour/timing) + one composited FX pass (O1's proof cut is the vehicle) |
| O3 | **No sound, music, or voice on any episode cut.** Intro v1: no audio. CUT101 V4: VOX-QUEZADA MISSING_CLIP. Only the AMV has audio — a licensed song + 20 s of room tone. No SFX library, no mix spec, no spotting. | §2 table; TIMING-STANDARD §13.1/§13.4; gap audit §16 (MISSING, unchanged) | V2 — a silent episode cannot be V3 ("all phases show-level") in any honest grading | Voice-weights lane delivery + per-cut voiceover sheet + first mix (even a temp bed + SFX spotting on one cut) |
| O4 | **Delivery spec does not exist; frame sizes are inconsistent.** Intro cuts 1280×1280 square; CUT101 V4 1920×1080; poster 1240×1754 portrait pillarboxed into the intro. No resolution, codec, colour-space, or platform standard (gap audit §18). | ffprobe §2; REAL-STUDIO-GAP-AUDIT §18 | V3 — you cannot be "consistent across cuts" (V4's words) with three frame shapes and no delivery spec | One delivery spec (resolution/aspect/codec/colour/audio/platform) written before the next composite, not after; re-frame decision for square intro cuts vs 16:9 episode cuts |
| O5 | **Safety is the one post strength — but it is reactive.** check_flash.py runs and passes on all four deliverables (0 flashes CUT101 V4; AMV v2 needed 3 rework rounds because CRF-24 recompression *created* chained flashes: red run 3.083 s, general run 2.5 s). | Gate reports §2; AMV v2 safety history | — (does not cap tier; it is a pass/fail floor that currently passes) | Keep the checker in the pipeline; add the encode-grade safety re-check as a mandatory step (the AMV v2 history proves the deliverable encode must be checked, not just the master) |
| O6 | **No cut tracker / schedule.** No per-cut status list, no dates, no owner-gate queue (gap audit §20, unchanged). Work is tracked in per-lane CHECKPOINT.md files. | REAL-STUDIO-GAP-AUDIT §20; this audit's own search (no tracker file found in repo) | V3 — a line cannot sustain episode output without a tracker; it can only produce one-offs | One tracker file, one owner, updated per cut (gap audit rank 4 — "even a single markdown table") |

---

## 4. THROUGHPUT MATH (every calculation shown)

### 4.1 The V4 bar (42+ drawings/sec) — demand

Assumptions: flat rate applied to all runtime (no holds/banks economy — see §0 for why this overstates real TV; the numbers below are what the bar *as stated* demands).

| Quantity | Calculation | Result |
|---|---|---|
| Drawings per second (bar) | given | **42 dps** |
| Drawings per minute | 42 × 60 | **2,520 drawings/min** |
| Drawings per 11-minute Part 1 (11:00 = 660 s) | 42 × 660 | **27,720 drawings** |
| Drawings per full episode, 32:00 (1,920 s) | 42 × 1,920 | **80,640 drawings** |
| Drawings per full episode, 32:20 (1,940 s; EP1 actual per gap-audit addendum) | 42 × 1,940 | **81,480 drawings** |

For comparison, at the repo's own 12 dps floor (on twos):

| Quantity | Calculation | Result |
|---|---|---|
| Drawings per minute at 12 dps | 12 × 60 | 720 drawings/min |
| Per 11-min part at 12 dps | 12 × 660 | **7,920 drawings** |
| Per 32-min episode at 12 dps | 12 × 1,920 | **23,040 drawings** |

And reality check vs real TV (TIMING-STANDARD §9): a real TV episode is **~3,500–5,000 drawings total**. So the 42 dps bar demands **16–23× real TV episode volume** (80,640 ÷ 5,000 = 16.1×; 80,640 ÷ 3,500 = 23.0×), and even the flat 12 dps arithmetic demands **4.6–6.6× real TV** (23,040 ÷ 5,000 = 4.6×; ÷ 3,500 = 6.6×). The difference is holds + bank + modulation, which the bar does not account for. **Any throughput plan built on the flat 42 dps number without a holds/banks economy will over-provision by an order of magnitude — or be declared impossible.**

### 4.2 The current grid method — measured supply (CUT101 V4, from its CHECKPOINT.md timestamps)

Method: one 12-drawing grid per generation call (3×4, 1344×1792 → 448×448 cells → 432×432 after gutter trim), conditioned on neighbouring keys + official sheet; every cell eye-gated at full size; 4 calls max per turn (parallel batching).

Observed window (all times from the CUT101 V4 checkpoint, 2026-11-13~14):
- Generation start 21:05 CT → all grids gated 21:45 CT = **40 minutes wall clock**.
- Grid calls in that window: ~20 calls (A1, A1-r2, A2, A3, A3-r2, A4, A3a, A3b, A5, B1, C1, C2, C3, B1-r2, C2-r2, C3-r2, C4, D1, D1-r2, D2 — including FAIL/PARTIAL retries).
- Cells generated: 20 calls × 12 = **240 cells**.
- Usable drawings in the final cut: **153 unique** (gate report) → yield **153 ÷ 240 = 63.75%**.
- Single-call latency: A1 retry landed ~2 min after restart (21:06 → 21:08) — ESTIMATED from checkpoint timestamps, not a stopwatch measurement.
- Beat A subtotal: ~70 drawings, 21:05 → 21:25 (20 min incl. retries).

Derived rates (marked ESTIMATED where the checkpoint gives wall-clock windows, not stopwatch timings):
- Gross generation pace: 240 cells ÷ 40 min = 6 cells/min = **360 cells/lane-hour**.
- Usable pace (peak batch pace, 4-parallel calls + gating inside the window): 153 ÷ 40 min = 3.825/min = **~230 usable drawings/lane-hour**.
- Conservative sequential pace (one grid per 5 min including eye-gating, single lane, no parallel batching): 12 grids/hour × 12 cells = 144 cells/hour gross × 63.75% yield = **~92 usable drawings/lane-hour**.

Downstream of generation (same checkpoint):
- Crop: 20 grids → 240 cells (window 21:45 → 03:30 includes an overnight idle gap — **not usable as a rate; UNMEASURED as active work**).
- Assembly: PIL per-frame render 3.6 s/frame, killed at 81/480; concat route + safety + own-eyes gate 03:30 → 04:05 ≈ **35 min for a 20 s cut** (including one wrong encode + re-encode + 1-frame trim). Assembly is not the bottleneck at current volumes, but the 3.6 s/frame PIL route would be 29 min per 20 s cut if used — the concat route is what shipped.

### 4.3 Lane-hours per part, and parallel lanes needed

| Target | Drawings needed | Lane-hours at peak pace (~230 usable/h) | Lane-hours at conservative pace (~92 usable/h) |
|---|---|---|---|
| 11-min part at 42 dps | 27,720 | 27,720 ÷ 230 = **120.5 h** | 27,720 ÷ 92 = **301.3 h** |
| 11-min part at 12 dps | 7,920 | 7,920 ÷ 230 = **34.4 h** | 7,920 ÷ 92 = **86.1 h** |
| 32-min episode at 42 dps | 80,640 | 80,640 ÷ 230 = **350.6 h** | 80,640 ÷ 92 = **876.5 h** |
| 32-min episode at 12 dps | 23,040 | 23,040 ÷ 230 = **100.2 h** | 23,040 ÷ 92 = **250.4 h** |

Parallel lanes needed (assumption: **40 productive lane-hours per lane per week**; a "lane" here = one generation+gating lane running the current grid method):

| Target | Lanes for 1 part/week (peak) | Lanes for 1 part/week (conservative) | Lanes for 1 part/month, i.e. ~1 part per 4 weeks (peak / conservative) |
|---|---|---|---|
| 11-min part at 42 dps | 120.5 ÷ 40 = **3.0 lanes** | 301.3 ÷ 40 = **7.5 lanes** | 3.0 ÷ 4 = **0.8 lanes** / 7.5 ÷ 4 = **1.9 lanes** |
| 11-min part at 12 dps | 34.4 ÷ 40 = **0.9 lanes** | 86.1 ÷ 40 = **2.2 lanes** | 0.9 ÷ 4 = **0.2 lanes** / 2.2 ÷ 4 = **0.6 lanes** |

Grids framing (same numbers, in the lane's own unit): one 11-min part at 42 dps = 27,720 ÷ 12 = **2,310 grids** gross of yield; at 63.75% yield = **3,623 grid calls**. At 12 dps: 660 grids gross, **1,035 calls** at yield. Per lane-hour: peak pace ≈ 19 grids/hour gross (230 ÷ 12), conservative ≈ 7.7 grids/hour gross (92 ÷ 12).

**What these numbers do and do not say.** They say the current method *can* sustain roughly one 11-minute part per week at the 12 dps floor with 1–3 parallel lanes — the volume is not the blocker at the repo's own bar. They do **not** say the line can hit 42 dps: that needs 3–8 parallel lanes *and* a counting rule that makes 42 measurable (§0), *and* a secondary-motion layer that does not exist (R3), *and* a compositing stage that does not exist (O1). Volume without those stages produces more V2, not V4. They also assume the 40-minute CUT101 window (a peak night with 4-parallel batching and an experienced lane) sustains across weeks; sustained pace will sit closer to the conservative column, and the yield (63.75%) will fall further if face-hold is not fixed (R4).

---

## 5. TOOLING INVENTORY

### 5.1 What is already wired (tool → where it sits → proof)

| Tool | Pipeline stage | Status / proof |
|---|---|---|
| Built-in image generation (grids of 12) | Genga + douga drawing | **WORKING — the only drawing route in production use.** CUT101 V4 (20 grids, 240 cells), all intro douga, AMV fill/B2. No rig under it. Yield ~64%. |
| Free image-gen tool (AI Horde img2img + HF Qwen fallback, auto style_hold + face-likeness verification) | Sheets / likeness / inbetween generation route | Skill exists (`~/workspace/custom-skills/local-free-image-gen/SKILL.md`); workdir `_free-image-gen-20261113` on disk. Used for sheets (e.g. Valerie v4 via Horde img2img). Not the douga route of record. |
| Blender + Grease Pencil (5.2.0 LTS on this box per toolchain correction; template 37-bone puppet) | Rig / puppet; 3D camera/lighting/comp in one file | **Installed, proven on template** (18 proof renders + 4 contact sheets). **Not used on any shipped douga cut** — CUT101 V4 owner order killed the puppet route for that cut. |
| BG pipeline (`tools/bg/*`, `tools/comp/build_hybrid_shot.py`) | Backgrounds (plates + BOOK + hybrid comp template) | **Real code, real plates**: 42 BG + 14 BOOK PNGs in `production/backgrounds/`; per-TOD LUTs; hybrid 2.5D projection template. Plates are mid-quality layouts (no paint-over). **No cut composites over them yet.** |
| ffmpeg 7.1.5 (Debian) | Assembly / encode / concat | **PROVEN on all four deliverables.** Also the failure mode: wrong `-vsync vfr` encode, CRF-24 recompression creating flashes (AMV v2). |
| check_flash.py (photosensitivity safety) | Safety gate | **PROVEN, runs on every deliverable** (all four PASS). The one post-production tool that actually gates. |
| `docs/production/tooling/delivery_gate.py` | Delivery gate (checker) | **Exists on main** (`docs/production/tooling/`). No run record found on any of the four deliverables audited — UNVERIFIED whether it runs in any lane. |
| Rhubarb Lip Sync 1.14.0 (pin in `setup_toolchain.sh`) | Lip sync (mouth TSV → GP mouth library) | Named + pinned; **no voice audio exists to run it on**. |
| Tahoma2D 1.6.3 | Cleanup / in-betweening / compositing (`.tnz`, `tcomposer`) | **On local disk** (`~/workspace/tools/tahoma2d/`, wire-in workdirs `_tahoma2d-wirein-20261112`, `_disk-stage-20261113/stage-tahoma2d-wirein-20261113`). STUDIO-TOOLCHAIN §2 cites a CUT 001R `.tnz` proof. **No douga/intro/AMV gate records a Tahoma2D pass.** Wired in the sense of present; not wired in the sense of used. |
| Wan 2.2 video tool | Video generation (ramps, motion) | Workdirs on disk (`_wan-gpu-run-20261109`, `_wan-video-20261111`); used for the AMV's video-ramp v1 source (276f decimated). **Not used on episode cuts** (owner's douga method forbids video-gen inbetweens on character layers). |
| Harmony cutout method + FLA piece library + bank | Cutout/puppet pieces | Referenced in brief; piece library + bank exist in repo (`episodes/ep01/*-puppet/` dirs: quezada, ozzie, montray, boochie, terico, freakyt, tammy). **Superseded for episode cuts by the douga method** (CUT101 V4); pieces remain for intro/packaging. Toon Boom Harmony 27.1 Premium noted installed in STUDIO-TOOLCHAIN §1 correction — **needs an activated licence to run** (unverified here). |
| Krita 6.0.4 (pin in `setup_toolchain.sh`) | Manga template / page assembly / paint-over | Template layers proven (6 files, merge `6a2e546b`); `.kra` build awaits the Krita binary per STUDIO-TOOLCHAIN. **No installed Krita binary found by this audit.** |
| ComfyUI + LoRA + ControlNet + IP-Adapter/PuLID | Likeness lock (LoRA v2) | **STAGED, not trained** (gap audit §5). No workflow files in repo, no trained LoRA. The lock is a plan. |
| `tools/cuts/*` (build_cut.py, draw_cels.py, prepare_*, cut*_blender.py) | Cut build orchestration (V2 drawn pipeline) | Real code in repo. CUT101 V4 was **not** built through it (built by lane scripts + ffmpeg in the workdir). |

### 5.2 Stages with NO tooling at all

| Stage | What is missing |
|---|---|
| **Compositing / satsuei** | **The single most-missing piece (see §6).** Natron not installed (only a card-look kit in `~/workspace/proof-verify/tools/`); Blender compositor named as default but no comp scene exists for any douga cut; Tahoma2D `.tnz` composite proven only for CUT 001R, never run on a shipped cut. Nothing composites character + BG + BOOK + FX + grade today. |
| **Cleanup / shiage** | No line-cleanup pass, no ink/paint workflow, no hex palette file, no per-drawing colour lock. Tahoma2D is the named owner and is present on disk but unused on cuts. |
| **Timing measurement** | No timing checker (TIMING-STANDARD §11 spec only). No beat-map tool. No delivery-gate run record. |
| **Secondary motion** | No hair/cloth/robe layer, no tool, no timing for it. Nothing in the toolchain owns follow-through. |
| **Sound / music / voice** | No DAW session, no SFX library, no mix spec, no voice-weights delivery (parallel lane owns it; nothing has landed in the repo). Rhubarb waits on audio that does not exist. |
| **Scheduling / tracking** | No cut tracker, no schedule tool. CHECKPOINT.md files are the tracker. |
| **Layout** | No layout tool/template (no field chart, no camera plan file). Layout is a checklist line, not a stage. |

### 5.3 Branches (quick check, `gh api`, partial list)
The branch list retrieved was truncated at 40 entries (alphabetical to `cast-janae-v3-landing`); it includes `bg/ep01-locations`, `basebody/*` per character, `cuts/cut101-v4`-era cut branches by pattern, and `agent-studio-wiring-landing`. **The `tools/production-line-v4` branch was NOT confirmed in the portion retrieved — UNVERIFIED, not absent.** Nothing was merged by this audit (read-only).

---

## 6. VERDICT — WHERE THE LINE STANDS

**Current tier: V2, honestly graded.** The line's own gates say so (CUT101 V4: Tier V2; AMV v2: Tier V2). The strongest phase is **pre-production law + likeness discipline** (the rules, the gates, the eye-checking are real and catch failures). The weakest phase is **post-production**, on every recent gate's own words — there is no compositing stage, no effects stage, no sound, and assembly is ffmpeg concatenation.

**Three biggest gaps (ranked):**
1. **No compositing/satsuei stage (O1).** Nothing turns drawings + BG + FX into a shot. This alone caps the show at V2, because V3's floor includes "composited" and V4 requires it in all three phases. It is also the most-missing tooling piece (§5.2): Natron uninstalled, Blender compositor unused on douga cuts, Tahoma2D present but never run on a shipped cut.
2. **Drawing density is half the repo floor and a fifth of the 42 bar — and the 42 bar itself is unmeasurable at 24 fps (R1 + §0/P5).** Best measured cut 7.65 dps vs 12 floor vs 42 bar. The volume math (§4) is survivable at 12 dps (1–3 lanes per part-week) but the bar needs a counting-rule decision first; without it, lanes cannot know what they are aiming at.
3. **No secondary motion, no cleanup/shiage (R3 + R2).** V4 is *defined* by full secondary motion; the line has no hair/cloth layer, no cleanup pass, and no colour lock per drawing. Redraw variance (~30–60 mean|diff|) is the documented floor under motion quality, and the face-hold yield (~64%) is an inspection lottery, not a system.

**What is genuinely working and should not be rebuilt:** the method docs (unusually honest — they record their own below-bar numbers), the safety checker (passes on all four deliverables), the BG plate pipeline (42 + 14 plates, real code), the grid method's throughput at the 12 dps floor, and the eye-gate discipline (gates disclose defects instead of hiding them: 1-frame drift, pillarbox reframing, dread-tip/void collision, CRF flash creation — all named in writing).

**Recommended next step (for the parent/design lane):** settle §0 first (48 fps vs per-layer counting), then stand up the compositing stage with one proof (re-composite CUT101 V4 material over its BG plate with multiplane + grade + FX, gated own-eyes against the concat version). Those two decisions unblock everything downstream; volume alone unblocks nothing.

---

## APPENDIX — SOURCES

- Method docs (repo clone `~/workspace/dream-girl/`, HEAD `c7754ec`): `docs/ANIME-PRODUCTION-STANDARDS.md`; `docs/production/ANIME-FPS-AND-CONSISTENCY.md`; `docs/production/PIPELINE-V2-DRAWN.md`; `docs/production/TIMING-STANDARD.md`; `docs/production/REAL-STUDIO-GAP-AUDIT.md`; `docs/production/STUDIO-TOOLCHAIN.md`; `docs/production/BG-PIPELINE.md`; `docs/production/EPISODE-PRODUCTION-CHECKLIST.md`; `docs/PIPELINE-TOOLS.md`; `skills/dream-girl-scene-builder/SKILL.md`.
- Deliverables (ffprobe full-decode counts by this audit): CUT101 V4 mp4; intro v1 mp4; AMV v1/v2 mp4s (paths in §2).
- Gate reports: `_cut101-v4-20261113/.../cut101-v4/GATE-REPORT-ASSEMBLY.md`, `GATE-REPORT-DOUGA-A.md`; `_intro-assembly-20261113/CHECKPOINT.md`; `_quezada-reel-230-20261112/assembly/GATE-REPORT-AMV-V1.md`, `GATE-REPORT-AMV-V2.md`; `_cut101-v4-20261113/CHECKPOINT.md` (throughput timestamps).
- Frame maps / timesheets: `episodes/ep01/timing/XSHEET-EP01-INTRO.md`; `episodes/ep01/storyboard/douga/000C/CHECKPOINT.md` + `FRAME-MAP-000C.md`.
- Counts by this audit: `production/backgrounds/` — 42 `*_BG_*.png`, 14 `*_BOOK_*.png`; `episodes/ep01/timing/` — 1 file.
- UNMEASURED (stated, not guessed): intro v1 overall dps; 000A v6 dps; 000C v3 dps; 000D v1 dps; AMV v1/v2 overall dps; crop active-work rate; `tools/production-line-v4` branch existence (partial branch list only); whether `delivery_gate.py` has ever run on a deliverable; whether Harmony 27.1 is licensed/activated.
