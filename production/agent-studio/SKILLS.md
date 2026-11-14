# AGENT STUDIO — SKILLS / ROUTES INDEX
The repo's production skills, invocable by any agent working this repo.
Each entry names the doc or code that IS the skill — read it before use.

## image-generation (uncensored route)
- `docs/production/UNCENSORED-IMAGE-PIPELINE.md` + `tools/image-routes/horde_wai.py`
- AI Horde, WAI-NSFW-illustrious-SDXL img2img off real photos. Denoise 0.45
  (closest likeness) / 0.52 (most anime). Never use the word "nude" in a
  Horde prompt (front-end tripwire returns black placeholders).

## settei-and-sheets (clothed wardrobe sheets)
- Composition-first: ONE gated single view at a time (front/3-4/side/back),
  image-conditioned on the owner's photo + the settei anchor, eye-gated per
  view, then PIL assembly in the wardrobe format. Whole-page generation is
  RETIRED (drift/slimming/censoring failures, 2026-11-11).
- Owner's Argon/Gemini route produces settei it accepts; its output is canon.

## character-specs (ElizaOS-style)
- `production/agent-studio/characters/*.json` + `schema/character.schema.json`
  + `validate_characters.py` — run the validator after any spec edit.

## production-pipeline (LangGraph)
- `production/agent-studio/pipeline/graph.py` — intake -> series composition
  -> script -> MANGA storyboard -> art route -> layout -> genga -> douga
  -> shiage (cleanup + coloring) -> backgrounds -> compositing -> FX
  -> sound/voiceover -> edit/post -> QA -> OWNER GATE (interrupt) -> CAST log.
  18 stages; EP1 tracked per part (EP1-P1 boarded 11:00, EP1-P2 remaining
  ~11:00, EP1-P3 boarded ~10:00 — storyboard Acts 1–3 as-is). Smoke test: `pipeline/smoke_test.py` (needs langgraph; the mguide venv
  python has it: ~/workspace/mguide/.venv/bin/python). Full-chain run stops
  at the owner gate; cast_log runs only after resume-approve.

## studio-toolchain (POINTER — owned by the toolchain lane, not this file)
- Owner order 2026-11-11 13:42 CT: the visual production runs on the real
  studio stack — open-source Ghibli software (OpenToonz/Tahoma2D) + Krita
  + Blender Grease Pencil + Blender + everything else free that fits.
- The toolchain lane owns: `docs/production/STUDIO-TOOLCHAIN.md` + setup
  script + per-tool proofs (inventory -> install -> wire into the repo ->
  prove each tool with a real artifact). STATUS 2026-11-11 ~13:43 CT: that
  doc does NOT exist on main yet — this entry is a pointer, not a toolchain.
  Do NOT build a competing toolchain doc and do NOT install tools from here.
  When STUDIO-TOOLCHAIN.md lands, every template/role tool line points at it.
- Tool-adjacent templates that carry the pointer: `templates/background-art-brief-template.md`,
  `templates/post-production-checklist-template.md`.

## production-disciplines (deep-wire 2026-11-11)
- Roles: `production/agent-studio/roles/*.yaml`, wired stage-by-stage in
  `roles/crew.yaml` — series_composer, scriptwriter, visual_director,
  layout_artist, key_animator, inbetweener, colorist, background_artist,
  compositor, fx_artist, sound_voice_director, editor, qa_validator,
  continuity_keeper, production_manager. Each role lists the repo files
  it must read first.
- Templates: `production/agent-studio/templates/` — script, e-konte/manga
  storyboard, layout sheet, timesheet (extends
  `docs/production/templates/TIMESHEET-NOTES.md` — reference, do not
  duplicate), background art brief, voiceover sheet, post-production
  checklist, cut tracking sheet.
- Series composition: EP1 = three parts (P1 boarded 11:00, e-konte
  v1: 57 panels / 41 cuts / 6,192 drawings; P2 = remaining ~11:00 of the
  22:00 draft, board not yet made; P3 = storyboard Acts 1–3, the morning
  after, boarded as-is ~10:00). Track parts separately everywhere.
