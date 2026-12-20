# HANDOFF — Dream Girl

**Last updated: 2026-12-18 (CUT 001R v9: soft smile, every douga beat drawn; v8: breath drawn; v7: head kept, gaze drawn, head guard; v6: douga redraw + her real room items); 2026-12-14 (CUT 001R v3 landed on main); before that 2026-11-23 (America/New_York).**
**Repo:** `mhvnsnt/dream-girl` (PRIVATE), default branch `main`, main tip 369123b (#93, 2026-11-22).
**Purpose of this file:** any agent that picks up work here reads this FIRST, then the linked docs. It states what we've done, where we're at, and what we're working toward — so the owner can say "go to this repo, pick up the work" and you just know. Update this file in the same PR whenever the state changes (add, don't delete).

## 1. What this repo is

The Dream Girl show repo. Dream Girl is the owner's new anime show — diary/pink Sailor Moon × Hello Kitty, for a female audience, B&W manga intro over pink pulling into color. Art stack: Junji Ito + Sanrio + Sailor Moon + DBZ + Naruto + MHA + Yu Yu Hakusho; the dark pole is Tokyo Ghoul / Psycho-Pass-style 2D darkness and lighting against bright washed pastel Sanrio — style only, never cyberpunk, never future.

Cast: Tammy Fudo aka Worm Ugly leads (31, Wesley Chapel FL, from Côte d'Ivoire; the story is INSPIRED BY her, agreed in his Mars DMs). Janae Vanenburg II is #2 (enters ~ep 5; her hand-sculpted glossy cartoon-face BELT BUCKLES are the secondary visual language). Quezada Christopher (Stand user), Dion Blackhart / Ozzie Blackheart, Montray Brooks, Boochie Boo, Terico Vega, Valerie (based on Zuri Hart — goth-catgirl rival/foil, EP2/EP3 entrant).

**VISUAL EMBARGO (owner, 2026-11-11):** do not post any Dream Girl character sheets, promo art, portraits, or anything visual from Dream Girl until he says so. Text-only posts may be made.

## 2. Where we're at

### DONE
- **This HANDOFF.md landed (2026-11-22, PR #93 merged, 369123b — main tip).** The repo pickup doc is on main.
- **Tammy sheet of record — V4 (owner, 2026-11-10).** Locked composition: v1 eyes, v2 nose and lips, v3 body (v3 body is her OFFICIAL body). All V1, V2, V3 outfits saved in her wardrobe file. The settei face is her anime likeness, perfect — a main likeness language for production.
- **Janae likeness of record — profile d45 (owner, 2026-11-11).** Looks most like her of all her art and sheets; the forefront anchor. V6 face and other approved pieces stay as likeness languages under it.
- **Valerie bare-body sheet — V4 done.** All three portraits approved (cat-paws, close-up, front). Fangs: yaeba canines showing even mouth closed. Nose broad, rounded tip, PROMINENT — never minimized. Teeth defined white + yaeba fangs; lips FULL/PLUMP, never thin; ass from back VERY LARGE/ROUND per her real back frame. Cat ears are NOT default — variant on one outfit only.
- **AnimLab wire-up (2026-11-22, PR #92, merged, e287cc7).** `tools/animlab/` + pipeline docs. AnimLab v0.2.27 binary landed on Release `production-stack-free-20261120`. Smoke test is PARTIAL, not a pass (see Blocked).
- **CUT 001R frames staged (2026-11-22).** All 96 character frames + 96 effects frames staged; first 24 frames on the branch (commit 0f6b3706), all 24 verified, the chest line still in there. Run 36 relaunched after the earlier frames were lost to a /tmp wipe (see Rules).
- **CUT 001R v3 staged on the branch (2026-11-23, branch-only — NOT merged).** Branch `tools/production-line-v4`, tip 7bd5ac7 (2026-11-23T11:37:39Z): "6B final gates v3: claims + manifest + timing + gate record + 4 gate frames + mp4". The v3 staging lives ONLY on that branch — nothing from it is on main. Do not present it as landed, and do not merge it on a lane's say-so.
- **Dion body + outfit sheet approved.** On-show name Ozzie Blackheart; his real height 5'6" by his own word — tall language about him is perception only.

- **DIARY HUB ON SPAWN, ROUND 1 (2026-12-14)** — `spawn/diary-hub/`. Spawn game `@mhvnsnt/game-4` (dev build, unpublished). Pink diary on a bedroom desk: cover, contents with 8 tabs, one page each for Tammy, Janae, Quezada, Ozzie, Montray, Boochie, Terico, and Valerie locked. Uses only the approved clothed cutouts (no cast-refs photos, no bare-body sheets); every figure checked against its source. Pictures of all 10 pages in `proof/round1/`; Spawn's 8 world files in `spawn-world/`; Marq's words and every Savi message verbatim in `DEV_LOG.md`. Spawn work for Dream Girl stays in the dream-girl channel, not main chat.
- **CUT 001R v9 — HER SOFT SMILE (2026-12-18).** Her approved mouth to f61, then her own lips turn up into the script's soft smile by f72 (`tools/douga/mouth_redraw.py`), checked by the douga gate. Every beat on CUT 001R's douga order is now drawn. `dreamgirl_ep01_cut001r_v9_picture.mp4`. Next for 001R: the owner's eye on the whole cut.
- **CUT 001R v8 — SHE BREATHES (2026-12-18).** Her shoulder line and sweater fold redrawn per frame on the hair's breath curve (`tools/douga/breath_redraw.py`), checked by the douga gate. `dreamgirl_ep01_cut001r_v8_picture.mp4`. Still owed in 001R: the mouth.
- **CUT 001R v7 — HEAD KEPT, GAZE DRAWN (2026-12-18).** v6 had re-filled her crown and bangs flat (checked tips only); v7 keeps her painted head above the shoulder line, the douga gate's HEAD GUARD fails any frame whose head differs from her locked art, her eyes travel from the tablet to camera f49–61 (`tools/douga/gaze_redraw.py`), and the shelf figures are bigger. `dreamgirl_ep01_cut001r_v7_picture.mp4`. Still owed in 001R: body and shoulder breath, mouth.
- **CUT 001R v6 — DOUGA REDRAW + HER REAL ROOM ITEMS (2026-12-18).** Owner: no animator, no hand drawing; make the 89 drawings with the repo's tools and make it the standard with a gate; and the repeated snowman plushies go, replaced by the items in her photos. Audit of the repo's drawing routes in `docs/production/DOUGA-METHOD.md`. Her hair is now drawn fresh on all 96 frames (`tools/douga/douga_redraw.py`), counted 24/s, proven by `tools/douga/douga_gate.py`. 16 real items (whale, bunny, strawberry and pink cat plushies, bear-hood plush, chibi doll, three figures, tan bear, heart box, tin lunchbox, crochet flowers and butterfly, white kitty) built in `tools/bg/tammy_items.py` from `ROOM-ITEMS.json`, gate `tools/bg/room_items_gate.py`. Plates 000D, 000E, 001R re-rendered; `dreamgirl_ep01_cut001r_v6_picture.mp4`. Still owed in 001R: gaze f49–61, body breath, mouth.
- **NO REPEATED POSTERS + STANDARDS RATCHET (2026-12-18).** Owner: too many repeated posters on the wall, and every raised standard needs a gate we can't fall below. Pack Four (24 new designs, `tools/posters/make_posters_v4.py`) + a wall registry `production/backgrounds/textures/POSTER-WALLS.json` placed through `tools/bg/poster_walls.py`; Tammy's wall now has 37 different posters (was 6 designs on 37 slots). All 12 plates with posters re-rendered. CUT 001R re-composited, blink redone (gate PASS): `dreamgirl_ep01_cut001r_v5_picture.mp4`. Process for every piece: `docs/production/HOW-WE-MADE-IT.md`. Standards + gates: `docs/production/STANDARDS-LEDGER.json`; new gates `tools/posters/wall_gate.py`, `tools/standards/law_scan.py`, `tools/standards/ratchet.py` in still-works and CI.
- **DRAWING-RATE LAW (2026-12-14)** — scenes animate on ones (24 real drawings/sec at 24 fps); 12 only where the study supports a hold. `tools/drawings/gate.py` measures every cut's `drawings.json`. CUT 001R, counted from its frame map, has 7 drawing changes in 96 frames = 1.75 real drawings/sec (its puppet is six fixed drawings moved on twos; only the blink changes art): 89 new drawings short of 24, listed in its DOUGA-ORDER.md; it stays in production. Voice, voice casting and lip sync come after the animation is finished (owner, Dec 14 2:10 PM CT). See AGENTS.md DRAWING-RATE LAW.
- **BLINK TOOL FOR EVERY CUT (2026-12-14)** — `tools/blink/` (find eyes, redraw, check) + `tools/blink/gate.py` in the M Spawn still-works list and CI. Every cut with a blink gets a `blink.json`; no blink is shown to the owner until the gate passes. See AGENTS.md BLINK LAW.
- **CUT 001R v4 — BLINK REDRAWN (2026-12-14).** Owner: v3's blink didn't come down from above the lashes and left the top of the eye showing. v4 redraws f73–f88 so the lid and top lash line travel down and cover the whole eye; `dreamgirl_ep01_cut001r_v4_picture.mp4` is the current cut. New gate: `tools/cuts/cut001r_blink/check_blink.py` measures eye showing + lash-line travel per frame (v3 FAIL, v4 PASS) — run it before showing any blink.
- **CUT 001R v3 LANDED ON MAIN (2026-12-14).** `episodes/ep01/cut001r-proof/` — 96 composited frames, layers, gate evidence, the TEMP-bed proof mp4, and a new no-audio picture master `dreamgirl_ep01_cut001r_v3_picture.mp4` (4.000 s, 96f, 24fps, 1920x1080). Brought over from `tools/production-line-v4` (7bd5ac7) on the owner's order to finish and merge. Composite + encode are DONE. Still open: 4.75 dps vs the 12 floor (needs a douga lane), no voice. See the folder's README.md.

### IN PROGRESS
- **CUT 001R — merge, composite, encode still pending** after the Run 36 relaunch. Next batch waits on memory clearing.
- **AnimLab full smoke (follow-up owed).** See Blocked — same partial state as Cape Jones.
- **Songs — redo owed.** Both new Dream Girl songs were REJECTED as bad: vocals an octave too high and chipmunk-like, beats weak, not studied deeply enough from his example songs. The redo starts from a full listen to those example songs.

### BLOCKED
- **AnimLab smoke PARTIAL.** Installs and launches, but the board was NEVER opened — stuck at the first-run workspace chooser (no window manager; Tauri localstorage). Vector drawing, rig/deformer, export all UNPROVEN. Grease Pencil stays the core until AnimLab proves on a real shot.
- **Songs rejected (see above).** No new song work counts until it is studied from his example songs first.
- **3D work PAUSED (owner, 2026-11-14 night).** No 3D Blender work, rigs, or puppet rigs right now, and no work on anything not yet approved — push it all to the repos, save it, get it off local disk. Focus is the 2D and generative work for the episode.

## 3. What we're working toward

**The bar:** real anime — actual drawings/sec and frames/sec matching the inspiration shows, researched before production. **Still-image panning/zooming on a single image is BANNED as episode content.** Motion work must be true motion, real animations and movements, never a still with a zoom or pan standing in for movement.

**The method:** tweening, NOT interpolation — no ghostly AI frame interpolation, no warping, smearing, melting, or double images. TikTok tweening-trend style: clean, solid, snappy, bouncy drawings on a tween curve with squash/stretch and overshoot; each inbetween a clean solid drawing at a point on the curve, never a blend of two keys.

**The goal in order:** (1) CUT 001R finished — merge, composite, encode; (2) episode production on the Cape Jones pipeline once Cape Jones proves it (Cape Jones is the test ground; Dream Girl inherits); (3) the two songs redone right, from his example songs.

**Likeness locks:** never whitewash — skin tone held as in real photos. Draw Tammy and Janae as thick, curvaceous Black women, never slimmed (Janae's v1 sheet was rejected outright for not looking like her body). Body, faces, hairstyles LOCKED unless he changes the art style; clothes can change when he says so. Two likeness tiers: the starter/default likeness saved as the base, and an upgraded secondary likeness 10–20% more anime in eyes and detail at Junji Ito level without changing identity — the original always kept.

## 4. Standing rules that apply here

- **Branch → PR → merge, always.** Never push to main directly. Add-only, zero-conflict PRs, no force pushes.
- **Checkpoint-and-save law:** CHECKPOINT.md first, update after every step; the repo is the save; resume, never restart.
- **No-temp-storage law:** nothing in /tmp or any wipeable location, ever. The 001R frames were lost because they sat only in a temp folder when a VM restart wiped them — finished work belongs in the repo, never only in temp or only on local disk.
- **No-gaps / solve-it law:** a gap or block is never the end of the work — route-switch until it's done or every reasonable route is exhausted with exact errors recorded.
- **Real-source-only:** every part comes from the actual source code and files, wired up fully. No hand-tooled lookalikes.
- **No stills with pans/zooms, ever, unless he explicitly asks for V1 or for it.** Tweening, not interpolation.
- **Likeness + body lock:** never whitewash, never slim Tammy or Janae. Prompt-generation from a description is REJECTED for Tammy's face — her likeness is built the industry-standard way from her real photos (photo-reference drawing locked into a settei).
- **Terico Vega — NO DRAG.** Drag is removed from his character. His real look: heavier build, full beard, short fade. The v1 sheet showing drag is superseded, kept on file only.
- **Dream Girl visual embargo:** nothing visual posted until he says so (see §1).
- **Show order:** Cape Jones #1, Dream Girl second. Cape Jones is the test ground; Dream Girl inherits its pipeline.
- **Sign-in standing approval:** Google/Gmail (fmmg.mars@gmail.com) and GitHub (mhvnsnt) are blanket-approved forever. Never ask him to do sign-in steps himself.

## 5. Key files and paths

| What | Where |
|---|---|
| Tammy sheets + wardrobe (V4 = record) | Tammy character-sheet / wardrobe files in repo (see README) |
| Janae sheets (d45 = likeness of record) | Janae character-sheet files in repo |
| Valerie sheets (V4 bare-body = record) | Valerie character-sheet files in repo |
| CUT 001R frames (96 + 96 staged) | CUT 001R branch / production files (commit 0f6b3706 = first 24 verified) |
| AnimLab wire-up | `tools/animlab/` + pipeline docs (PR #92) |
| Releases | `production-stack-free-20261120` (AnimLab binary), `panels-fill-20261121`, `smoke-tests-20261120` |
| Open PRs (do NOT merge blind) | #9 Tammy 3D rig v1 (review, don't merge) · #89 show-production reference, 17 shows (DO NOT MERGE — reference/study) · #91 canon: owner orders 2026-11-16 (movement gate, 3D no-restart, intro language) |

## 6. Open decisions needing the owner

- **Song redo direction:** the two rejected songs get redone from a full listen to his example songs — which example songs anchor the redo, and does he want to hear the study before the new songs are built? His call.
- **Upgraded secondary likeness (10–20% more anime):** built yet, or stay on the starter/default likeness for now? His call.
- **PR #91 (canon: movement gate, 3D no-restart, intro language):** merge, or hold with the 3D pause? His call — lanes do not decide it.
- **PR #9 (Tammy 3D rig v1):** review-only, don't merge — stays that way until he says otherwise, especially under the 3D pause.

## 7. How to pick up

1. Read this HANDOFF.md first, then the show docs / README in the repo.
2. Check what other agents are already doing before starting anything (never start a duplicate session).
3. Resume from the stated next step — never restart, never re-derive finished work. The 001R frames already staged stay staged; the next batch is the next work.
4. Land work branch → PR → merge, add-only. Stage finished work to the repo as it lands.
5. Update this HANDOFF.md in the same PR when the state changes. Verify with your own eyes before claiming anything done. Never post Dream Girl visuals anywhere until he says so.

<!-- STANDING-RULES-2026-12-16 -->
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


## PAUSED - Mars order 2026-12-20 17:15 CST (good stopping point)

Mars: get all local work into the repo, clear verified local copies, then
pause work on this show/repo. State at pause:

- APPROVED: wave2 v7 page-flip video (PR #112, approval logged PR #113).
  All other versions NOT approved, checkpoints kept.
- Tammy line locked: "I drew us together again." Back-page note:
  "I gave you the good smile this time."
- Standing rules in AGENTS.md/HANDOFF.md/LAWS.md: WRITING RULE (human,
  soulful, romantic/poetic, real-writing research, never AI-slop) and
  NO BURN-IN LABELS (backend only, clean saveable frames).
- Score: shipped hub 18/100; 27/100 supported once synced + in-game proof.
- Still owed 1 live step, 0/1 = 0%: Savi/Spawn sync round (dressed plate,
  book.js/diary.js, Tammy line, Valerie rectangle fix, page lands/stays,
  back-page cast drawing, in-game proof). No Spawn route in these runs.
- Held PRs, Mars decision pending: #89 (show-production reference, draft,
  DO NOT MERGE as-is), #9 (Tammy rig review, don't merge as-is).
- Local archive: unmatched local checkpoints/scratch landed under
  `spawn/diary-hub/local-archive-20261220/` in the pause PR; verified
  local duplicates cleaned after merge. Resume only when Mars says so.
