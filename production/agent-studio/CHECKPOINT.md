# AGENT STUDIO WIRING — CHECKPOINT
Lane: agent-studio wiring (owner order 2026-11-11 12:55 CT — "Wire up all this to help us make our show and get it all in the repo")
Workdir: ~/workspace/_agentstudio-20261111/repo (scratch clone; shared clone untouched)
Branch: agent-studio-wiring -> side-branch push + API merge to main

## DONE
- [x] Scratch clone of mhvnsnt/dream-girl (main @ 0df92f8)
- [x] Read docs/BIBLE.md (500 lines) + docs/CAST.md key sections (roster, directions, FreakyT dossier, forefront-likeness entries) fresh from main
- [x] Read mguide src/mguide/graph.py pattern (StateGraph + InMemorySaver checkpointer + TypedDict state)

## DONE (cont.)
- [x] Schema + 8 character specs + validator — validator output: 8/8 PASS, 0 errors (jsonschema 4.10.3)
- [x] pipeline/graph.py + smoke_test.py — smoke output: STEP 2 STOPPED AT OWNER GATE (interrupt, gate=OWNER GATE); cast_log did not run pre-verdict; resume-approve -> shipped + logged. SMOKE TEST PASS (exit 0, mguide .venv python)
- [x] roles/ (scriptwriter, visual_director, qa_validator, continuity_keeper) + crew.yaml
- [x] opencode.json at REPO ROOT (root had no competing config) + SKILLS.md
- [x] docs/production/AGENT-STUDIO.md — full disposition map (wired / phone-side documented / not wired + why)

## LANDED (2026-11-11)
- Merged to main (merge 1f7411a). READ BACK from main: 22/22 payload files size-identical (opencode.json 1837 B; docs/production/AGENT-STUDIO.md 5515 B; characters 1707-4464 B; pipeline/graph.py 6552 B; roles 1223-2202 B; schema 2125 B; validator 1591 B).
- CAST.md entry appended (commit 3aae134).
- STATUS: COMPLETE.

## NOTES
- Forefront portrait files cited from CAST records live under designs/bootstrap-phase2/ (branch bootstrap/tammy-phase2).
- langgraph available via ~/workspace/mguide/.venv (reuse, per task brief).
