# Dream Girl QC Checklist + Report Format

- **Machine-readable checklist:** `docs/production/QC-AUDIT-CHECKLIST.json` — **32 items, ids 0–31.**
- **Enforcement script:** `docs/production/tooling/delivery_gate.py` — enforces the marking and the
  naming; it does not do the looking.
- **Per-episode reports:** `episodes/ep01/qc-ep01.{md,json}` (template + empty shell — see §4).

## Source + adaptation

Adapted from Mochiichao's proof-gate (`show/production/tooling/proof-gate/audit-checklist.json` +
`delivery_gate.py`, repo `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`) and Cape Jones' QC
report format (`cape-jones-rig/gap-close-tv-20261031/qc-cj01-cj30-20261031.{md,json}`,
`12-PRINCIPLES-CHECKLIST-20261031.md`, `no-crop-never-again-20261031/DELIVERY-CHECKLIST.md` —
structure only, repo `mhvnsnt/cape-jones`).

**True count in the source: 22 items, ids 0–21.** The Diamond study said 21 (wrong); the Crystal
study said 22 (right). The source title says "the 20 points, plus item 0" — count the ids, don't
trust the title. All 22 source items are kept here (ids 0–21). Two were generalized, not dropped:

- Item 11 `jars-at-one-depth` → `carried-items-one-depth` (the waist jars were creature-specific;
  the defect class — carried items in a flat front row at one depth — is not).
- Item 12 `skirt-front-static` → `garment-front-static` (the defect class applies to any garment
  on a turned figure, not only skirts).

Items 22–31 are new Dream Girl items, written from the owner's own rulings (2026-11-10/11).
No Mochiichao canon, characters, or palette was carried over; no Cape Jones canon, palette, or
characters. Format and method only — Dream Girl content only.

## The two binding rules

1. **Every character-work delivery is audited against EVERY item.** Each item is marked
   `pass` / `fail` / `na` from inspection of the actual artifact — every member of a set,
   at full size. A mark without the looking is not an audit.
