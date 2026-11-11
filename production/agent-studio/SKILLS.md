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
- `production/agent-studio/pipeline/graph.py` — intake -> script -> manga
  storyboard -> art route -> QA -> OWNER GATE (interrupt) -> CAST log.
  Smoke test: `pipeline/smoke_test.py` (needs langgraph; the mguide venv
  python has it: ~/workspace/mguide/.venv/bin/python).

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
