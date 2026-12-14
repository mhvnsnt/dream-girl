# Dream Girl: the Diary (Spawn build)

The Dream Girl diary hub, built as its own game on Spawn (spawn.co) in Marq's account (@mhvnsnt). A pink diary you open and flip through; each cast member has a page. This folder is where Spawn becomes part of Dream Girl's show production for 2D and 3D: the design, the dev log, the art that went in, and Spawn's source once it is pulled.

Spawn game: `@mhvnsnt/game-4` (dev build, unpublished, private). Made Dec 14, 2026.

Marq, Dec 14, 2026 (verbatim, in DEV_LOG.md): "pretty much spawn becomes part of our show production for the 2D and 3D stuff in this and in Cape Jones and in my other shows like God Molecule and stuff like that."

## Files
- `DEV_LOG.md`: Marq's words verbatim, every message sent to Savi (Spawn's builder) and every Savi report, round by round.
- `ART_MANIFEST.md`: exactly which approved art went into Spawn, with checksums, and what was kept out and why.
- `art_bundle.sha256`: checksums of the uploaded files.
- `proof/`: screenshots and video of the hub running in Spawn's own engine.
- `spawn-world/`: Spawn's source for this game: all 8 world files (world.yml, you.yml, keys.js, view.js, diary.js, book.js, design.md, handoff1.md), copied from Savi's own paste of the saved files. Code is the same, but spaces and indents may differ from Spawn's copy because the chat view drops line breaks and they were put back by hand. The page art and bedroom picture stay on Spawn's servers; `handoff1.md` lists each one by address.

## Rules for this build
- Art: owner-approved, clothed character art only. No real photos from `cast-refs/`, no bare-body sheets, no rejected sheets.
- Likeness locks from HANDOFF.md hold: never whitewash, never slim Tammy or Janae, Terico has no drag.
- Visual embargo (owner, Nov 11): the Spawn game stays unpublished.
- Log Marq's words verbatim; land every finished piece on main.

## Getting the source out
Every round, Claude asks Savi to paste each world file in chat and copies them into `spawn-world/` (done for round 1, Dec 14). That needs nothing from Marq. A byte-exact git pull, which also brings the page art, is the extra step below.

Spawn keeps each game as a git repo at git.spawn.co. Spawn has no export button, and Savi won't send source zips. Cloning needs a Spawn access token from Marq's account (Menu > Agents > Tokens), and this cloud workspace's network can't reach git.spawn.co. So the pull runs in Marq's own Claude Code or Codex on his computer:
1. Make a token in Spawn (Menu > Agents > Tokens). Keep it in an environment variable, never in a commit or chat.
2. `git clone https://git.spawn.co/@mhvnsnt/game-4.git spawn/diary-hub/spawn-world`
3. Copy everything except `.git` into `spawn/diary-hub/spawn-world/`, commit, push to main.
Savi lists every file she makes in her handoff notes each round, as the checklist for that pull.

## Spawn's own rules on this (quoted in Bannon-game m-spawn/SPAWN_METHOD.md)
Under "You can": "Projects are git repos and an outside agent like Claude Code or Codex can pull them."
Under "You can't": "Use Savi to build for other engines or platforms." "No porting to Roblox, Steam, Unity, etc." "And please don't prototype here just to ship the version that works somewhere else."
Spawn also holds a permanent license to what is uploaded and made there.
