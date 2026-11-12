# UZUMAKI — LESSONS APPLIED TO DREAM GIRL

Owner direction, 2026-11-12: Uzumaki did a lot of things really good but had no
upkeep system. With a system like ours — people using their skills with AI on
top — they could have made a five-times-better show for five times as long.
This doc takes ALL of Uzumaki's successes and ALL of its failures and maps
each one to our system: what we already do, what we do with a named mechanism,
and where the gap still is.

Evidence base: `~/workspace/_anime-longevity-research-20261112/REPORT.md`
(the Uzumaki section is §1, long-runners §2, Janemba §3, decay §4, expectation
trap §5 — every Uzumaki claim below cites its section). Production study:
`~/workspace/_v5v6-production-study-20261112/REPORT.md` (12 pull-ins §3,
Proof Ladder §6). All repo paths below are checked against main at
`f16e32d1` unless marked as living on an unmerged branch.

Rule for this doc: every row names a real mechanism that exists, or a named
GAP with the next concrete step. Nothing is filled with filler. If a
mechanism is not on main yet, it says so.

## STATUS SNAPSHOT (2026-11-12, honest)

What is already on main: `docs/BIBLE.md` + `docs/CAST.md` (canon law),
`docs/production/SFX-LIBRARY.md`, `docs/production/EFFECTS-WIRING-MAP.md`,
`docs/production/SFX-POWERS-GUIDE.md`, `docs/production/BLENDER-SFX-STACK.md`
(SFX tools, PR #82 merged), `docs/production/ANIME-FPS-AND-CONSISTENCY.md`
v1.1, `docs/production/OPENART-PIPELINE.md`. Quality loop cron (every 30
minutes, auto-redo, max 2 rounds) and lane watchdog cron (every 5 minutes,
auto-respawn from checkpoints) are both live and verified.

What is NOT on main yet (the two biggest method gaps): 
`docs/production/CONSOLIDATED-PIPELINE.md` lives only on the unmerged branch
`industry-pullin` (PR #83), and `docs/production/HARMONY-CUTOUT-METHOD.md`
lives only on the unmerged branch `method/harmony-cutout`. Both are written.
Neither is merged. That is the first fix in Section B.

Where we stand on the Proof Ladder (V5/V6 study §6): Rung 1 in progress
(Boochie sword v2-fix: body 42+ drawings per second AND faces held), Rung 3
partially in progress, Rung 4 in progress not proved, Rung 7 partially done,
Rung 8 not started, Rungs 2/5/6/9/10/11 not started. Nothing above Rung 1 is
proved. The ladder climbs in order, no skipping.

---

## SECTION A — SUCCESSES TO ADOPT

### A1. The motion-capture-to-3D-to-traced-2D method (longevity §1)
**What they did:** Episode 1 was built by putting actors in motion-capture
suits, mapping the whole series in 3D first, then redrawing it in 2D frame by
frame. Director Nagahama's idea was that this was the only way to tackle
Junji Ito's line work, which is incredibly detailed. The result was "the
manga moving" — frames lifted from the manga, hatching lines moving with the
characters, characters swaying with the wind.
**How we adopt it:** Our version of the same three layers is 3D previs
first, then draw-over. The camera-mapped room lane builds the setting as a
real 3D place and moves a virtual camera through it; the Quezada 3D rig lane
builds the character in Blender and poses it; the Harmony cutout method
traces 2D pieces over the real reference and places them on the overlay.
That is the trace-over step, done with our tools instead of a mocap stage.
**Where it lives:** room lane (`~/workspace/_tammy-room-cameramap-20261112/`),
Quezada rig lane (`~/workspace/_quezada-rig-blender-20261112/`),
`docs/production/HARMONY-CUTOUT-METHOD.md` (branch `method/harmony-cutout`,
not on main yet — see B2).
**GAP:** We have no motion-capture source. No mocap suits, no mocap library,
no mocap-to-Blender pipeline. Our substitute is posing the Blender rig by
hand and tracing over video reference. Next step: verify the mocap-render
lane's state and decide whether a free mocap source (video-to-pose) gets
wired in, or whether hand-posed rigs stay the method. Do not claim we do
mocap until that is decided and built.

### A2. Black-and-white manga as the visual language (longevity §1)
**What they did:** The whole show was black and white. The choice came from
DeMarco and Nagahama, suggested by Flying Lotus, and it preserved the
manga's atmosphere. The B&W was not a budget cut — it was the identity.
**How we adopt it:** Our intro already runs this language: black-and-white
manga drawings over moving pink backgrounds, pulling into full color.
`docs/BIBLE.md` names it the primary language (Diary) with Junji Ito detail
mixed in. The selective-color scenes are the same idea pushed further:
everything pink or B&W, the character in full canon color — or the character
in B&W and the background in full color.
**Where it lives:** `docs/BIBLE.md` (primary language, Diary), cuts
000A–000F, and the selective-color rule recorded in the show canon. Adopted
and in production. The Jujutsu Kaisen S3 load-management finding (V5/V6
study §2.7) says the same thing from the other side: lighting and color
carry atmosphere instead of raw drawing count, which is how a small team
sustains the look without burning out.

### A3. Full detail, held to the source (longevity §1)
**What they did:** Ito's line work was reproduced at full detail — the
hatching, the spirals, the texture. Episode 1 was praised because the
detail survived the move from page to screen.
**How we adopt it:** Junji Ito detail is our dark pole by canon
(`docs/BIBLE.md`). The production method that holds detail is the
reference-locked method: approved portraits and sheets are the only source
of a face and skin — never prompt-generation from a description, which
invents a face near the real one instead of starting from it. MediaPipe
Face Mesh measurement runs on real photos only (the Quezada rig S01
measurements: eye span, eye width, nose length, mouth width as ratios of
the real face), and the drawings are gated against those numbers.
**Where it lives:** likeness-lock rules in `docs/BIBLE.md`, the Tammy settei
face as the likeness language, the Quezada rig S01 measurement file in
`~/workspace/_quezada-rig-blender-20261112/`. Adopted. The hard part is
holding that detail at speed — that is what the grid method and the face
holds are for (see C).

### A4. The anticipation engine — five years of episode-1 footage (longevity §5)
**What they did:** For five years, the only Uzumaki footage in the world
was episode 1 material: teasers, a first-look clip, critics' screeners.
That built enormous anticipation. Everybody wanted the show.
**How we adopt it:** We build anticipation the same way, but at the tier we
can SUSTAIN. The rule is written in the V5/V6 study (§5, rule 6): do not set
a V5 expectation with a pilot we cannot repeat. The Opening is graded as a
SET, not cut by cut — the weakest cut sets the audience's expectation for
the whole show. Better a consistent V3 everywhere than a V5 pilot and V2
episodes. Show the pilot at the tier the pipeline can hold across the
season, and let the V6 peaks (the Turnaround, the guardian awakening) be the
surprises, not the baseline.
**Where it lives:** Proof Ladder §6 in the V5/V6 study, the V-tier grading
rules (owner orders 15:31/15:33 CT Nov 12). Adopted as a rule.
**GAP:** The Opening has not yet been graded as a set. Cuts 000A v5, 000B v1,
000C v3, 000D v1 are graded individually. Next step: once the v2-fixed
sword cut and the Quezada douga land, grade the whole Opening as one set
against the ladder and record the weakest cut.

### A5. The episode-4 recovery — the original crew came back (longevity §1)
**What they did:** Episode 4 went back to the episode 1 crew (studio
Fugaku, three episode directors) and visibly improved. The recovery was
possible because the crew and the method still existed to return to.
**How we adopt it:** Our recovery is built into the system instead of
happening after the fact. Two crons do it: the lane watchdog (every 5
minutes) respawns a killed or interrupted lane from its checkpoint, and the
quality loop (every 30 minutes) grades every completed lane's deliverable
against the ceiling, names its honest tier and weakest phase, and spawns an
improvement lane (max 2 rounds) when short work is not owner-approved. A
lane dying or a cut dropping is a routine event the system absorbs, not a
crisis that needs the owner to notice it.
**Where it lives:** `~/workspace/cron.d/minutely/dreamgirl-lane-watchdog__interval@5m.md`
and `~/workspace/cron.d/minutely/dreamgirl-quality-loop__interval@30m.md`,
both enabled and verified. The quality loop's run logs live in
`~/workspace/agent-ops/dreamgirl-quality-loop/`. Adopted and running.

### A6. The producer chose to finish, warts and all, over abandoning (longevity §1)
**What they did:** Executive producer Jason DeMarco's options were (A) air
nothing and call it a loss, (B) air only episode 1 and leave it incomplete,
or (C) run all four, warts and all. He chose C, "out of respect for the
hard work." The show exists because someone refused to abandon it.
**How we adopt it:** THE STAND is the same refusal, written as our term:
money first, one ordered change is one change, never claim a fix without
own-eyes comparison. And the tier rule that goes with it: a finished cut at
its honest tier ships; a cut is never presented above its tier. The sword
v3 is V2 and is labeled V2. The Quezada douga v1 is V2 and is labeled V2.
Work that is short gets redone by the loop; work that is approved is locked.
Nothing is abandoned and nothing is dressed up.
**Where it lives:** THE STAND (owner term, 2026-11-10), the V-tier rules,
the quality loop. Adopted.

### A7. The score carried the atmosphere (longevity §1)
**What they did:** Colin Stetson scored the show. The music was part of why
episode 1 felt the way it did — atmosphere is not only drawings.
**How we adopt it:** The leitmotif + spotting pull-in (V5/V6 study §3,
pull-in #5): one theme per character and place, introduced quietly,
compounding across episodes; a cue sheet that decides exactly where music
starts and stops. Sound-synced timing is Proof Ladder Rung 8, and it is the
reason Rung 8 exists — a cut is not V3 until its sound lands on its beats.
**GAP:** No temp score exists yet, no cue sheet exists yet, no character
theme is written yet. Next step: Tammy's theme first in MuseScore (free
BBCSO Discover), then temp-score 000A + 000B, then a cue sheet. The music
research is done (`~/workspace/_music-sound-production-20261112/REPORT.md`);
the writing is not.

### A8. Reinvention as events — the long-runners' trick (longevity §2)
**What they did:** Dragon Ball survived a ten-year gap with no new show
(1997–2008) on games, reruns, and word of mouth, then reinvented itself
with Super, Broly, and Super Hero. Movies are the V6 spectacle events that
re-energize a V5 franchise. One Piece expands its world with every island;
its core never changes.
**How we adopt it:** Two mechanisms. First, event pieces as V6 moments
(V5/V6 study §3, pull-in #11): one event-level cut per Dream Girl part —
the Turnaround V2 and the guardian V2 — treated as events, not regular
cuts. Second, the game carries the world between releases (pull-in #12):
Concrete Dragon is our Budokai — the game keeps the universe alive while
the show is in production, and the shows and the game feed each other.
**Where it lives:** the Turnaround as a returning universe language and the
guardian demos are in production; the DBZ lesson is recorded in the V5/V6
study §2.4.
**GAP:** The event pieces are not yet gated as events (Turnaround V2 and
guardian V2 are both in progress, neither proved). The Concrete Dragon ↔
Dream Girl cross-feed is named but not built. Next step: gate the
Turnaround V2 and guardian V2 first, then write the cross-feed as a real
plan, not a line.

---

## SECTION B — FAILURES → OUR COUNTERMEASURE

### B1. Pipeline loss when the director and studio swapped (longevity §1, §4.1)
**The failure:** Episode 1's method lived in one director and one studio.
When Nagahama and Fugaku left after episode 1, the method left with them.
Episodes 2–3 had a different director, a different studio, and no pipeline.
**The exact mechanism:** the method was in people's heads, not on paper.
There was no written pipeline a new team could pick up, so the replacement
team fell back to stills.
**Our countermeasure:** the checkpoint-and-save law. Every lane writes a
CHECKPOINT.md first and updates it after every step — what is done, every
artifact's path and size, results and numbers computed, and the exact next
step. Payloads push to the branch incrementally as each piece completes, so
the work lives in the repo, not in a lane's memory. A successor lane's first
act is reading the checkpoint and continuing from the exact next step —
resume, never restart. A person leaving costs nothing, because the method
and the state are both on disk.
**Where it lives:** the checkpoint law (owner law 2026-11-09), every lane
workdir under `~/workspace/_*-20261112/`, the branch-per-lane staging rule.
Adopted and enforced.
**GAP inside the countermeasure:** the written pipeline itself is not on
main. `docs/production/CONSOLIDATED-PIPELINE.md` (the master index: Disney
12 principles mapped, mixed shooting, satsuei named as the biggest missing
stage) sits on the unmerged branch `industry-pullin` (PR #83), and
`docs/production/HARMONY-CUTOUT-METHOD.md` sits on the unmerged branch
`method/harmony-cutout`. A new team joining today would not find either
file on main. Next step: merge PR #83 and the Harmony method branch to main.
That is the single most Uzumaki-proofing merge we can do.

### B2. No shared method across nine studios and 24 directors (longevity §1)
**The failure:** Episode 2 had 24 animation directors leading nine different
studios. With no shared method, that is 24 different shows in one episode.
Nothing looked consistent.
**The exact mechanism:** no model sheet discipline, no single pipeline, no
one checking consistency. Every studio drew its own version.
**Our countermeasure:** one method per medium, one frame map per cut, one
gate. 2D runs the Harmony cutout method (clean T-pose base, Grease Pencil
overlay first, pieces placed into the overlay, hierarchy and pivots, draw
order explicit, assembly check). 3D runs the Blender rig standard (topology
bar: density, pro edge flow, smooth surfaces, correct proportions against
MediaPipe numbers). Every cut has a frame map as the single source of truth,
and the gate is a written checklist — frame map plus rejection list plus
own-eyes zoomed reads — not a feeling. That checklist is the formal sakkan
check (V5/V6 study §3, pull-in #10), and the parent gate is the sakkan.
**Where it lives:** Harmony method on branch `method/harmony-cutout`;
frame maps for 000A/000B/000C/000D exist; the gate checklist is used on the
sword v2-fix and the Quezada fix lanes.
**GAP:** The Harmony method doc is not on main (see B1). The frame maps for
000A and 000B are staged on branches, not on main. Next step: same merges
as B1, plus stage the frame maps to main.

### B3. Nobody to stop episode 2 (longevity §4, §5)
**The failure:** There was no gate between episodes. The drop aired. The
audience found it, not the production.
**The exact mechanism:** no one graded the work against a bar before it
shipped, and no one had the power to send it back.
**Our countermeasure:** the quality loop (every 30 minutes) grades every
completed lane's deliverable own-eyes against the ceiling, assigns its
honest V-tier, names its weakest phase, and spawns an improvement lane when
short work is not owner-approved — max 2 rounds, then it stops and reports
the item stuck. It never auto-redoes owner-approved work. The V-tier rules
(owner orders 15:31/15:33 CT Nov 12) say a segment's tier is only as high
as its weakest phase, and V1/V2 are never presented as show work.
**Where it lives:** the quality-loop cron (verified, enabled) and its run
logs in `~/workspace/agent-ops/dreamgirl-quality-loop/`. Run 1 (15:52 CT)
graded the sword v3 at honest V2 and correctly spawned no duplicate, because
the v2-fix lane was already the redo. Adopted and running.
**GAP:** The loop grades what lanes finish. It cannot grade what never gets
built. The animatic (Proof Ladder Rung 7) and the satsuei pass (Rung 8)
have no lane at all right now, so there is nothing for the loop to catch.
Next step: spawn the animatic lane and the satsuei test lane (see B7).

### B4. Compression — five chapters crammed into one episode (longevity §1, §4.3)
**The failure:** The manga is about 20 chapters and 600–700 pages. The
anime had about 100 minutes total. Episode 2 crammed five chapters
(snails, jack-in-the-box, mosquito, umbilical cord) into one episode.
Storylines happened all at once instead of consecutively. The report's line:
that compression alone would have hurt it even with good animation.
**The exact mechanism:** when you cram, pacing dies first, then emotional
payoffs (they need time to earn), then the audience stops caring. Tokyo
Ghoul did the same thing: 179 chapters of :re into 24 episodes (longevity
§2).
**Our countermeasure:** split-cour gating plus honest drawing counts.
EP1 is already three parts, and each part is treated as a cour: finish and
gate Part 1 fully before Part 2 starts, and the break between parts is
production time for the next part's layouts, not dead time. The konte
drawing counts are the plan — 842 drawings for the whole Opening (000A 176,
000B 220, 000C 210, 000D 84, 000E 120, 000F 32) — and the rule is that if the
story does not fit the runtime, the runtime grows; the story does not
shrink.
**Where it lives:** V5/V6 study §3 pull-in #3 (split-cour), the e-konte in
the repo (`episodes/ep01/storyboard-e-konte-v1.md` on main), the Opening
drawing counts.
**GAP:** Part 1 is not yet fully gated, so the cour gate has not been run
once. The animatic is owed (Rung 7 partial). Next step: finish and gate
Part 1 as a set (see A4), then start Part 2.

### B5. The expectation trap — episode-1-only screeners (longevity §5)
**The failure:** Critics only received episode 1 screeners before the
premiere. For five years the only Uzumaki footage in the world was episode
1 material. The audience's expectation WAS episode 1, because episode 1 was
all that existed. When episode 2 aired, the drop was not just a quality
change — it was a broken promise the marketing had spent five years making.
**The exact mechanism:** a heroic pilot sets a bar the season cannot hold,
and the audience punishes the drop more than they would punish a consistent
lower tier.
**Our countermeasure:** the Proof Ladder rule (V5/V6 study §5, rule 6 and
§6): do not set a V5 expectation with a pilot we cannot repeat; grade the
Opening as a set; the weakest cut sets the expectation. Plus honest tier
labeling on every deliverable: the sword v3 is V2, the Quezada douga v1 is
V2, and both are labeled V2 with their only uses (intro/transition/
surrounding) named. Nothing is presented above its tier.
**Where it lives:** the V-tier rules and the ladder in the V5/V6 study §6.
Adopted as rules.
**GAP:** Same as A4 — the Opening has not been graded as a set yet, so the
rule has not been exercised once. Next step: the Opening set-grade.

### B6. The method was too expensive to sustain (longevity §1, §5)
**The failure:** The episode 1 method needed "twice as much staff as we
normally use" (Nagahama, June 2021) and was "certainly not efficient"
(Anime Feminist). There was no cheaper version of it. The team could do it
once, heroically, with double staff and five years. They could not do it
four times. The choice was never "episode 1 quality for the whole show" —
it was "episode 1 quality once, or a different method for the rest."
**The exact mechanism:** a heroic method with no cheap version and no reuse.
Every frame cost the heroic price.
**Our countermeasure:** the bank system (Tezuka, Astro Boy, 1963 — longevity
§5). Build the expensive parts once, reuse them forever, and design the
cheap parts to be cheap. A weekly episode needs 3,000–5,000 drawings;
Sailor Moon's 18-second transformation was reused 40–50 times, up to 25%
of an episode's footage, and the audience experiences it as ritual, not
laziness. Limited animation as a system: holds, shooting on twos and
threes, camera moves across still drawings, mixed shooting (face slow and
locked per beat, body fast on ones). The tier is not "everything on ones."
The tier is "ones where it counts, holds where it doesn't."
**Where it lives:** `docs/production/ANIME-FPS-AND-CONSISTENCY.md` v1.1 on
main (ones/twos/threes, Tezuka history, the working pipeline), the sword
v2-fix gate (body on ones at 42+ drawings per second AND faces held per the
researched numbers — both at once, never one or the other).
**GAP:** The bank-vs-new ratio per cut is not set. Sailor Moon ran about
25% bank; our Opening has no target ratio, so the schedule is not honest
about what has to be drawn fresh. Next step: set the ratio per cut in the
frame maps (starting with the Opening cuts) and record it in the doc.

### B7. No bank, no reuse, no compositing stage (longevity §5, §4)
**The failure:** Uzumaki had no bank to fall back on when the pipeline
died, and no cheap version of its method. Every episode had to be built
from scratch at the heroic price.
**The exact mechanism:** expensive parts were never banked, so the cost
never amortized. And the post-production stage that unifies a frame —
compositing — was never the thing that carried the show.
**Our countermeasure:** the bank, named explicitly. Base bodies + clothing
pieces are the model sheet + the bank (build the bare body once, correctly;
every outfit is a swappable layer instead of a redraw). The Harmony cutout
rigs are the puppet bank (build once, pose forever). The camera-mapped room
is the background bank (one room, mapped once, shot from any angle). The
Turnaround, the guardian awakening, the diary draw-on, the logo swirl, and
the buckle pop are the named bank cuts — build them once at V5, reuse them
as the ritual sequences the audience anticipates. The SFX tools are the
effects bank: `tools/sfx/` on main (stand_aura, anime_fx, comp_glow,
fx_particles, grades, sfx_gen — adapted from Cape Jones, CPU-only), wired
in `docs/production/EFFECTS-WIRING-MAP.md` (9 wired, 5 proposed).
**Where it lives:** the bank cuts are named in the longevity report §5 and
in this doc; the SFX tools are on main (PR #82 merged); the base-body
coordinator lane is running (inventory first); the room lane is running.
**GAP (the big one):** the satsuei/compositing stage does not exist yet.
Our cuts are assembled, not composited — that caps the tier by definition,
because a segment's tier is only as high as its weakest phase and post is
V1. The ufotable finding (V5/V6 study §2.8) is that satsuei is the core:
2D cels + 3D camera + particles + color curves into one frame, with color
bounce landing on skin, hair, and clothes. Next step: the satsuei pass on
000B v1 in Natron (V5/V6 study §3, pull-in #1) — the first test, already
planned, not yet run. Until it runs, V3 is unreachable by definition.
**GAP (second):** the proposed effects are still proposed. The wiring map
lists belt-buckle-pop, transformation-flash, line-boil, and diary-page as
PROPOSED, not built. Next step: build them in the order the cuts need
them, starting with the buckle pop for the Janae vignette.

### B8. No canon and upkeep system — the Tokyo Ghoul half of the lesson (longevity §2, §4.2)
**The failure:** Tokyo Ghoul S2 (Root A) told an original story instead of
adapting the manga's arc, with the creator's blessing. That broke continuity.
Then :re was written to continue from the manga's ending, not Root A's, and
179 chapters were crammed into 24 episodes. One original-story decision
broke everything after it. The audience can feel a broken canon even when
they cannot name it.
**The exact mechanism:** no canon law, no one guarding it, and a single
divergence compounding across seasons.
**Our countermeasure:** `docs/BIBLE.md` + `docs/CAST.md` as canon law, on
main. Every lane reads canon first; the owner is the canon anchor; a lane
that contradicts canon stops and flags it instead of improvising. Likeness
locks + sheet of record per character are our version of "the core never
changes" — Tammy's V4 sheet (v1 eyes, v2 nose and lips, v3 body as the
official body), Quezada's likeness lock (septum ring always, full neck
tattoo never bare, dreads over the eyes, never invent hand lettering),
Janae's profile d45 as the #1 likeness of record. If a drawing breaks the
lock, it is not a new design, it is a defect. And the FMA rule (V5/V6 study
§3, pull-in #7): write the ending FIRST, and write the powers as a closed
rule system with a cost.
**Where it lives:** `docs/BIBLE.md` and `docs/CAST.md` on main; the
likeness locks in the BIBLE and in the cast sheets.
**GAP (two):** the ending is not written yet, and the shugorei cost is not
written yet. FMA stays fresh because the ending was written first and
equivalent exchange is a closed rule with a cost. Our shugorei have the
structure (Nigi = protector, Ara = rage — ichirei shikon) but no written
iron law and no cost for calling Ara. Next step: write EP1's ending and the
shugorei cost (what calling Ara costs Quezada) into `docs/BIBLE.md`.
**GAP (second):** the guardian rename sweep is still owed. The SFX docs on
main still say "Stand" — `docs/production/SFX-LIBRARY.md` lists
`SFX-STAND-AWAKE-01` and the POWER class as "Stand hum." The canon names
are shugorei, Nigi-mitama, Ara-mitama, shikigami (owner order 11:55 CT Nov
12). Next step: sweep BIBLE.md, CAST.md, the SFX docs, and the konte/frame
maps from "Stand" to the canon names.

---

## SECTION C — THE AI MULTIPLIER: HOW SKILLS + AI CHANGE THE MATH

The owner's core point: Uzumaki's episode 1 method needed twice the normal
staff and five years for one episode. Our system is people using their
skills with AI on top. That changes the math in five concrete ways — each
one a named mechanism, not a slogan.

### C1. The generator becomes an inbetweener that cannot drift from the sheet
The grid method: one image of 12 drawings per beat, conditioned on the
official sheet (likeness-only), cropped into cells — crop only, no
re-generation. The generator does the volume (the inbetween drawings), and
the sheet lock does the consistency. A drawing that breaks the likeness
lock is a defect, not a new design, and the gate catches it frame by frame.
That is the 3,000–5,000-drawings-per-episode problem answered with the bank
system's own logic: the expensive drawings (keys, hero cells) are made once
at full care; the volume drawings are generated under the lock.
**Where it lives:** the grid method in the sword checkpoint
(`~/workspace/_boochie-sword-scene-20261112/CHECKPOINT.md`), the pipeline
in `docs/production/ANIME-FPS-AND-CONSISTENCY.md` v1.1 (built-in gen →
grids → split cells → own-eyes gate → couple-at-a-time delivery → frame
map).

### C2. Reference-locked generation replaces prompt invention
The Tammy lesson: prompt-generation from a description is rejected for her
face — it invents a face near hers instead of starting from hers. Her
likeness is built from her real photos (photo-reference drawing locked into
a settei), and MediaPipe Face Mesh measurement runs on real photos only
(anime faces are not detected — tested 0/3). The model is never its own
reference; approved portraits and sheets are the only source. That is what
"the model never drifts" means in practice: the reference is fixed, the
measurement is numeric, and the gate is own-eyes against the approved
portrait.
**Where it lives:** the likeness method in `docs/BIBLE.md`, the Quezada rig
S01 measurements, the Harmony overlay rule (overlay first, pieces placed
into it).

### C3. The loop and the watchdog are the upkeep Uzumaki never had
Uzumaki's collapse was a person leaving and nobody noticing until the
episode aired. Our system notices in minutes. The lane watchdog (every 5
minutes) respawns an interrupted or failed lane from its checkpoint. The
quality loop (every 30 minutes) grades completed work own-eyes, names the
honest tier and the weakest phase, and auto-redoes short work (max 2 rounds,
never approved work). The checkpoint law means the state survives the lane.
Together they are the upkeep system: the pipeline repairs itself while the
owner sleeps, and the owner only sees work that passed a gate or a report
that says it is stuck.
**Where it lives:** the two crons (verified, enabled), the run logs in
`~/workspace/agent-ops/dreamgirl-quality-loop/`, the checkpoint law.

### C4. Route-switching: the pipeline does not wait for one provider
When a route dies — Kaggle GPU quota exhausted, HF ZeroGPU quota exhausted,
Lightning AI in outage, Gemini image generation blocked on quota — the lane
switches to the next working option in the same run instead of reporting the
outage and waiting. A route earns a "blocked" note only after one real
attempt with the actual error recorded; then the next route starts
immediately. That is the route-switching law (owner order 2026-11-11).
Uzumaki had one pipeline and no fallback. We have a roster, and the roster
is the fallback.
**Where it lives:** the route-switching law; the free-stack roster (built-in
generator, Gemini, AI Horde, OpenArt — CLI verified, sign-in pending —,
Leonardo free tier as the next route to wire in).
**Honest limit:** the generator is refusal-walled for bare-body and
close-up work, which blocks the Valerie base-body route and the spicy
rebuild (0/12). The route-switch does not fix a refusal wall; it only
switches providers. That limit is recorded, not hidden.

### C5. The math: why this is five times, not a little better
Uzumaki's episode 1 cost twice the staff and five years for one episode,
because every frame cost the heroic price and nothing was reused. Our
system attacks all three costs at once. The bank amortizes the heroic work:
a transformation, a rig, a room, an effect is built once at full care and
reused 40–50 times. Limited animation makes the cheap parts cheap: holds,
twos, threes, mixed shooting — ones only where it counts. And the generator
fills the volume under the sheet lock, so the inbetween count stops being
the bottleneck. What is left that only a person can do is the judgment:
the keys, the acting, the gate, the canon. The loop and the watchdog do the
upkeep. That is how a small team holds a tier across a season instead of
holding it for one episode: the heroic work is banked, the volume work is
generated, the drops are caught before they air, and the method survives
any one person leaving.
**Honest limit:** none of this replaces the sakkan. The owner is the judge;
nothing is proved until he sees it. AI does not approve a cut, the loop
does not approve a cut, and a lane's claim does not approve a cut. The
system keeps the pipeline alive. He decides whether it is good.

---

## NEXT STEPS (in order — each names its owner)

1. **Merge PR #83 and the Harmony method branch to main.** The written
   pipeline must be findable on main. That is the single most
   Uzumaki-proofing merge. (Owner call — both are staged, unmerged.)
2. **Run the satsuei pass on 000B v1 in Natron.** Pull-in #1. Until it
   runs, V3 is unreachable by definition. First test, already planned.
3. **Write EP1's ending and the shugorei cost into `docs/BIBLE.md`.**
   Pull-in #7. The closed rule system with a cost.
4. **Run the guardian rename sweep.** "Stand" → shugorei / Nigi-mitama /
   Ara-mitama / shikigami, in BIBLE.md, CAST.md, the SFX docs, and the
   konte/frame maps.
5. **Set the bank-vs-new ratio per cut in the frame maps**, starting with
   the Opening cuts. The schedule has to be honest about what is drawn
   fresh.
6. **Grade the Opening as a set** once the v2-fixed sword cut and the
   Quezada douga land. The weakest cut sets the expectation.
7. **Build the proposed effects in the order the cuts need them**
   (buckle pop first, for the Janae vignette), and stage FRAME-MAP-000A /
   FRAME-MAP-000B to main.
8. **Tammy's theme first** (MuseScore, BBCSO Discover), then temp-score
   000A + 000B, then a cue sheet. Sound is Rung 8 and it is not started.
9. **Gate Part 1 fully before Part 2 starts.** The split-cour gate has not
   been run once. The animatic is the missing piece of Rung 7 — spawn the
   animatic lane.

## SOURCES

- Longevity + Janemba report:
  `~/workspace/_anime-longevity-research-20261112/REPORT.md` (§1 Uzumaki,
  §2 long-runners, §3 Janemba, §4 decay, §5 expectation trap).
- V5/V6 production study:
  `~/workspace/_v5v6-production-study-20261112/REPORT.md` (§2 show studies,
  §3 pull-ins, §6 Proof Ladder).
- Repo (main `f16e32d1` unless noted): `docs/BIBLE.md`, `docs/CAST.md`,
  `docs/production/ANIME-FPS-AND-CONSISTENCY.md` v1.1,
  `docs/production/SFX-LIBRARY.md`, `docs/production/EFFECTS-WIRING-MAP.md`,
  `docs/production/SFX-POWERS-GUIDE.md`, `docs/production/BLENDER-SFX-STACK.md`,
  `docs/production/OPENART-PIPELINE.md`. On unmerged branches:
  `docs/production/CONSOLIDATED-PIPELINE.md` (`industry-pullin`, PR #83),
  `docs/production/HARMONY-CUTOUT-METHOD.md` (`method/harmony-cutout`).
- Lanes: sword checkpoint
  (`~/workspace/_boochie-sword-scene-20261112/CHECKPOINT.md` — grid method,
  42 dps floor, face-hold numbers), Quezada rig
  (`~/workspace/_quezada-rig-blender-20261112/` — S01 MediaPipe
  measurements), Quezada puppet fix
  (`~/workspace/_guys-rigs-recut-20261111/CHECKPOINT.md` — Harmony T-pose
  v2, overlay-first method).
- Crons (verified on disk): `dreamgirl-quality-loop` (30m),
  `dreamgirl-lane-watchdog` (5m).
