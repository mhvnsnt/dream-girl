# Shorts Study #9 — 3D Model Topology 1 | Short Hair (Kensyouen_Y)

Owner order 2026-11-16: "Use this too" — https://youtube.com/shorts/QjwhdX6AHnU
Branch: `study/shorts-20261114` — NO MERGE. 9th video in the Shorts study (8 + S3ZGQ related + this one).
Status: **STUDY ONLY — HELD 3D PLAN.** The 3D pause (owner 2026-11-14) stands: no Blender runs, no execution, no renders. The application below is a written plan (Plan F in `docs/study/plans-3d-held.md`).

## The video

- **Title:** 3D Model Topology 1 | Short Hair #anime #blender
- **Creator:** (ｲﾄｳ / Ito) — Kensyouen_Y (@kensyouen_Y), the same creator as the 2AM RE method, the face rigs, and the S3ZGQ face-base video. A re-edited version of a video first posted on Twitter/X.
- **Length:** 57s. **Views:** 3,254,587.
- **Method (binding, same as the study):** downloaded with yt-dlp, 29 frames extracted (1 per 2s), audio transcribed with faster-whisper (local), frames opened own-eyes. What is written here is what was SEEN in the frames.
- **Audio:** music only — NO narration. faster-whisper found one segment (0–14.3s) that is hallucinated lyrics over the music ("please join us for the fun music playing in the background..."), not real speech. The transcript is legitimately empty, like the Rize timelapse (video 3).
- **On-screen text:** none observed in any of the 29 frames. Pure visual timelapse.
- **Workdir files (local, this lane):** video `work/videos/QjwhdX6AHnU.webm` (16,548,436 B, sha256 edfa2595bf45233d577061528dfea3ae23c7d4d3f152717c9c58172146647c7f), 29 frames `work/frames/QjwhdX6AHnU/f001–f029.jpg`, contact sheet `work/frames/QjwhdX6AHnU-contact.jpg`, transcript `work/transcripts/QjwhdX6AHnU.txt` (1 hallucinated segment, music only).

## What happens, beat by beat

The video is a re-edit, so the beats jump between the cap build, the lock build, and the assembly rather than one straight build order. The finished model is a short anime bob with bangs on a pink-haired girl.

**The exploded view (0–4s, 40–48s).** The whole haircut floating apart around a grey head, every section a different color: purple = back mass, red = side locks, green = top/front cap, yellow = long back locks, orange = small crown pieces. The point of the shot: the hair is an ASSEMBLY of separate pieces by section, not one mesh. Each section is color-coded so you can read which piece belongs where.

**The cap — a flat plane bent over the head (4–20s).** It starts as a flat green plane: 4 columns × 7 rows of quads, with RED lines marking the loop cuts (3 vertical, 7 horizontal). Then the plane is bent over the head into a dome. Close-ups show the dome's grid: even square quads, horizontal rings running around the head, vertical loops running from the crown down. The loops follow the hair's fall direction — crown outward and down. This is the base the rest of the hair sits on.

**The bangs are cut INTO the cap, not added on (8–20s).** Vertical slits are cut into the front of the dome. The strands stay PART of the cap mesh — connected at the top, hanging down, tapering to points at the bottom. A single red line marks the next cut to make. The slits fan the front into separate strands that curl slightly outward. The bangs are the cap, cut — not separate meshes glued on.

