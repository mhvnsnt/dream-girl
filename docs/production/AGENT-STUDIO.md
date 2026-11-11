# AGENT STUDIO — the wired production stack (2026-11-11)
Owner order 2026-11-11 12:55 CT: "Wire up all this to help us make our
show and get it all in the repo." — "all this" being his research paste
on agentic IDEs, agent frameworks, anime-agent stacks, and Android
phone options. This doc maps EVERY item in that paste to its honest
disposition. Everything lives under `production/agent-studio/` unless
noted. Honest framing: this wires the REPO-SIDE system (specs, graph,
roles, config). It does not install or run cloud IDEs by itself.

## WIRED (in this repo, working)
| Paste item | Where it lives here | What it does |
|---|---|---|
| ElizaOS character.json specs | `production/agent-studio/characters/*.json` (8 cast) + `schema/character.schema.json` + `validate_characters.py` | ElizaOS-style structured character specs built ONLY from CAST.md + BIBLE.md: anchors, skin/body locks, forefront likeness paths, canon rules. Validator run at wiring time: 8/8 PASS. |
| LangGraph (+ Aider-style git discipline) | `production/agent-studio/pipeline/graph.py` + `smoke_test.py` | Real LangGraph StateGraph mirroring the show's pipeline: intake -> script -> MANGA storyboard -> art routing (names the real routes) -> QA -> OWNER GATE (human-in-the-loop interrupt — nothing ships without the owner) -> CAST log. Checkpointed state; pattern follows mguide's graph.py. Smoke test at wiring time: stops at the owner gate, logs only after resume-approve. Aider itself is not embedded — the git discipline it stands for (edit/test/commit) is the repo's landing protocol in `opencode.json`. |
| CrewAI role definitions | `production/agent-studio/roles/*.yaml` + `crew.yaml` | Scriptwriter, Visual Director, QA Validator, Continuity Keeper — CrewAI-style YAML with goals/backstories grounded in this show's laws, wired stage-by-stage to the LangGraph graph in crew.yaml. (Definitions + wiring; the crew runs through the pipeline graph, not a separate CrewAI runtime.) |
| OpenCode (agent-ready repo config) | `opencode.json` (repo root) + `production/agent-studio/SKILLS.md` | Points any OpenCode/agent session at the repo's laws first: BIBLE + CAST, checkpoint law, landing protocol, owner gate, route-switching. Root chosen because the repo root had no competing config; SKILLS.md indexes the repo's invocable production skills/routes. |

## DOCUMENTED-ONLY — phone-side (installs on the owner's phone, NOT the repo)
These are apps/environments on HIS Android phone. Nothing here can
install them from the repo side; this section is the setup map.
| Item | Note |
|---|---|
| Mobile-Harness (PocketDev) | Open-source Android agent IDE (embedded Linux, no root). Phone-side install (APK from its GitHub). Would drive this repo from the phone. |
| AndroidHarness | Native Kotlin Android coding agent; full local git/shell on-device. Phone-side APK. |
| Termux + OpenCode | Power-user route: Termux (F-Droid/GitHub build) + native OpenCode — full git/Python on the phone; pairs with this repo's `opencode.json` as-is. |
| OpenCode Mobile / Orca | Android clients for multi-session agents; phone-side installs. |
| Claude (Code tab) | Official app, cloud sessions against GitHub repos — usable today from the Play Store app; no repo-side wiring needed or possible. |
| Replit mobile | Phone-side app; fine for web prototypes, not this repo's pipeline. |
| GitHub Mobile + Copilot agent | Phone-side; issue->PR flow complements the landing protocol. |
Phone rule that binds all of them: the owner's standing flow is
phone-only — agents do the work; he verdicts from the phone. API keys
go to the Secure Vault only; never paste keys into these apps' chats.

## NOT WIRED — and why (honest)
| Item | Why |
|---|---|
| Superset / Emdash | Alternative multi-agent IDE shells (worktree orchestrators). Redundant with the wired OpenCode config + this repo's side-branch landing protocol; adopting a second shell adds no production capability for the show. Future option if parallel-lane management outgrows the current protocol. |
| Kiro | Spec-driven IDE (VS Code-based, desktop/cloud). Its spec-driven pattern is already honored here in repo form (character specs + pipeline graph + BIBLE laws); the IDE itself is not open-source and is desktop-centric against a phone-only workflow. |
| n8n | Visual automation glue. Optional future add for scheduled/triggered automations (e.g. route watches); the repo's existing cron/hook system already covers today's watches, so wiring n8n now would duplicate, not add. |
| z-waif | Local live-character stack (LLM + RVC voice + VTube Studio) — that's a LIVE/promo character rig, not episode production. Future add when a live/promo FreakyT/Tammy presence is wanted; nothing in episode production depends on it today. |
| Manus / OpenDroid | General-purpose phone agents (cloud worker / on-device screen control). Not production tooling for this show; OpenDroid-style screen control is also outside the owner's agent model (he directs; agents execute in-repo). Not wired. |

## HOW IT FITS THE SHOW
- The pipeline graph IS the production order from the Bible
  (sheets -> manga storyboard -> anime) with the owner's gate built in
  as a hard interrupt — the same gate every lane already answers to,
  now executable.
- Character specs make the anchor/skin/body laws machine-checkable
  inputs for QA instead of prose an agent might skim.
- The crew roles name who owns each stage and what they must read
  first — the same read-first discipline as `opencode.json`.
