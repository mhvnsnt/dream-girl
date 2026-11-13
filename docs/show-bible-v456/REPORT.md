
# DREAM GIRL — SHOW BIBLE + V4/V5/V6 READINESS REPORT

**Lane:** show-bible-v456. **Date:** 2026-11-12 (evening). **Owner order:** 21:43 CT — the show has to live up to Quezada calling it "high budget anime wave." The actual SHOW after the intro is V5/V6, at least V4. V1/V2/V3 is ONLY for transition scenes and dramatic effect.

---

## WHAT CHANGED IN THE BIBLE

**The show Bible is updated, not rewritten.** The existing `docs/BIBLE.md` (487 lines, on `origin/main`) is kept whole, and the new material is appended as an appendix — so the owner's original language is never altered, only added to.

**New file 1 — the appendix (`BIBLE-APPENDIX.md`, staged as the tail of the updated `BIBLE.md`):**
- **THE V4/V5/V6 SHOW STANDARD (owner, 21:43 CT):** the intro is V1/V2/V3 by design; the show is V4+. V4 = V3 + full secondary motion + clean effects + consistent across cuts (THE FLOOR FOR THE SHOW). V5 = V4 + full production grammar at the studied shows' level (THE TARGET). V6 = beyond the ceiling. V1/V2/V3 is ONLY for transition scenes and dramatic effect — never the show proper. A tier is the WEAKEST phase. His grade stands over mine and over any lane's.
- **All new canon from 2026-11-12:** the V3 Chibi Language (Janae round-2 beats as examples of record); the poster finale as the V3 EDITION (target V3); the Painterly Likeness Variant (Tammy v2 + Quezada shot 2 — kept extras, use only when he says so); the Evil Doppelganger Twin (Quezada's twin, first footage = the rejected battle-beat clip, UNUSED); the first shonen-style battle is OZZIE vs QUEZADA (owner told Dion 21:40 CT); Dion/Ozzie has the most screen time along with Quezada; the Valerie Physique Standard (round-2 clips = the body reference); the Boochie Hair Correction (BIG WILD CURLS / loose faux dreads / freeform curls — NOT tight compact dreads, supersedes the old lock); the NO-SLIMMING LAW (a character's physique is their identity; a slimmed frame is a rejected frame); the Tammy face-canon locks (no face gems, no extra chest crosses, NO hoops ever, dark brown irises); the Janae Buckle Standard (almost real but still 2D, sparkly, glossy); the V3 Movement Grade (finale v1 movement is V3, close to V4); the Montray lesson (higher dps ≠ smoother — v2 at 42.58 dps felt faster/jumpier than v1 at 14.83 dps; smoothness comes from the SHAPE of movement); the Safety Feel Rule (the checker counts flashes, not the subjective safety feel — his feel is the gate); the shugorei naming (SHUGOREI / NIGI-MITAMA / ARA-MITAMA / SHIKIGAMI — NEVER "Stands", rename sweep still owed); the beaded bracelet lock (NO AI TELLS); intro-usable vs show-ready; the white-void language; the turnaround as returning universe language; the outro direction (fully V5 cinematic, One Piece / Inuyasha / Yu Yu Hakusho, quick credits crediting HIM as creator); the AMV's non-canon status; the talking clips (both V4, shot 1 = default, shot 2 = painterly variant, subtitles wrong, baked-in voice NOT approved — a little British); the voice rule; the shugorei COST (still owed); the episode structure (EP1 = three parts, "THE GIRL IN THE DIARY").

**New file 2 — the universe languages doc (`universe-language.md`):** all 12 languages, each with what it is, when it is used, and its example of record: (1) Diary (PRIMARY), (2) Buckle Art (SECONDARY), (3) Sketchbook, (4) Darkness & Lighting, (5) Perception, (6) Sketchbook-to-Real Transition, (7) The Turnaround, (8) Quezada White Void, (9) V3 Chibi Language, (10) Selective Color, (11) Sketch Transitions, (12) Logo + Emblem Swirl. Plus an index table.

**The Grok stub list is confirmed:** `docs/show-bible.md`, `docs/universe-language.md`, and `docs/intro-01-storyboard.md` were ALL ABSENT on `origin/main`. This lane creates the first two (the Bible update + the universe-language doc) in the dream-girl repo. `docs/intro-01-storyboard.md` is still owed (the intro storyboard lives as the e-konte + the per-cut frame maps, not as a single doc).

---

## TOP 5 AUDIT FINDINGS

1. **The live-view servers ARE running (verified 21:46 CT) — the quality loop's "still DOWN" was stale.** Xvnc pid 4401, websockify pid 4402, ttyd pid 4403, all LISTENING. What is actually missing is the PUBLIC LINK (no public address, Tailscale not connected, Cloudflare sign-in dead). Do not confuse "servers down" with "no public URL" — they are different problems.
2. **The local `main` ref was STALE (c2572e4, not 74e92a51).** Every "on main" claim in this audit was re-verified by fetching `origin/main`. Any lane working from the local `main` ref is working from an old tree.
3. **The show's working stack is missing its own safety + diagnostic + rig-method docs.** The photosensitivity checker, the flow diagnosis, and the Harmony cutout method are all staged on branches, NONE on main. A lane that doesn't know those branches exist will skip the flash check, repeat the flow defects, and build a rig without the method.
4. **The show has no voices.** Voice weights v1 is on main, but NO voice is fitted and all 8 donor clips are MISSING. The only voice that exists is the baked-in talking-clip voice, which the owner rejected (a little British). VOX-QUEZADA and VOX-DIARY are both owed.
5. **The V4/V5 method exists on paper but has not been applied to a shipped cut.** The movement research (11 changes) and the satsuei pass are both proven as research/proofs, but no cut has shipped with the full method yet. The Montray v3 rebuild is the first lane using it — it is the proof that the method works, or it is not.

