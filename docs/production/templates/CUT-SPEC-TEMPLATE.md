# CUT SPEC TEMPLATE — Dream Girl (per-cut shot spec)

**Status: TEMPLATE.** This file defines the per-cut spec format. It approves
nothing. A filled cut spec is a specification only — it is not an owner
approval, not a QC pass, and not a claim that the cut is finished.

**Format source:** Cape Jones `cape-jones-rig/clean-100-20261031/shots/shot-specs-30-20261031.{md,json}`
(format/method only — no Cape Jones canon, palette, characters, or music).
Cape Jones's own shot specs are SPECIFICATIONS ONLY, 0/30 shots approved;
Dream Girl's carry the same status. Pull the format, not the completion claim.

**Machine-readable companion:** `episodes/ep01/cut-specs.json` — one record
per cut, same fields as below. The JSON is the queryable record; this template
is the human-readable definition of every field.

---

## Standing rules (apply to every cut spec)

1. **Version-lock.** New dated files only. Never overwrite a version the owner
   has seen. Every rendered version gets a new filename; the spec names the
   exact version it describes.
2. **A spec must name every colour source or it must not render as final.**
   Every colour on screen traces to a named source: the diary-pink palette,
   the B&W manga ink/screentone, a character's canon colorway, a BG plate, or
   a named FX layer. An unnamed colour is a gap, not a grade.
3. **Never recolour base art.** Colour keys, selective-colour decisions, and
   grades are layers on top of clean art. The base drawing / rig render stays
   untouched; a colour decision that requires repainting the base is a new
   version, not a tweak.
4. **Scale is locked PER background.** Each BG plate carries its own scale
   lock; a scale that works on one plate does not transfer to another. The
   spec names the plate and its lock together.
5. **No still + pan shipped as motion.** A cut is real drawings / real rig
   motion per frame. A held drawing is a legal hold only when other layers
   still move (breath, shimmer, FX, camera) — and the hold is written in the
   spec, not discovered in the edit.
6. **Likeness locks hold in every colour treatment.** Selective colour changes
   palette only, never likeness. Skin tone is held as in the real photos /
   settei (never whitewashed); bodies are drawn thick and curvaceous as the
   real bodies (never slimmed). A colour pass that drifts likeness fails the
   spec.
7. **Movement gate.** Every frame must be a different pose/position (owner
   rule). No multi-second hold of one drawing unless the spec names it as a
   deliberate hold with moving layers.
8. **No interpolation.** Tweening (clean solid drawings on a tween curve with
   easing, squash/stretch, overshoot, anticipation) — never AI frame
   interpolation, never RIFE, never ghostly blends. Each inbetween is a clean
   solid drawing, not a blend of two keys.
9. **Audio cue IDs only here.** Audio itself is delivered as a link, never in
   chat, at −14 LUFS / −1 dBTP (see `episodes/ep01/CUE-SHEET.md`). A cue ID
   alone claims no recorded audio.
10. **TBD, never silently filled.** Anything not in the konte, the BIBLE, the
    CAST doc, or an owner decision is marked TBD with the GAP-with-decided-route
    pattern. Nothing is filled in silently to make a spec look complete.

---

## Field list (every filled cut spec carries all of these)

| Field | What it records |
|---|---|
| `cut_id` | CUT number, e.g. `000A`, `001R`, `101`. |
| `slug` | Short slug, e.g. `the-diary-opens`. |
| `title` | Cut title from the konte. |
| `panels` | Manga panel IDs in this cut (P-001…), from the konte. |
| `duration_s` / `frames` | Runtime and frame count @24fps, from the konte. |
| `timing` | Timing law for the cut: on twos / threes / ones at peaks, per layer. |
| `method` | How the cut is made: drawn douga / cutout puppet / 3D rig. Names the pipeline doc. |
| `rig_version` | Rig + version used (e.g. Tammy rig v3), or `null` for a drawn cut (no rig). Swappable head/hair noted where it applies. |
| `characters` | Who is on screen, with the likeness anchor per character (settei/sheet version, V4 locks, canon height, marks/tattoos that must be present). |
| `bg_plate` | Background plate(s) used, by name/path, with per-plate scale lock. Stand-in plates are labelled STAND-IN. |
| `multiplane_layers` | Layer stack, fastest to slowest, with what moves on each. |
| `camera` | Camera setup + move (truck-in, push-in, lateral track, pan, locked), with the move measured or marked unmeasured — never a claimed number without a measurement. |
| `color_key_decision` | The cut's colour decision in one line: B&W manga over pink / full colour / selective-colour type (a) or (b) / colour-bleed beat. |
| `selective_color_notes` | Which selective-colour type applies, what is in colour vs B&W, and the return-to-anchor: always back to pastel pink + B&W manga, ending on the title card (CUT 000F). |
| `color_sources` | EVERY colour source named (rule 2): palette, ink, screentone, character colorway, BG plate, FX layer. |
| `scale_lock` | Per-background scale lock (rule 4). |
| `fx_layers` | FX layers in the cut (sparkle, swirl, draw-on/sketch-out, speed lines, shimmer) with their frame ranges and on-ones/twos/threes. |
| `dialogue_sfx` | Dialogue captions + SFX with frame ranges, from the konte. Captions marked `[PH]` unless the owner gave the wording verbatim. |
| `audio_cue_ids` | Cue IDs (DG-…) pointing at `episodes/ep01/CUE-SHEET.md`. IDs only — no audio claimed by an ID alone. |
| `drawings_used` / `drawings_target` | Honest drawing count: usable generated/rendered drawings vs the konte §7 target. Never claim the target as done. |
| `assembly` | Assembled output if it exists: file, frames, seconds, size, sha256, branch. Or `null` with the next step named. |
| `qc_status` | QC status in plain words: what gates passed, what is owed, what is disclosed. Never "approved" unless the owner approved it in his own words. |
| `disclosed_notes` | Defects, drifts, and near-holds, disclosed not hidden. |
| `sources` | Where every fact in the spec comes from: konte section, frame map (with its real location), checkpoint, branch + commit. |
| `status` | One of: `SPEC ONLY` (specification, no approval claimed) / `TBD` (shell, nothing filled) / `IN PROGRESS` / `PARENT-GATED` (with the gate note) — never `APPROVED` without the owner's words. |

---

## Gate checklist (on every filled cut spec)

- [ ] Version-locked filenames named; no version the owner has seen overwritten.
- [ ] Every colour source named (rule 2) — or the spec is not final.
- [ ] Base art untouched; colour/grade are layers only.
- [ ] Scale lock named per BG plate.
- [ ] Likeness locks checked (skin tone, body, marks, settei version).
- [ ] Movement gate: no unnamed hold; holds listed with moving layers.
- [ ] No interpolation; tweening only.
- [ ] Audio cue IDs present; no audio claimed by an ID alone.
- [ ] Drawing count honest (used vs target, never rounded up).
- [ ] Disclosed notes written; nothing hidden to make the cut look clean.
- [ ] Owner approval: PENDING unless the owner approved it in his own words.

---

## How to fill a new cut

1. Copy this template's field list into `episodes/ep01/cut-specs.json` as a new
   record (or fill an existing TBD shell).
2. Fill `duration_s`, `frames`, `timing`, `panels`, `title` from the konte
   (`episodes/ep01/storyboard-e-konte-v1.md`) — those are canon facts, not
   inventions.
3. Fill the rest only from the cut's actual frame map, checkpoint, rig record,
   or BG plate. If the source does not exist yet, leave the field `null` and
   the cut `TBD`.
4. Never copy a field from another cut to make a spec look complete.
