# Skills

Agent playbooks that live in this repo. Any agent working in this repo reads the skill it needs before starting that kind of work — plain markdown, not tied to any one agent or app.

## Scene building

- **`dream-girl-scene-builder`** — `skills/dream-girl-scene-builder/SKILL.md`
  Turns one plain sentence into a production-ready Dream Girl scene prompt: shots, camera, actions, timestamps, dialogue, references. Use it whenever a scene, cut, or episode is being made — "make a scene where…", "next scene:", "build the prompt for this scene", "new episode", "new cut".
  Its world lives in `skills/dream-girl-scene-builder/project-bible.md` (filled bible) and the law behind it in `docs/BIBLE.md` + `docs/CAST.md`. The likeness lock is binding: a mid-beat likeness change is the AI-slop tell, and a drawing that breaks an anchor does not ship.
  Also indexed in `production/agent-studio/SKILLS.md`.

## Adding a skill

A new skill is a folder under `skills/` with a `SKILL.md` (frontmatter `name` + `description` naming when to use it, then the playbook) and any filled bible or reference files it needs. Add one line for it here and, if it is a scene-building skill, in the repo's `AGENTS.md`.
