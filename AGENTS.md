# AGENTS.md — Dream Girl

Operating rules for working in this repo. Rules are added additively as they are adopted; nothing here is rewritten or deleted without the owner saying so.

## SELF-IMPROVE KIT — WIRED IN (2026-11-16, owner order WIRE-IT-EVERYWHERE)

The see-better / think-better / work-better kit's canonical home is mhvnsnt/physics-playground-pwa, `docs/build-a-bitch/tools/self-improve/` (visual QA, source verification, lane-ops guards, reference library). This repo uses the same methods and the same kit — appended additively 2026-11-16, nothing above was rewritten or deleted. Do not fork the kit into this repo; improvements land in the canonical home and this repo points at it.

## SELF-IMPROVE METHODS (2026-11-16 — method rules under the HIGHEST-STANDARD BAR order, not owner-word laws; the tools live in mhvnsnt/physics-playground-pwa, docs/build-a-bitch/tools/self-improve/ (canonical in-repo home; working mirror at ~/workspace/agent-ops/self-improve/))
These fix the exact failure modes the owner named on 2026-11-16 ("running me in circles"): search-only research, lanes re-briefed from the top, process reported instead of proof, lists instead of wired work. The scripts are the enforcement; the rules are the requirement.

### EVIDENCE-LABEL LAW
Every research source carries exactly one label, in those words:
- **FETCH-VERIFIED** — bytes were fetched in this run (or `git ls-remote` answered). Size + sha256 recorded in the verify log.
- **SEARCH-VERIFIED** — page text was seen, but no artifact bytes were pulled. Never ranked as pullable, never presented as "we have it."
- **UNVERIFIED** — fetch failed. The exact error is recorded. Never enters a ranked list.
- **BROWSER-GATED** — needs a live-browser check (login, JS, download button). Goes on BROWSER-QUEUE.md, never left "unverified" forever.
A source enters a ranked list ONLY as FETCH-VERIFIED with a licence verdict present. No verdict → NOT-RANKABLE. The tool is `research-verify/verify_sources.py` — a lane that ranks a source without running it (or without the verify log) has not verified it.

### VERIFY-LATER-QUEUE LAW
A 429, 5xx, timeout, or DNS failure is recorded as RETRY-LATER with the exact error and queued in `verify-queue.jsonl` — then re-run with `--retry-queue` after a pause. "Re-fetch later" written in a report with no queue file and no retry is not a plan, it is a dropped source. Search-verified is the ceiling for a queued source until the retry lands.

### BROWSER-QUEUE LAW
When a check needs the live browser (Mixamo downloads, login-gated pages, JS-only buttons), the lane writes the exact URL + what must be confirmed into the workdir's `BROWSER-QUEUE.md` and flags it to the parent in its report. The parent runs browser checks; the lane never claims the site is down from a fetch error alone, and never leaves the item UNVERIFIED forever.

### RESUME-BRIEF METHOD
A successor lane is briefed from the checkpoint, never from the top. The writer of a resume brief MUST: (1) quote the checkpoint's exact next step verbatim; (2) count the disk state themselves (file/frame/cache counts — never the dead lane's numbers); (3) list what is DONE and forbidden to redo. Template: `lane-ops/resume_brief.md`. If the checkpoint is missing or stale, the first step is re-establishing it from disk — not re-briefing the whole task.

### VISUAL-QA-BEFORE-CLAIM LAW
No visual claim ("matches source," "fixed," "identical," "changed") without a deterministic check run first:
- Pair claims (before/after, orig/served): `visual-qa/pair_compare.py` with `--expect same|different` — SSIM + pixel-diff + heatmap. The machine gathers the numbers; the agent's eyes judge the same frames. A lane's numbers alone never pass a visual gate (the identity audit proved "loaded OK" ships broken models).
- Frame-set claims (capture complete, film assembled): `visual-qa/frame_set_gate.py` — contiguity (a count alone is NOT proof; ffmpeg stops silently at the first gap), zero-byte/truncation + PIL decode, frozen sha-identity vs manifest, full-decode + frame count of the assembled mp4.
- Own-eyes still required on the checked frames. The scripts make the check cheap; they do not replace looking.

