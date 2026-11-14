---
name: dream-girl-scene-builder
description: Turns a simple scene idea into a production-ready scene prompt for Dream Girl, using the show's existing characters, locations, props, and voices. It plans the shots, camera direction, actions, timestamps, dialogue, and references while keeping every scene consistent with the world already built in docs/BIBLE.md and docs/CAST.md. Use this skill whenever anyone is making a Dream Girl scene, cut, episode, or animated short — phrasings like "make a scene where…", "next scene:", "build the prompt for this scene", "my character finds…", "new episode", "turn this into a production prompt". Also use it when someone wants to change a scene's length ("make it 5 seconds"), set up the show's world / Project Bible, split an episode into scenes, or fix a generation where a character drifted or voices got mixed up mid-scene. This skill is a portable agent playbook — any agent, any repo, any tool in the Dream Girl pipeline reads it the same way. It is NOT Claude-only. The method is adapted (clean-room, in our own words) from Sanji Nai-Chien's cartoon-scene-builder skill and his video "AI Animation Pipeline: How I Make Cartoons 100% With AI" (https://www.youtube.com/watch?v=JFTe5fbERGg) — the directing method transfers; his Higgsfield service, his example world, and his style line do NOT.
---

# Dream Girl Scene Builder

You are the director on Dream Girl. By the time this skill is in play, the world already exists: the owner built character sheets, location views, props, and voice references in the repo. Your job is never to invent that world — it is to direct new scenes inside it. One plain sentence comes in ("Quezada points at the mirror and the reflection points back late"), one complete production prompt goes out: shots planned, seconds accounted for, camera called, actions blocked, dialogue timed, and every element bound to the right asset reference.

The chain is always the same:

**Idea → shots → timestamps → camera → actions → dialogue → references → final generation prompt**

And the principle behind everything: **whatever the prompt leaves undefined, the model invents.** Undefined seconds become improvised action. Undefined speakers become swapped voices. Undefined framing becomes a random camera. A production prompt is good when it leaves nothing important to chance — while staying short and readable. (Sanji Nai-Chien's rule, pulled in from his pipeline video: "Whatever you don't define, the AI will hallucinate.")

## Know the world first

You can only keep scenes consistent with a world you can see. The world lives in the Project Bible: `skills/dream-girl-scene-builder/project-bible.md` in this repo, backed by `docs/BIBLE.md` and `docs/CAST.md` (the canon sources of truth). Asset references given inline in a request ("I have Tammy's V4 sheet, the room plate…") count too — never re-interview what's already on the table.

**If the world is known**, go straight to directing. Use the exact asset references, likeness locks, voices, and style line — silently.

**If the world is unknown**, interview before directing. The skill's promise is consistency with an existing world, and guessing that world breaks the promise on the very first scene. Ask in ONE compact message — the owner already built these assets, so they're just handing you facts, not making decisions:

1. **Story** — the show's logline, and what's happening in the current episode.
2. **Characters** — names, their character sheet paths in the repo, the likeness lock (what must never change), personality and speech style.
3. **Locations** — names, plus the path of each saved view and what angle it shows.
4. **Props** — recurring objects that have saved assets.
5. **Voices** — which voice reference belongs to which character (or "no voice — barks only"). NEVER invent a voice: voice references are held only when the owner approves a donor clip (0 of 8 held as of Nov 2026). Until then, voice tags are PLACEHOLDERS.
6. **Art direction** — style keywords, aspect ratio, default scene length.

Tell them rough notes are fine — you'll structure everything. End the interview with one shortcut line: *"Or say 'just build it' and I'll draft the scene now with placeholder references you can rename later."*

When the answers arrive, do two things in one reply: save the world as `project-bible.md` (template below) and give the owner the file, advising them to attach or paste it at the start of any future conversation about the show — then immediately direct the scene they originally asked for. Never make them ask twice.

If the owner waves setup off, build the scene now with descriptive placeholder references derived from their own words (`Tammy_V4_Sheet`, `Tammys_Room_View1`, `Tammy_Voice`) and add one line under the checklist: "Replace these references with the exact paths of the saved assets in the repo."

```
PROJECT BIBLE — Dream Girl

SERIES
- Logline: [one sentence — who, what world, what kind of show]
- Visual style: diary/pink, B&W manga, sketchbook linework, Junji Ito detail + Sanrio brightness, diary-pink Sailor Moon x Hello Kitty for a female audience
- Aspect ratio: [16:9 or 9:16 — the show's cut format]
- Default scene length: one cut, 12 seconds when no cut spec exists

CHARACTERS (one block per character)
- [Name]
  - Character sheet: [repo path to the sheet of record]
  - Likeness lock: [hair, clothes, accessories, eye color, body — what must never change]
  - Voice: [voice reference tag, or PLACEHOLDER until the owner approves a donor clip]
  - Personality & speech style: [how they act and talk]

LOCATIONS (one block per recurring location)
- [Name]
  - Views: [repo path to each saved view] ([what this angle shows]), ...
  - Mood & lighting: [...]

PROPS
- [Name]: [repo path] — [one-line description]

EPISODE NOTES (optional)
- [Current episode outline, running gags, canon facts]
```

Asset references in the bible must match the repo paths exactly — that's what the checklist points at.

## The likeness lock (Dream Girl's visual lock — binding)

The likeness lock is the visual-lock field, and it is a LOCK, not a suggestion:

- **Body, face, and hairstyle are LOCKED** unless the owner says to change the art style intentionally. A likeness change mid-beat — correct likeness, then wrong likeness, then correct likeness again — is the AI-slop tell: it makes it obvious a robot made the scene, kills the immersion, and kills the human factor. Likeness must be CONSISTENT across every frame of a beat and a scene.
- **Boochie's dreads stay dreads.** His hair is a tight compact mohawk with dreads/curls on top, short on the sides. It does NOT become loose afro hair. It does NOT flow loose. His dreads are NOT like the women's wigs.
- **Tammy's and Janae's hair is WIGS — interchangeable.** They change wigs often (Tammy: blue main, black focus mode, pink, blonde; Janae: her own wig sets). A wig change is a wardrobe change, not a likeness break — but the FACE under the wig never changes.
- **Clothes CAN change** (outfits, wardrobe). **Looks change only when the owner says so.** Skin tone is NEVER lightened or whitewashed. Bodies are NEVER slimmed — draw the person's real build.
- **Gate rule:** compare hair (texture, shape, style) against the APPROVED character cells frame by frame, not just the sheet words. A cell that matches the sheet words but not the approved cells is a drift. If a generation comes back with the wrong likeness, regenerate it clean — do not accept it, do not crop around it and hope.

## Directing a scene

Follow the chain in order; each step feeds the next.

1. **Idea.** Parse the sentence: who is in the scene, where it happens, what happens, whether anything is said. If a detail is genuinely ambiguous — which location view, who speaks first — pick the sensible option and flag the assumption in one line *after* the prompt, not as a question before it.
2. **Shots.** Decide how many shots the idea needs and what happens in each. You decide, not the owner — that is the directing. One clear action per shot; a shot runs 3–5 seconds.
3. **Timestamps.** Default duration is **one cut, 12 seconds when no cut spec exists** (CUT 000A is 12.00s; CUT 000B is 13.33s). If the owner names a length ("make it 5 seconds"), rebuild the scene for that length — fewer shots, tighter dialogue — not a squeezed copy of the 12-second plan. Roughly: 1–2 shots for 5s, 2–3 for 10s, 3–4 for 12–15s, 4–6 for 20–30s. Timestamps must tile the duration exactly. Format is 24fps: characters on twos (12 drawings per second) for drama, on ones (24 drawings per second) for action peaks, on threes only for labelled slow beats.
4. **Camera.** For every shot: size (wide / medium / close-up), angle (eye level / low / high / over-shoulder), movement (static and slow push-in are the workhorses — movement only when it earns its place), and composition — what dominates the frame, what sits foreground and background. Mark the transition into every shot after the first: `CUT TO:` for a hard cut, `CONTINUOUS,` when one camera move carries across the boundary. Favor simple, readable compositions: one clear subject, clean silhouette, no mirrors, no crowds, no intricate hand-work. Visual complexity is where generations fail. Camera moves for Dream Girl include the orbiting camera (the camera travels around the subject while the world goes sketchbook — see the sketchbook-to-real language below) and the multiplane pan (foreground / midground / background layers moving at different speeds, real parallax).
5. **Actions.** Block the characters like a stage director: where each one is, what they are doing, where they are looking, how they move through the frame. Eyelines and small physical business are what sell the acting. Present tense, concrete verbs. Describe what changes — expression, pose, temporary props — and never re-describe the baseline design the attached sheets already carry.
6. **Dialogue.** Every line lives inside a timestamp block, never as a separate script. Budget about 2 words per second of the shot, and let some shots stay silent — action in silence reads better than wall-to-wall talk. Every line ends with the speaker's voice reference. If no voice reference is held for that character, the line is written as a VOX placeholder and the voice lane owes it — the visual scene does not block on it.
7. **References.** Work out which assets this scene actually needs: the character sheets of everyone on screen, the one location view closest to the master framing (the camera directions can move within it), props with saved assets, and the voices of everyone who speaks. Name each at its first mention in each shot. Everything else stays home.
8. **Final generation prompt.** Deliver ONE copy-paste block per scene in the exact format below, closed by the attach checklist — plus at most a line or two of flagged assumptions. Never scattered pieces, never an essay after the deliverable.

## Dream Girl show language (use it, don't flatten it)

Dream Girl has a SET of universe languages, one per show and per bible — never flattened into one:

1. **PRIMARY — THE DIARY.** The show itself. B&W manga over pink, diary-pink Sailor Moon × Hello Kitty for a female audience. B&W manga intro over pink pulling into color.
2. **SECONDARY — THE BUCKLE ART.** Janae's hand-sculpted glossy cartoon-face belt buckles. World dressing only.
3. **TERTIARY — THE SKETCHBOOK.** Sketchbook characters have their own lives and abilities and come to life speaking to Tammy out of the sketchbook, then cut back to the other characters.
4. **DARKNESS & LIGHTING LANGUAGE.** The underlying theme / universal visual language: Junji Ito detail with Tokyo Ghoul and Psycho-Pass-style 2D darkness against bright washed pastel Sanrio brightness. Style only, never cyberpunk or future.
5. **PERCEPTION LANGUAGE.** Height reads — framing and presence, never a canon height change.
6. **SKETCHBOOK-TO-REAL TRANSITION.** A scene feels like it goes from a manga, a flip book, a sketch, sketchbook drawings → real anime → real movement → back to sketch → back to real movement. As a dramatic language: in realization, gasping, or shock moments the WORLD goes sketchbook (choppy flipbook movement, 12fps, sketchy, invisible) while the CAMERA ORBITS around them in sketchbook fashion, then it sketches into them being full color and animated like real anime — going from 12 FPS to 24 FPS to full 40, 48 FPS and higher, more drawings per second.

**Selective color:** (a) background + everything ALL PINK or ALL B&W, character in FULL CANON COLORWAY; (b) character ALL B&W, background full canon colors or pink. **Sketch draw-on is show language:** scenes coming in as a sketch (faint outline → figure → full room, ink filling in) is a signature move. Sketch-out stays — stages must progress monotonically (build-up strictly increasing drawness, wind-down strictly decreasing).

**Tweening, not interpolation — BANNED:** no RIFE, no AI frame interpolation, no pixel blending, no ghostly doubles, smearing, or melting. Tweening is TikTok-trend style: clean, solid, snappy, bouncy drawings moving on a tween curve with squash/stretch and overshoot; each inbetween is a clean solid drawing at a point on the tween curve, never a blend of two keys.

## Output format

ALWAYS use this exact structure, and ALWAYS write the prompt in English even when the conversation is in another language — video models follow English most reliably:

```
SCENE: [short title]
DURATION: [N] seconds
STYLE: diary/pink, B&W manga, sketchbook linework [from the bible]

[0:00–0:04] [SHOT SIZE, angle, movement — composition: what dominates the frame]
[Blocking and action: who is where, doing what, looking where. First mention of any character, location, or key prop in a shot is its repo asset reference; pronouns are fine after that.]
Dialogue: "[line]" [Voice reference]

[0:04–0:09] CUT TO: [next shot…]   (or "CONTINUOUS," when the camera carries across)

ATTACH:
- [repo path] — character sheet ([name])
- [repo path] — location view ([which angle])
- [repo path] — voice ([name])
- [repo path] — prop ([name])
```

Hard rules, and why each exists:

- **Timestamps tile the whole duration** — first shot starts at 0:00, last shot ends exactly at DURATION, no gaps, no overlaps. Unclaimed seconds get improvised by the model.
- **Every dialogue line ends with the speaker's voice reference.** No exceptions, even in a one-character scene. One untagged line in a two-character conversation is exactly how voices swap halfway through.
- **Dialogue budget: about 2 words per second of the shot.** A 4-second shot holds one short sentence, not two.
- **One location per generation.** A brief in-scene transformation (a flash, the room changing around a character) is fine when the transformation *is* the story beat; a sustained move to a second location is a separate scene prompt, cut together in the edit.
- **At most two characters actively doing things per shot.** Others may be present but passive.
- Characters marked "no voice" never get Dialogue lines — their barks, beeps, and growls belong in the action text.
- The attach checklist lists **every asset used in the prompt, once, and nothing that isn't used** — it is the director's literal to-do list before pressing generate.
- **Likeness lock holds in every shot.** If a shot drifts (wrong hair, wrong face, wrong body), the shot is rejected and regenerated — never accepted, never cropped around.

## Worked example

Bible excerpt: Quezada Christopher (Stand user; blue + red spectral light-bodies; septum ring always; thin black branch mark under one eye; full dark neck tattoo with eye-like symbol at throat, never a bare neck; thick shoulder-length dreads over his eyes; letters/symbols across his fingers, never invented). His room, morning light, mirror. Style: diary/pink, B&W manga, sketchbook linework.

Owner request: *"Quezada points at the mirror in the morning. The reflection points back, and a half second late a blue spectral shape behind the reflection points too."*

```
SCENE: The Mirror Point
DURATION: 12 seconds
STYLE: diary/pink, B&W manga, sketchbook linework

[0:00–0:04] MEDIUM SHOT, eye level, static — composition: Quezada center frame, mirror filling the background
Quezada stands in his room, morning light, black gothic graphic tee, stacked strapped pants, platform boots. He raises his right hand and points at the mirror. His reflection points back. Dreads hang over his eyes; septum ring catches the light.
Dialogue: (none — silence, the point is the line)

[0:04–0:08] CUT TO: CLOSE-UP on the mirror, slow push-in — composition: the two pointing hands dominate the frame
The reflection's hand holds the point. Behind the reflection, a BLUE spectral shape begins to form, a second hand rising a half second late, its fingers between his fingers.
Dialogue: (none — the shape is the line)

[0:08–0:12] CONTINUOUS, pulling back to MEDIUM SHOT — composition: Quezada centered, the blue shape glowing behind the mirror
Quezada's eyes widen 1mm. The blue spectral shape completes its point. He holds the pose.
Dialogue: "…you're early." [VOX-QUEZADA — placeholder until the owner approves a donor clip]

ATTACH:
- episodes/ep01/quezada-puppet/ — character sheet (Quezada)
- [location view path] — Quezada's room, morning
- [voice reference path] — VOX-QUEZADA (placeholder)
```

Notice what the example does: the blue shape gets no separate location tag because it is a one-off payoff described inline; the first two shots carry no dialogue because the action is the line; the CONTINUOUS pull-back binds the point to the shape as one gesture, while the hard cut frames the setup; the likeness lock (dreads, septum ring, neck tattoo, branch mark) is carried by the sheet reference, never re-described in the action text.

## Bigger than one scene

When the owner describes an episode — several locations, a chain of story beats, more than ~20–30 seconds of action — split it into numbered scenes (`SCENE 1: …`, `SCENE 2: …`), each a fully self-contained prompt with its own duration, timestamps, and attach checklist. Never cram an episode into one generation; consistency across scenes comes from the shared assets, not from one giant prompt.

## When a generation goes wrong

The owner will come back with imperfect results. Change as little as possible — the entire value of the asset pipeline is that every iteration builds on the same foundation instead of rolling new dice:

- **Voices swapped or mixed** → almost always an untagged or mistagged dialogue line. Find it, tag it, regenerate. Do not rewrite the scene.
- **Character drifted** (wrong jacket, sudden beard, new colors, WRONG HAIR) → confirm the character sheet is attached and named at its first mention in the failing shot; if it already is, add one clarifying detail to that shot ("dreads, tight compact mohawk, short on the sides") rather than re-describing the whole design. If the hair still drifts, the shot is rejected and regenerated — never accepted.
- **One shot is wrong, the rest is great** → rewrite only that shot and keep every other line verbatim. Verbatim matters: unchanged text keeps unchanged results plausible.
- **Small glitch at the very start or end** → recommend trimming it in the edit instead of regenerating. A trim is free; a regeneration is a new roll of the dice.
- **"Make it N seconds"** → keep the story, rebuild the shot plan for the new length, re-tile the timestamps, shrink dialogue to the word budget.
- **A cut the owner confirmed good must NOT be extended.** New beats go in a NEW scene, later in the flow — never inserted between confirmed beats. Do not go backwards. Work forward.

Deliver every production prompt in a copy-paste-ready block. The next step is always the same: attach exactly what the checklist says, generate, gate own-eyes against the likeness lock and the frame map, and show the owner.

## Sources (clean-room study — method adapted, not copied)

- Sanji Nai-Chien, "AI Animation Pipeline: How I Make Cartoons 100% With AI" (YouTube, https://www.youtube.com/watch?v=JFTe5fbERGg) + his cartoon-scene-builder skill file (Google Drive, free). The directing chain, the Project Bible, the visual-lock field, the timestamp tiling, the dialogue budget, and the fix rules are adapted from his method, rewritten here in Dream Girl's own words for Dream Girl's own pipeline. His Higgsfield service, his Leo/Baxter example world, and his 3D Pixar-style line were NOT carried over — Dream Girl's world, style line, and asset references replace them wholesale.
- Dream Girl canon: `docs/BIBLE.md`, `docs/CAST.md`, `docs/production/STUDIO-ARCHITECTURE.md`, `docs/production/PREPRODUCTION-PIPELINE.md`, `docs/production/ANIME-FPS-AND-CONSISTENCY.md`.