- Drawing-count check (QA): 24 fps; on-twos 12/sec standard, on-threes 8,
  on-ones 24. A drawing counts only when the line art itself is a different
  drawing (REAL DRAWINGS law §2); DIFF-REPORT.md gates every consecutive
  pair. The graph's `qa()` records expected vs claimed; 0 claimed is
  recorded as 0, never invented.
- Voiceover feed: `templates/voiceover-sheet-template.md` + the graph's
  `sound_voiceover` node build VOX rows (line, character, voice-profile
  slot from `voices/voice_profiles.json`, prosody/emotion direction,
  sample status) that `voices/voiceover.py` renders. The voice-weights
  system (`docs/production/VOICE-WEIGHTS-SYSTEM.md`) owns the voices;
  this pipeline never renders audio and never claims a voice fitted.
  Owner gates each voice by hearing samples.

## rig-standard (2D puppets)
- `docs/production/CHARACTER-RIG-STANDARD.md` (built from the ACTUAL Gumball
  production files: complete separate view sets; HEADCOMP = EYES/MOUTH/
  HEAD BASE/EARS; labeled eye + mouth libraries) + `rig/` template.
- Geometric mask cuts of a flat figure are NOT production pieces — a piece's
  drawn outline must follow the anatomy, drawn complete with overlap.

## clean-extraction
- Segmentation (rembg/u2net) + component cleanup + parent eye-check.
  A rectangle crop carrying sheet words/boxes/paper onto another piece is
  unacceptable work in every repo (owner law). Watch the edges: cleanup
  steps eat light clothing and extremities — verify after every such step.

## cast-logging
- Append to `docs/CAST.md` via fresh GET -> JSON-body PUT (`gh api --input`);
  CAST.md is too large for `-f content`. A 409 = another lane landed first:
  re-GET fresh main and retry. Log owner verdicts the moment they land.

## route-switching
- Colab / Kaggle / HF ZeroGPU / Lightning / Modal / Replicate / fal free
  tiers / SageMaker — when one is down, the next starts in the same run
  (Bible: ROUTE-SWITCHING LAW). Kaggle auth = OAuth/access-token ONLY;
  never mint a legacy key (single-active — minting kills the live one).

## dream-girl-scene-builder (Sanji method, Dream Girl bible — owner 10:47 + 10:48 CT Nov 12)
- `skills/dream-girl-scene-builder/SKILL.md` + `skills/dream-girl-scene-builder/project-bible.md`
- The director skill for building Dream Girl scenes. Use it whenever anyone asks to make a scene, build a prompt for a scene, do the next scene, or start a new episode. Trigger phrasings: "make a scene where…", "next scene:", "build the prompt for this scene", "new episode".
- Chain: Idea → shots → timestamps → camera → actions → dialogue → references → final prompt. Principle: whatever the prompt leaves undefined, the model invents. Likeness lock is the visual-lock field (body/face/hairstyle locked unless the owner orders a style change; Boochie's dreads stay dreads, NOT like Tammy/Janae's interchangeable wigs; a mid-beat likeness change is the AI-slop tell).
- World: `docs/BIBLE.md` + `docs/CAST.md` (the skill's project-bible.md is the working copy; the repo Bible is the canon). Default scene = one cut, 12s when no cut spec; 24fps, twos 12 dps, ones for action peaks. Dialogue ~2 words/sec. Max two active characters per shot. One location per generation. Voice refs are PLACEHOLDER (0/8 held — never invent a voice).
- Method source: Sanji Nai-Chien, "AI Animation Pipeline: How I Make Cartoons 100% With AI" (YouTube JFTe5fbERGg) + his free skill file — adapted clean-room, not copied verbatim. Higgsfield/Seedance/SeedAudio are credit/paid: the METHOD is pulled in, the service is not.
- Per-show skills for the other shows live in their own repos under the same `skills/<show>-scene-builder/` shape, each customized to that show's Bible.