**The lock — built from a box, not a plane (20–38s).** A single magenta lock is built on its own: it starts as a BOX — a rectangular column, 6 loop cuts along its length, open at the top. The box is shaped into a leaf/petal: ~3 columns × 8 rows of quads, folded down the middle into a V cross-section (a center ridge line runs the lock's full length), tapering to a sharp point with a little flick/curl at the tip. The box is the point: the lock has real thickness (front face + back face), so it reads as a solid strand from every angle, not a flat card. Side locks start even simpler — a thin 1-column ribbon strip, ~8 rows, curving into a J-hook at the tip.

**The assembly (30–48s).** The magenta back mass goes on the head, the thin pink side strips hang in front of the ears, the full side-swept magenta hair is shown from the side. Then the whole color-coded exploded view again — the sections slotting together over the head like shingles, each lock layered over the one beneath it.

**The finished bob (48–57s).** Grey wireframe back view, then grey clay side view, then the finished pink-haired girl from the front, posing. What the finished hair reads as: a smooth crown with clean horizontal loop rings; long vertical loops running down from the crown and fanning into individual locks; the bottom edge is NOT a straight cut — it is a ragged line of lock tips at different lengths, curling in and out; one small ahoge (cowlick) sticks out of the crown; the hair's silhouette is much bigger than the skull — real volume sitting OFF the head.

## Technique — the short-hair topology method, in plain words

1. **Cap first, from a plane.** A subdivided plane bent over the head. Even square quads, rings around the head, loops from the crown down. The cap is the foundation — it closes the silhouette so no scalp shows through.
2. **Bangs are cuts, not pieces.** Slit the front of the cap vertically; the strands stay connected at the top and taper to points. Red guide lines mark where the next cut goes.
3. **Locks are boxes, not planes.** Every lock starts as a subdivided box (6 loops along the length), shaped into a leaf, folded down the middle so it has a ridge and real thickness, tapered to a point with a flick at the tip. A flat plane would read as a card; the box reads as hair.
4. **Sections are color-coded and layered like shingles.** Back mass, side locks, top cap, crown pieces — each its own set of meshes, layered over each other, tips at different lengths. The ragged bottom edge is the point: locks end at different lengths and curl different ways, so the silhouette is soft, not a straight cut.
5. **Loops follow the fall.** Every loop on the cap and on every lock runs in the direction the hair falls — crown outward and down. No loop runs across the fall.
6. **Density is high but even.** The cap is a dense even quad grid; each lock is ~3 × 8 quads; the finished bob is MANY overlapping locks. Density comes from layering locks, not from subdividing one mesh finer.

## What it teaches / applies to Dream Girl

**Hair is locks, not a helmet.** This is the direct answer to our own known defect: the afro was rejected as a helmet (2026-11-10) and its refit is still owed. A helmet is one solid mass with a smooth surface; this video's hair is a cap + separate locks layered over it, with a ragged edge and real gaps between strands. Any hair rebuild on our characters follows this method — cap first, then locks from boxes, layered like shingles — never a single helmet mass.

**Who it applies to, in the cast:**
- **Terico — the short-hair character.** Short fade (CUT 103 record: "short fade"). He is the first target for this method when the pause lifts: a fade is short hair, and the cap + cut-in strands construction is exactly how a short cut is built — the cap closes the head, the strands are cut into it, no long locks needed.
- **Quezada's dreads.** Dreads are locks. Each dread is one box-built lock — longer, tapered, curled at the tip — the same construction as the video's magenta lock, just longer. The method gives the dreads real thickness instead of flat ribbons.
- **Tammy — what NOT to do.** Tammy's hair is a long fall, not a bob (the puppet v2 defect was literally "short bob vs her long fall"). The bob shape in this video is wrong for her — but the LOCK construction is right for her: her long hair is the same boxes, longer, layered the same way.
- **Valerie.** Long hair covering the eyes — the lock construction applies, long version.
- **Megami's bun.** The bun-placement lane is fighting a bun that floats too high with scalp showing underneath. The cap-first rule is the fix direction: the cap closes the head so no scalp shows, and the bun sits ON the cap, not on bare scalp.

**Against our 3D topology bar** (density + pro edge flow, smooth surfaces, correct proportions, clean silhouette): the video's method scores on every point — even quad density, loops following the fall (pro edge flow), a smooth crown (smooth surface), hair volume bigger than the skull (correct proportion — hair sits OFF the head), and a ragged lock-tip bottom edge (clean silhouette, soft not straight-cut).

**The 2D lesson, live now (no Blender needed):** drawn hair follows the same construction. Draw locks as overlapping leaf shapes with a center ridge line, layered like shingles, tips at different lengths curling different ways — never one solid helmet shape with a straight bottom edge. The ragged bottom edge and the shingle layering are the two things that make drawn hair read as hair. This plugs into 001R douga, panel-fill drawings, and character sheets (added to the wiring manifest as a live finding).

## Cross-video pattern

This is the same builder's third method in the study, and it rhymes with the other two: the S3ZGQ face-base starts from a plane and the RE method optimizes it; this video starts hair from a plane (the cap) and a box (the lock). The house rule across all three: start from a SIMPLE PRIMITIVE (plane / box), keep the loops even and following the form, and build the detail by cutting and layering — never by starting dense and never by sculpting a blob. "Topology 1" in the title says a series is coming; if a Topology 2 lands, it gets the same study.
