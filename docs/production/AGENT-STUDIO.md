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

## DEEP-WIRE (2026-11-11 — wiring step, owner order 13:10 CT)
The Agent Studio pipeline was a thin graph around stub workers (script and
storyboard nodes returned one-line strings; no layout, animation,
compositing, or post node existed). The deep-wire step extended it into the
full production line the gap audit called for (the audit's MISSING items;
EXISTS items were not duplicated):
- **Pipeline** (`production/agent-studio/pipeline/graph.py`, 18 stages):
  intake -> series composition -> script -> manga storyboard (e-konte) ->
  art route -> layout -> key animation (genga) -> in-between (douga) ->
  cleanup/inking (shiage) -> coloring -> backgrounds -> compositing -> FX
  -> sound/voiceover -> edit/post -> QA validator (skin lock, anchor check,
  likeness gate, clean-extraction standard, drawing-count check) -> OWNER
  GATE (interrupt; nothing ships without it) -> CAST.md log. Existing nodes
  kept working; the chain was extended, not rewritten. Smoke test
  (`pipeline/smoke_test.py`) runs a dummy cut through the full chain and
  proves it STOPS at the owner gate; resume-approve is the only way the
  CAST log node runs.
- **Roles** (`production/agent-studio/roles/`, wired in `crew.yaml`): one
  YAML per missing discipline — series_composer, background_artist,
  layout_artist, key_animator, inbetweener, colorist, compositor,
  fx_artist, sound_voice_director, editor, production_manager — each
  listing the repo files it must read first. The sound/voice director
  FEEDS the voice-weights system (voiceover sheet rows) and never builds
  a competing voice system.
- **Templates** (`production/agent-studio/templates/`): script, e-konte /
  manga storyboard, layout sheet, timesheet (extends the existing
  `docs/production/templates/TIMESHEET-NOTES.md` — referenced, not
  duplicated), background art brief, voiceover sheet (line, character,
  VOX voice-profile slot, prosody/emotion direction, sample status),
  post-production checklist, cut tracking sheet (cut #, part P1/P2/P3,
  duration, drawings per layer, status, owner verdict).
- **EP1 structure**: THREE parts (owner 2026-11-11 13:43 CT). Part 1 = the
  boarded 11:00 (e-konte v1: 57 panels / 41 cuts / 6,192 drawings).
  Part 2 = the remaining ~11:00 of the 22:00 script draft; its own
  storyboard is the next board lane. Part 3 = the storyboard's
  diary-page-travels story, the morning after the showcase — Acts 1–3
  (Cuts 101–310) as-is, 9:26 + ~0:30 cold open on the glowing diary;
  §1 opening + CUT 001R not replayed. The pipeline, crew, and tracker
  all carry `part` (EP1-P1 / EP1-P2 / EP1-P3) per cut, and Part 2 honestly
  records its board as NOT YET BOARDED instead of inventing one.
- **What the wiring does NOT cover** (honest gaps, not hidden): the EP1
  script, storyboard, and composition ARE on main (episodes/ep01/,
  merge 7c85bd3, 2026-11-11); no layout, drawing, plate, composite, or
  finished cut exists yet — the graph nodes record handoffs (template +
  required inputs + counts + status), they never claim an artifact exists
  that does not.
  No hex palette file, no resolution/codec delivery spec, no music
  direction, no SFX list, and no audio post spec exist in the repo — each
  is recorded as an open gap where it bites, never invented. The rig fork
  (Grease Pencil cutout template vs 3D-that-looks-2D, audit §22) still
  needs an explicit owner ruling before CUT 001R's puppet build. D-16
  (script story vs storyboard diary-travels story) was RESOLVED by the
  owner 2026-11-11 13:43 CT: BOTH stories get made — Parts 1 + 2 are the
  script story, Part 3 is the diary-travels story the morning after;
  continuity structure in episodes/ep01/SERIES-COMPOSITION.md §16.
- **Studio toolchain — POINTER, not a build** (owner order 2026-11-11
  13:42 CT): the visual production runs on the real studio stack —
  open-source Ghibli software (OpenToonz/Tahoma2D) + Krita + Blender
  Grease Pencil + Blender + everything else free that fits. A dedicated
  toolchain lane owns it (inventory -> install -> wire into the repo ->
  prove each tool with a real artifact): `docs/production/STUDIO-TOOLCHAIN.md`
  + setup script + proofs. STATUS at wiring time: that doc does NOT exist
  on main yet, so this wiring step wires TO it by reference only — the
  pointer lives in `production/agent-studio/SKILLS.md` ("studio-toolchain")
  and in the tool-naming templates (`templates/background-art-brief-template.md`,
  `templates/post-production-checklist-template.md`). No competing toolchain
  doc was built here and no tools were installed by this lane. When
  STUDIO-TOOLCHAIN.md lands, the pointer resolves and every template/role
  tool line points at it.