### NO-LISTS-WITHOUT-PULLS LAW
A research deliverable is pull attempts + artifacts (or honest failure records with exact errors), not a list of names. A source the lane never attempted to fetch is UNVERIFIED and unranked. A finding without a pull-in (or a recorded, retried failure) is incomplete work — the RESEARCH-TO-REPO LAW already says so; this is the method that enforces it.

### ADDENDA-MAILBOX RULE
A coordinator holds late owner addenda in a mailbox file in its workdir and folds them in at synthesis. Never send follow-up instructions to a lane that already completed — the send fails and the angle gets lost. If a completed lane's report lacks the new angle, spawn a follow-up lane for that angle only, or fold it into the synthesis with the gap named.

### PRE-DELIVERY CHECKLIST LAW (round 2, 2026-11-16)
Nothing reaches the owner without a delivery checklist. The tool is
`visual-qa/pre_delivery_checklist.py`: it hashes the deliverable, runs the
applicable kit checks (colour/light, pose, face, video probe, pair vs
source, reference compare), and REQUIRES `--seen "..."` — the agent's
own-eyes attestation of what they actually looked at and saw. No `--seen`
=> DELIVERY-READY NO, nothing is stamped. The checklist cannot verify the
agent's eyes — but it makes skipping the look a VISIBLE omission, and a
delivery without one is an incomplete delivery. Intentional frozen holds
in a film are attested with `--allow-frozen "reason"` (frozen-runs-only
→ WARN); black/blown frames can never be attested away.

### REFERENCE-METHOD LAW (owner 2026-11-16 ~09:45–09:47 EST)
The way to learn what's good is the top of the field, worked down the list
from the top. The library lives in mhvnsnt/physics-playground-pwa, `docs/build-a-bitch/tools/self-improve/reference/` (manifest.json:
title, source, licence, why it's the top of its field, sha256 — FETCH-VERIFIED
only; BROWSER-GATED items go on BROWSER-QUEUE.md, never faked). Every visual
deliverable is compared against the top reference for its field with
`visual-qa/reference_compare.py` — side-by-side sheet + BELOW / MEETS /
ABOVE bands. The reference is the FLOOR, not the ceiling: MEETS is industry
standard reached, ABOVE is better than the top, BELOW is fix-before-delivery.
The side-by-side sheet is shown to the owner every turn so he can approve —
TWO PAIRS OF EYES. A number alone is never the verdict.

### REPO-PREFLIGHT + RUN-GUARDED
Before any lane cuts a branch: `lane-ops/repo_preflight.sh` (clean tree, base branch present, fetch fresh). A dirty or stale clone is a hard stop — cut from a fresh clone or via the API instead. Long-lived runners (capture loops, watchers, servers) always launch under `lane-ops/run_guarded.sh` (flock) — a VM-restart relaunch can never start a second copy (the duplicate-runner race from Life Cut v2.2, twice).

## PRESENT-REFERENCES-EVERY-TURN RULE (owner 2026-11-16 ~09:47 EST)
Show him the best references when found — EVERY turn we work, no exceptions. Show the references + things found so HE CAN APPROVE them. Then compare them to our work — TWO PAIRS OF EYES. Side-by-side OR one individually then the next — either way works, as long as he sees both and judges. Presenting new information every turn is not optional and not something a lane does for me — it is my job in the reply itself.

