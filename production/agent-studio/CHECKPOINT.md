# AGENT STUDIO WIRING — CHECKPOINT
Lane: agent-studio wiring (owner order 2026-11-11 12:55 CT — "Wire up all this to help us make our show and get it all in the repo")
Workdir: ~/workspace/_agentstudio-20261111/repo (scratch clone; shared clone untouched)
Branch: agent-studio-wiring -> side-branch push + API merge to main

## DONE
- [x] Scratch clone of mhvnsnt/dream-girl (main @ 0df92f8)
- [x] Read docs/BIBLE.md (500 lines) + docs/CAST.md key sections (roster, directions, FreakyT dossier, forefront-likeness entries) fresh from main
- [x] Read mguide src/mguide/graph.py pattern (StateGraph + InMemorySaver checkpointer + TypedDict state)

## NEXT (exact)
1. Write schema/character.schema.json + characters/*.json (8 cast) + validate_characters.py; run validator, record output here.
2. Write pipeline/graph.py (LangGraph: intake->script->manga_storyboard->art_route->qa->OWNER GATE interrupt->cast_log) + smoke_test.py; run smoke test with mguide .venv python; record output (must stop at owner gate).
3. Write roles/*.yaml + crew.yaml.
4. Write opencode.json (repo root) + SKILLS.md.
5. Write docs/production/AGENT-STUDIO.md (disposition map for the whole paste).
6. Commit, push side branch, API-merge to main, READ BACK every payload from main (sizes).
7. CAST.md append via fresh GET -> JSON-body PUT.

## NOTES
- Forefront portrait files cited from CAST records live under designs/bootstrap-phase2/ (branch bootstrap/tammy-phase2).
- langgraph available via ~/workspace/mguide/.venv (reuse, per task brief).