2. **A fail is deliverable only when the self-judgment names it first.** The self-judgment in
   the claims file must name every failed item (by the item's name, or by "item N") before any
   measurement is mentioned. The gate enforces honesty, not perfection — a named failure ships
   with its judgment stated; an unnamed one does not ship.

## 1. The checklist (summary — full item + inspect text lives in the JSON)

| id | Name | Defect (short) |
|----|------|----------------|
| 0 | frame-1-reference-anchored | Frame 1 is the wrong character / never anchored to the fed reference |
| 1 | front-face-on-profile-body | Front face on a profile body |
| 2 | front-torso-on-profile-legs | Front torso over profile legs |
| 3 | neck-notch-gap | Notch/gap cut into jaw/neck at the head–collar join |
| 4 | hair-front-arrangement | Hair keeps its front-view arrangement on a turned head |
| 5 | arm-slab | Near arm a stiff diagonal slab: no hand, no swing, no opposition |
| 6 | shoe-direction-disagreement | Two feet pointing two different directions |
| 7 | march-high-points | High points step march-high instead of passing low |
| 8 | far-arm-missing | The far arm does not exist |
| 9 | hair-furniture-floats | Hair furniture floats as front-view stickers |
| 10 | far-side-face-furniture | Far-side face furniture at the wrong edge of a profile head |
| 11 | carried-items-one-depth | Carried/attached items in a flat front row at one depth |
| 12 | garment-front-static | Garment keeps its front arrangement on a turned figure |
| 13 | legs-do-not-separate | Legs one flat colour; crossings unreadable |
| 14 | hair-frozen-no-secondary-motion | Hair identical in every pose — statue's hair |
| 15 | expression-frozen-no-blink | Expression never changes, no blink — reads dead |
| 16 | head-proportions-distorted | Head/part squashed or stretched vs canon proportions |
| 17 | edge-fringe | White/light fringe or halo along cutout edges |
| 18 | head-perched-neck-wedge | Head perched on a bare wedge of neck |
| 19 | recoil-knee-bows-backward | Support knee bows backward at recoil |
| 20 | rigid-torso-block | Torso a rigid sliding block, no lean or counter-rotation |
| 21 | graded-the-route-not-the-character | Grade decided from the production route, not the picture |
| 22 | skin-tone-hold-no-whitewash | Skin tone lightened / whitewashed vs the canon reference |
| 23 | thick-body-hold | Body slimmed vs the canon reference |
| 24 | settei-face-hold | Face drifts from the settei of record (Tammy V4 / Janae d45) |
| 25 | penetration-at-zero | Hair/face/body pieces penetrate each other |
| 26 | valerie-design-hold | Valerie: yaeba fangs, broad prominent nose, defined teeth, full lips, very large round ass from back |
| 27 | twelve-dps-floor | Below 12 new drawings/sec in moving passages (8 dps credits/chibi; ~3 dps = FAILED class) |
| 28 | no-still-pan-zoom | Still-image panning/zooming shipped as episode content — BANNED |
| 29 | no-interpolation-rife | Interpolated frames (RIFE/morphing) instead of drawn — tweening only |
| 30 | frame-map-play-order | Cut does not play in the frame map's play order |
| 31 | rejection-list-clean | Ships a defect already on the owner's rejection list |

Likeness references of record: **Tammy Fudo** — V4 sheet (v1 eyes, v2 nose and lips, v3 body —
v3 body is her OFFICIAL body). **Janae Vanenburg II** — profile d45 portrait, #1 likeness of
record and forefront anchor; v6 face is a likeness language under it. **Valerie** — approved
portraits (cat-paws, close-up, front) + `cast-refs/zurihart-milk-reel-back.jpg` for the back view.

## 2. The 12 Principles check (per cut, optional — pick 1–3, never all 12 at once)

From Disney's *The Illusion of Life* (Thomas & Johnston) via the Cape Jones 12-principles
checklist (structure only). Each principle has one Dream Girl example and one gate. Pick the
principle(s) the cut is ABOUT (usually 1–3), write them on the cut spec, check the gate after
the key poses are built, before clean-up.

| # | Principle | Dream Girl example | Gate for a cut |
|---|-----------|-------------------|----------------|
| 1 | Squash & stretch | Tammy's lift stretch: body compresses on the settle, stretches on the rise | Impact/rise frame shows a clear squash OR stretch vs the hold frame; volume stays roughly constant |
| 2 | Anticipation | Wind-up before a selective-colour snap or a sketch-transition pop | Every big move has a readable anticipation frame before it; no move starts from rest with no wind-up |
| 3 | Staging | Tammy zoom-in (P-002): one idea per shot, character in full canon colour against B&W/pink | The action reads in silhouette at thumbnail size; if it does not, re-stage, do not add effects |
| 4 | Straight-ahead vs pose-to-pose | Pose-to-pose is the Dream Girl default (settei keys first); straight-ahead for secondary elements (hair sway, background life) | Key poses locked first, then breakdowns, then in-betweens — never the reverse |
| 5 | Follow-through & overlapping action | Hair and fringe keep moving after the head stops; belt-buckle pop settles after the body | Secondary pieces lag the body by 1–2 frames and settle after it, not with it |
| 6 | Slow in & slow out | Ease into and out of the lift settle (S-01–S-12) | Spacing eases at both ends of a move; no linear spacing on a held-to-move transition |
| 7 | Arcs | Hand and head paths through the lift stretch follow arcs, not straight lines | Fist/foot/head paths are arcs in the exposure sheet; a straight path is flagged and re-timed |
| 8 | Secondary action | Background life and sketch-transition sparkles support the main action without stealing it | Secondary action is readable but never louder than the main action; if it competes, cut it |
| 9 | Timing | Ones spend only at action beats; twos (12 dps) are the scene-body floor | **Timing is written on the exposure sheet in frames before any in-between is drawn** |
| 10 | Exaggeration | Selective-colour snap and pinup poses are pushed past realism, but still read as the character | Exaggeration serves the idea; a pushed pose that breaks the settei or the rig is rejected |
| 11 | Solid drawing | Grease Pencil rig: volume and joint placement stay consistent across poses | A pose that breaks volume (detached hand, floating hair piece) fails QC — see item 25 |
| 12 | Appeal | Final cut has no debug labels, no hue-mismatched grade, and the character reads as Tammy/Janae/Valerie, not as a reference | Final cut: no debug labels, colour anchors hold (back to pastel pink + B&W manga, ends on the title card), likeness holds vs the settei |

## 3. No-crop delivery gate (structure from Cape Jones' "never again" checklist)

A figure, frame, piece, or clip that fails any step below does NOT ship, in any channel.

1. **Figure file is transparent RGBA.** No grey, white, or background baked into a figure file.
   Checker/grey in a contact sheet is DISPLAY ONLY, labelled as such, never part of the figure.
2. **Gate passes on the file that will ship.** Alpha touches NO canvas edge; alpha bbox margin > 0
   on every side. For an RGB display save, run the gate on the RGBA pre-save file.
3. **Gate run is logged.** Every gate run is logged with timestamp, file, size, alpha, bbox, edge
   touch, margins, verdict. A delivery with no log entry is treated as ungated.
4. **Delivery crop is separate, and only after the gate.** A portrait/landscape export crop happens
   ONLY at export, ONLY after steps 1–3 pass on the full figure, and ONLY inside the protected
   safe area. It is never part of building, posing, or inbetweening.
5. **If a count changes, say why.** Resize changes alpha by scaling. Blur spreads alpha.
   Rotation/shear resample by <0.02%. None of those are clipping. Clipping is: alpha present in
   the padded-truth transform but missing from the fixed-window transform, AND/OR alpha touching
   the canvas edge. Quote both.

**If the gate FAILS:** do not shrink, re-centre, or re-crop the figure to make it fit. Grow the
canvas, re-render, re-gate. Do not ship the old output "just this once." Log the FAIL in the
same log file. A hidden FAIL is worse than a visible one.

## 4. QC report format (per episode)

One report per episode, beside the episode: `episodes/ep01/qc-ep01.{md,json}`. The `.md` is the
human report; the `.json` is its machine twin (same counts, same failures, same results).

**Rules (from the Cape Jones QC report):**

- The result line states the count plainly: `N/M PASS, K/M FAIL` — **never rounded up.**
  A 27/30 is "27/30 PASS, 3/30 FAIL — NOT 30/30."
- **Failures are listed plainly**, each with the cut id, the failed check(s), and the detail that
  makes it unverifiable-or-wrong. An "unverifiable" (cannot confirm the check) is counted as
  FAIL, not passed, not skipped — and needs a ruling, recorded in the report.
- Per-cut results follow: one line per cut, PASS or FAIL with the failed check named.
- **Notes** record anything that is not a fail but must be fixed before final delivery
  (e.g. a path that should be made specific, a pose still pending — pending poses are NOT
  QC-failed for having no pose; their absence is tracked in the storyboard index).
- The report is filled ONLY from real inspection of the actual artifacts. **Never ship a fake
  completed report.** An episode with no cuts QC'd yet carries an EMPTY SHELL report
  (`0/0 PASS, 0/0 FAIL — no cuts QC'd yet`), never invented passes.

### Template — `qc-ep01.md`

```markdown
# QC Report — EP01 (Dream Girl)

**Result: N/M PASS, K/M FAIL — NOT M/M.** Failures are listed plainly below; nothing is rounded up.

Source: <cut specs / frame map used>. Checks: <checks applied, e.g. 32-item audit checklist;
12-dps floor; frame-map play order; skin-tone / thick-body / settei holds>.

## Failures
- **<CUT-ID>** — failed: <check name(s)>. <detail — what is wrong or unverifiable, and what ruling it needs.>

## Per-cut results
- <CUT-ID> (<slug>): **PASS** | **FAIL** — failed: <check name(s)>

## Notes
- <non-fail items to fix before final delivery; pending poses tracked elsewhere, not failed here.>
```

### Template — `qc-ep01.json`

```json
{
  "version": "qc-ep01-v1",
  "source_specs": "<cut specs / frame map used>",
  "checks_applied": ["<check 1>", "<check 2>"],
  "counts": {"pass": 0, "fail": 0, "total": 0},
  "failures_plain": [
    {"cut_id": "<CUT-ID>", "failed_checks": ["<check>"], "detail": ["<plain detail>"]}
  ],
  "notes": ["<non-fail notes>"],
  "results": [
    {"cut_id": "<CUT-ID>", "slug": "<slug>", "overall": "PASS|FAIL",
     "checks": {"<check>": {"pass": true, "detail": "<what was inspected>"}}}
  ]
}
```

### Current EP01 report

`episodes/ep01/qc-ep01.{md,json}` are **empty shells** (0/0, no cuts QC'd yet). They become real
reports only when cuts are actually inspected against every item above.