## PULL-IN-FIRST LAW (owner order, Nov 27 2026)
Never hand-tool or build from scratch anything that already exists. Before writing new code, assets, rigs, animations, tools or pipelines, search for and pull in complete existing work in full: commercial/industry-standard tools the owner owns (e.g. Toon Boom Harmony), open-source engines, templates, kits and add-ons, mocap/animation libraries, and already decoded or deciphered formats and data (the owner's reverse-engineering and teardown repos, Tekken 7 Steam files, community modding tools). Wire them in instead of rebuilding. Hand-building is allowed only for the parts nothing existing covers, and the PR must say what was searched. Licensing: decoded commercial game data stays in private repos for reference; anything shipped or sold must use owned, licensed or open-licensed pieces.

## BLINK LAW (owner, Dec 14 2026)
Owner's words: "Put the fixed weight and the way you did that, the way you actually found the correct place to place that without me having to tell you all specifically and do all the measurement myself. Get all that into the repo ... so all the things we're doing still have all of that and can do that again instead of me having to repeat, oh, that's broken, fix that, don't make me have to measure it".
Every blink in every cut goes through `tools/blink/` (README there): a `blink.json` next to the frames, `measure.py` finds the eyes and lid lines and the agent checks its sheet with their own eyes, `render.py` redraws the blink from the cut's own pixels so the lid comes down from above the top lashes and covers the whole eye, and `check.py` must PASS. `tools/blink/gate.py` runs in `.mspawn/still_works.txt` and CI; a blink that hasn't passed it is not shown to the owner. Never ask the owner for a measurement the tool can take.

## DRAWING-RATE LAW (owner, Dec 14 2026, 2:02 PM CT) — supersedes every "12 dps floor/bar"

Owner's words (verbatim): "Aren't we supposed to be reaching 24 to 48 drawings per second, not just 12 on most scenes? Some scenes are okay at 12 FPS based on study, but for what we're aiming towards animation wise, Metalocalypse, anime, stuff like Uzumaki and other animes, Yu Yu Hakusho and stuff like that, JoJo's Bizarre Adventure, like they're way more than 12 drawings per second, and only a certain percentage or certain scenes of the show would be hitting 12 drawings per second. Most of them would be hitting higher than that. And document that in a repo in the making of the show, the agents, MD, and everything, because you keep getting lazy."

- **Target: on ones.** Most scenes get a new real drawing on every frame: 24 unique drawings a second at 24 fps playback, 48 at 48 fps playback (the Nov 10 standard in `docs/ANIME-PRODUCTION-STANDARDS.md`).
- **12 a second only where the study supports it** (a hold, a quiet beat, a slow drift) and only for a minority of scenes. Each such cut writes its reason in its `drawings.json` (`target_reason`). 12 is never a default, a bar to aim at, or a reason to call a cut finished.
- **Real drawings only** (REAL DRAWINGS + LIKENESS LAW): crops, slides, zooms, rigid pieces moving alone and interpolation never count.
- **Measured, not claimed.** Every cut gets a `drawings.json`; `tools/drawings/gate.py` counts real drawing changes per second (camera moves and rigid slides removed) and writes `evidence/drawing-rate.txt`. A cut below its target stays "in production" and is never reported as finished or delivered; a cut marked "deliverable" below target fails the gate. Reports give the real count and how many drawings are missing.
- Older text in this repo that names 12 dps as the scene floor or bar (TIMING-STANDARD, timing_rules.json, timing_check.py, PRODUCTION-LINE-V4, QC docs) is superseded by this law; those files keep their history and point here.

### Drawing count for puppet cuts (Dec 14 2026 correction)
A puppet cut's drawing count comes from its own frame map (`drawings.json` "exposures": which drawing each piece shows on which frame). Pieces that move, turn or scale on a bone are not new drawings. The pixel counter in `tools/drawings/` is only an upper bound for puppet cuts (it sees a head piece turning on a body piece as a change) and is never reported as the count. Root cause of the miscount it fixes: CUT 001R was first reported at 10.75 real drawings a second from the pixel counter; its frame map shows 1.75.

<!-- STANDING-RULES-2026-12-16 -->
## POSTER WALL LAW (owner, Dec 18 2026)
Owner, verbatim: "those posters in the background, you know, there's too many repeated ones. We made a whole bunch of posters in the repo and rules and stuff for the posters we have made and which ones get used and which don't. Make more various posters so there's no repeat posters on the wall. That's one of the biggest issues with that"
- No poster, no subject, no motif (two moons, two bunnies, two big hearts) and no look-alike twice on a wall; no poster in two locations; retired stand-ins (`poster_0`–`poster_11`) never go up.
- Posters go up only through `tools/bg/poster_walls.py` from `production/backgrounds/textures/POSTER-WALLS.json`. Never by formula (`poster_{k%12}` was the bug: 6 designs on 37 slots).
- Need more slots? Make more posters (`tools/posters/make_posters_v4.py` is the pattern), add them to the pool, then to one wall.
- Gate: `python3 tools/posters/wall_gate.py` (still-works + CI). See `docs/production/POSTER-PACKS.md`.

## STANDARDS RATCHET LAW (owner, Dec 18 2026)
Owner, verbatim: "Alright, what I need you to do is get all of how you've been making stuff so far into the repo in your process. Pretty much each time we up the standard, create a gate, create a standard, something that we cannot regress past, like underneath."
- How each piece is made, with the commands: `docs/production/HOW-WE-MADE-IT.md`. Update it whenever a step changes.
- Every standard lives in `docs/production/STANDARDS-LEDGER.json` with his words, its date and its gate. When a standard goes up: add or raise it there, put its gate command in `.mspawn/still_works.txt` and `.github/workflows/ci.yml`, then run `python3 tools/standards/ratchet.py --lock`.
- `tools/standards/ratchet.py` fails if a locked standard is removed, a gate isn't in still-works or CI, or a number drops below its floor (floors in `docs/production/standards-floor.json` only go up).
- `tools/standards/law_scan.py` holds "tweening, never interpolation": no script may call RIFE, FILM, DAIN, minterpolate, Flowframes, ToonCrafter, AnimeInbet or EISAI on a shot.

## DOUGA REDRAW LAW (owner, Dec 18 2026)
Owner, verbatim: "we're not gonna hire an animator. We're not gonna hire an animator, and I'm not gonna hand draw them. We're gonna do it in the repo how, like, study the Git history in the repo and all the work and how we've been doing everything, and you'll see all the tools and stuff that we're using to draw this stuff and to make it and to generate it. And you actually can use Blender, you can use Grease Pencil, you can use AI generation, you can use a mix and match of all the industry standard stuff and experimental stuff and AI stuff and everything there is out there agentic wise and all that, and log all this in the repo and document it as the standard in the gate"
- Missing drawings are made by the repo's own tools, never by asking him to draw or hire. Method: `docs/production/DOUGA-METHOD.md` (`tools/douga/douga_redraw.py`): trace the locked art into shapes and draw each frame fresh on a tween curve; never move, warp or slide the old pixels; never AI on Tammy's face.
- Gate: `python3 tools/douga/douga_gate.py <cut>/drawings.json` — every claimed new drawing must still differ after lining up (0.4% floor); the old puppet frames must FAIL its self-test.
- Her head is never re-filled: the redraw keeps the locked painted head above the shoulder line (`keep_above_y`), and the gate's HEAD GUARD fails any frame whose visible head pixels differ from it. Eye travel is `tools/douga/gaze_redraw.py` (her own iris re-placed row by row inside her whites, measured off f1); the gate checks every gaze frame stays inside her face box. Breath is `tools/douga/breath_redraw.py` (her shoulder line and sweater fold re-placed per frame on the hair's breath curve; nothing above her shoulders touched). The mouth is `tools/douga/mouth_redraw.py` (her own lips, corners turned up column by column into the script's soft smile; her jaw line never pulled in). Check the whole head at full size before showing anything.

## ROOM ITEMS LAW (owner, Dec 18 2026)
Owner, verbatim: "And then there's like those little snowman shaped plushies on the desk up there. Look through the little images, all the images, anything that shows Tammy or Tammy's room, and all the little plushies that might be around in the images that are not this 3D room here, so we can start making little 3D versions or little Blender versions of the things that appear in the room, in the images and stuff, the little plushies and things that would be on the shelf up there, so it's not so procedural. So, you know, it has some continuity and some identity to being her room, and not just having random stuff in it that you never see in none of the other images. You see what I mean? Like those little snowman plushies. There's too many of them. It's repetitive. It's just like how the posters used to be repetitive. It takes away from the identity."
- Items come only from `production/backgrounds/textures/ROOM-ITEMS.json` (each names the photo it was seen in) through `tools/bg/room_items.py`; each has its own builder in `tools/bg/tammy_items.py`. Branded characters are built plain (no logo face, no bow).
- No item twice in a room; no looped procedural plush. Gate: `python3 tools/bg/room_items_gate.py`.

## Standing rules (owner, 2026-12-16 — correct by default, never make him repeat these)

- 2D IS 2D, 3D IS 3D LAW (user, 2026-12-16): across all show/cartoon/anime repos, 2D and 3D versions stay separate unless he merges them. Some shows are 2D-only, some 3D-only, some (e.g. Cape Jones) have both. 2D means real 2D animation: drawings, Grease Pencil rigs, generated images/frames and video made the 2D way. 3D means real 3D models/rigs animated the 3D way. Never present 3D from a flat angle or 2.5D as the 2D version, and never present 2D/2.5D as the 3D version. Higgsfield/Kling 4.5/Wan/GPT-6.3 Astra (reel 2026-12-16) get researched, pulled in and wired into all show/cartoon/anime repos under this law: generated video is a 2D-route tool (panels/frames to shots, Grease Pencil cleanup/rigs) and, for 3D shows, previz/reference/inserts only; final 3D stays real 3D rigs in Godot/Blender.

- FINISH FIRST LAW (user, 2026-12-16, all games/shows/everything): agents keep building pipelines, tests, inventories and fixes around the work instead of finishing anything; an animator/studio would have finished Episode 1 by now, AI is supposed to help not hinder, and he has nothing finished to show. From now on every project drives ONE locked-scope finished thing first (rough cut episode, playable match/build) with draft-first proof he can watch/play, polish after. No new pipeline/inventory/perfection lane may jump ahead of the finishable deliverable; reports lead with the finished/watchable/playable thing or exactly what blocks it.

- READY BEFORE CREDITS (user, 2026-12-16): never spend generation credits/money until everything is ready first (script locked, model sheets, start/end frames, prompts, voice, edit timeline) and shown to him; jumping the gun and spending to do it wrong is the failure he keeps catching. Prefer free top-level routes that do as good or better (open weights, daily free tiers) before paid credits.

- ACCOUNTS/TOOLS WIRED INTO REPOS (user, 2026-12-16): everything that can go into show/game work (tools, accounts he authorises, credit routes, top industry-standard method) gets wired directly inside the repos as a non-secret registry/pipeline pack, so he never has to repeat "go get this, go use this, find the best way" to agents again. He has Google AI Pro Flow credits, including a second Google account Marquise Whitaker Gmail account with way more Flow/Veo credits; Higgsfield free account holds 10 welcome credits untouched. No passwords/credential values in repos, ever; saved logins stay in Secure Vault, agent clicks Google/account/Continue.

- CORRECT BY DEFAULT (user, 2026-12-16): work should be done so correct that all he has to do is come in with new ideas. He should not still be repeating something said three months ago a hundred times a day. Every standing rule is applied without being re-asked, checked against the repos/memory/registry before acting and before reporting; if he has to repeat a rule, that is an agent failure to record and fix permanently, not a new instruction.

Tools/accounts registry: docs/higgsfield-anime-pipeline/TOOLS_AND_ACCOUNTS.md in show repos (Flow Pro primary incl. Marquise Whitaker Gmail Pro pool, Higgsfield free 10cr held). Anti-slop: locked model sheets, storyboard start/end frames, Frames-to-Video + Ingredients, one action per short shot, draft-select-retake, Grease Pencil cleanup, edit/sound/captions; never one-prompt text-to-video as finished shot.
<!-- /STANDING-RULES-2026-12-16 -->


---

## PULL THE REAL FILES/CODE, NO HAND-TOOLING (owner order 2026-12-18 20:46 CST, emphatic, Bannon/Top Rope convergence + all games)

Show fixes/improvements on VIDEO and keep improving by pulling GTA VI, Lyra/Unreal, WWE 2K26 and every other named game's actual files/code — physics, boning, skinning, meshing, rigging, animation, cloth, collision, the industry-standard way each system is really done — instead of hand-tooling substitutes that keep producing defects/bugs. Research and audit first: the fixes already exist in the held material, agents have access to them, laziness/hand-tooling is why defects persist. This law goes in AGENTS.md, the repos, workflows, pipelines and handoff documents so every agent follows it without being told again.

### Top Rope convergence note (owner order 2026-12-18 20:41 CST)

Top Rope converges into Bannon (mix both branches, each fixes/adds to the other, video proof per wave; Savi builds Top Rope, Muse messenger only; HUD + labeled buttons always; referee-clean; source-exact animations with physics variation on top; no procedural ring fallback). Full text lives in mhvnsnt/Bannon-game and mhvnsnt/m-spawn.

---

## WRITING RULE - human, soulful, never AI-slop (Mars, 2026-12-20 13:27 CST, standing, apply every turn)

Every line of dialogue, on-screen text, diary/page text, and anything a
character says or that shows identity, character, feeling, or emotion must
sound human - romantic and poetic where the moment calls for it, soulful,
specific to that character in that moment. Never AI-slop, never generic
stock phrasing, never below production/studio industry standard.

Build lines from research of real writing - real anime, real romance
novels, real action novels, real cinema, highly acclaimed work - studying
principles only: structure, subtext (what is meant under what is said),
specificity over generality, rhythm and breath, restraint (leave the
feeling partly unsaid), and a voice only that character could have.
Never copy copyrighted dialogue or text from those works.

Check every line before it ships: read it aloud; could only this character
say it, to this person, now? Is there a concrete image or action instead
of an abstract claim? Is anything stock, cute-clever, or explaining the
emotion instead of showing it? Cut or rewrite until it passes.

Example (Mars, 2026-12-20): Tammy's diary line "I drew us in the margin
again" was disapproved as AI-slop. His replacement, exact: "I drew us
together again." Only that line changed; everything else in the proof was
good. Full principles and check list: docs/WRITING-RESEARCH.md.
This rule is said/applied every turn, in AGENTS.md, HANDOFF.md, LAWS.md,
memory, and handoff documents.


---

## NO BURN-IN LABELS RULE (Mars, 2026-12-20 13:52 CST, standing, every turn)

No burn-in labels, filenames, debug text, info strips, or caption bars on
any shown picture or video, ever. That information lives backend only -
filenames, manifests, logs, commit messages - never attached on top of
the file being shown. Clean frame only. Mars caught a black info strip
burned into a proof still 2026-12-20; he was right. Eye-check the
bottom-left / edges of every shown still and video frame before showing.


## APPROVED VERSION - wave2 v7 (Mars, 2026-12-20 17:05 CST)

Mars verbatim: "Okay yeah that's approved. All the other ones are not
approved. This one is approved"

Approved: `spawn/diary-hub/wave2/proof/wave2_page_physics_v7_together_back_cast_drawing_clean_20261220.mp4`
(contents front, flip lands/stays, back-page Tammy+Terico cast drawing,
"I gave you the good smile this time.", Tammy page "I drew us together
again.", no burn-in, sticky notes/lists/Polaroid/stickers/stamps).
All other versions (wave2 v3/v4/v5/v6, wave3 v8 video/still) are NOT
approved - superseded/do-not-use as approved; checkpoints kept, never
deleted. Full record: `docs/production/mars-wave2-v7-approved-20261220.md`.