---

## TOP 5 GAPS (what we need next, in priority order)

1. **G1 — Wire in Tahoma2D 1.6.3 (the 2D animation app).** Free, open source (modified BSD), fork of OpenToonz (Ghibli lineage), Linux available. The show has NO 2D animation app — every cut is grids + ffmpeg scripts, which is why likeness drifts and framing jumps. Tahoma2D gives a real Xsheet, real timing, real camera, real compositing, and Rhubarb lip sync built in. Route: GitHub releases `.deb` or Flathub. Close now.
2. **G2 — Wire in Rhubarb Lip Sync 1.14.0.** Free, open source, CLI. Reads a recording, picks the mouth shape for each moment, exports TSV/XML/JSON. The show has NO lip sync. Route: https://github.com/DanielSWolf/rhubarb-lip-sync/releases. Close now.
3. **G3 — Fit the first real voices (VOX-QUEZADA + VOX-DIARY).** The weights system is on main; no voice is fitted; all 8 donor clips are MISSING. Needs his decision (donor clips + who records). The AI voice must NOT sound British.
4. **G4 — Make satsuei a REQUIRED stage in every cut.** Natron is proven on 000B v1 and rendering 000B v2 now, but it is not a required stage — cuts are still assembled and shown without compositing, and an uncomposited cut caps at V2. Process, not a tool. Close now.
5. **G5 — Merge the staged docs into main.** Photosensitivity checker, flow diagnosis, Harmony cutout method, scene-builder skills — all staged, none on main. A law that lives on a branch is not a law. Needs his word (merge approval).

**The full gap list is 18 items (GAPS.md): 10 close now with no owner decision, 8 need him.** The 10 that close now: Tahoma2D, Rhubarb, satsuei as a required stage, CONSOLIDATED-PIPELINE.md, 3D previs → draw-over, bank system, expression range per personality, leitmotif map + temp-score + cue sheet, split-cour gate, Krita. The 8 that need him: donor clips, merge approvals, Adobe ID for Mixamo, what calling Ara costs, accept an unprotected quick link or wait, one Prisma export from his phone, bare-body route, Spitfire sign-in + Windows/Mac machine.

---

## DELIVERABLES

All in the workdir `~/workspace/_show-bible-v456-20261112/`, staged to branch `docs/show-bible-v456` (no merge, no PR):

- `BIBLE.md` — the updated show Bible (487 lines main + appendix, 579 lines total)
- `BIBLE-APPENDIX.md` — the appendix source (V4/V5/V6 show standard + new canon)
- `universe-language.md` — all 12 universe languages
- `AUDIT.md` — the full inventory (what we have wired/available, what works, what it's for)
- `GAPS.md` — the prioritized gap list (18 items, free route for each)
- `REPORT.md` — this file
- `CHECKPOINT.md` — the lane checkpoint

## SOURCES READ (recorded per the brief)

- `origin/main` @ 74e92a51 — `docs/BIBLE.md` (487 lines, read in full), `docs/CAST.md` (read in full), `docs/production/` (30 files listed, SFX + voice-weights + effects wiring verified on main), `tools/sfx/` (6 modules verified on main), `production/agent-studio/voices/weights_registry.json` (verified on main).
- `~/memory/2026-11-12.md` — today's full log (read in full; all new canon taken from it).
- `~/workspace/_v4v5-movement-research-20261112/REPORT.md` (43,151 B, read in full).
- `~/workspace/_anime-studio-stack-20261112/` — `docs/production/STUDIO-STACK.md` (read in full) + `satsuei/tools/README.md` (read in full).
- `~/workspace/_v5v6-production-study-20261112/REPORT.md` (28,781 B, read in full).
- `~/workspace/_anime-longevity-research-20261112/REPORT.md` (38,302 B, 36 sources, read in full).
- `~/workspace/_flow-diagnosis-20261112/` — `docs/production/FLOW-DIAGNOSIS.md` (17,207 B).
- Web (live, 2026-11-12): Tahoma2D — https://tahoma2d.org/download/ , https://github.com/tahoma2d/tahoma2d/releases/latest , https://www.femaleswitch.com/directories/tpost/open-source-krita-alternatives?amp=true ; Rhubarb Lip Sync — https://github.com/DanielSWolf/rhubarb-lip-sync , https://percify.io/blog/5-free-tools-for-perfect-character-lip-syncing-animation-in-2026 ; Mixamo — https://www.mixamo.com , https://www.animeplanet.co.uk/what-is-mixamo/ , https://mocaponline.com/blogs/mocap-news/free-motion-capture-animations-guide
- Live verification (2026-11-12 21:46 CT): live-view servers RUNNING (Xvnc 4401, websockify 4402, ttyd 4403, all LISTENING); 000B v2 satsuei render running (v2A f136/380, elapsed 24:04, ~90 min left for both versions); local `main` ref STALE (c2572e4) vs `origin/main` (74e92a51).
