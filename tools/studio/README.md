# tools/studio/ — the wired-in real-studio tools

**Lane:** real-studios deep dive, 2026-11-14. Branch `tools/real-studios-deepdive`.
**Doc:** `docs/production/STUDIO-DEEP-DIVE.md` (§6 gap audit, §7 what was wired in,
§8 what is still missing). **Research:** `docs/research/real-studios/`.

Every tool here is FREE, no account, no card, no upload — or it is marked
RECORD ONLY with the exact blocker. A tool is only "wired in" when it is staged
here with proof it runs. A doc describing a tool is not the tool existing.

## Placement / scaling — ★ TOP PRIORITY (gap G1 — WIRED)

| File | What it does | Proof |
|---|---|---|
| `placement/place_on_surface.py` | Homography warp + contact shadow + JSON placement record — paste a plate onto a measured surface by its four corners. | `placement/proof_g2_neat.png` + `proof_g2_slide.png` (own-eyes PASS on the real G2 case) |
| `placement/measure_quad.py` | Corner detection from plate pixels. | Same proofs (measured left-page quad on plate_diary_open.png: (437,182) (684,81) (789,243) (527,334)) |
| `placement/proof_g2.py` | Builds the two G2 proofs. | Same proofs |
| `field-guide/make_field_guide.py` | 12-field grid + Action Safe + Title Safe + overscan overlay, 1920×1080. | `field-guide/field-guide-12fld-1920x1080.png` (own-eyes verified: grid, safe areas, centre 0,0) |

**Law:** no element is placed or scaled by dragging by eye. Every placement is
a number, every number is written down, every number is checkable. The 5-point
"sits on" gate (bounds → perspective → contact point → contact shadow →
light direction) runs on every composite, plate, poster, and cut before it is
called done. **What measured placement does NOT do:** homography places
things that BELONG in the shot — it does not rescue a wrong-angle key (see
the ONE-CAMERA RULE in `PER-SCENE-TEMPLATE.md` §2 and the satsuei v1 wrong
example).

## Timesheet / X-sheet (gap G3 — PARTIAL)

| File | What it does | Proof |
|---|---|---|
| `timesheet/make_timesheet.py` | Generates the paper timesheet CSV (144 rows = 6s @ 24fps, bold line every 24 rows, A/B/C/FG/FX columns, genga starts AND ends on a keyframe). | `timesheet/timesheet-template.csv` (144 frames, generated 2026-11-14) |
| `timesheet/timesheet-template.md` | How to fill it + paper-vs-live rules. | — |

**Owed:** Tahoma2D 1.6.3 as the live X-sheet home — install pending the
libturbojpeg fix (studio finisher lane owns it). OpenToonz 1.8.0 Flatpak is
the full-depth backup (no official Linux binary — community Flatpak only).

## Shiage / colour (gap G4 — PARTIAL)

| File | What it does | Proof |
|---|---|---|
| `shiage/export_palette_gpl.py` | color-keys.json → `universe-palette.gpl` (GIMP/Krita-loadable). | `shiage/universe-palette.gpl` (24 colours, generated 2026-11-14) |
| `shiage/colour-model-sheet.md` | Per-character/per-prop colour-spec format. | — |

**Owed:** the indexed-palette workflow (OpenToonz/Tahoma2D) waits on the
Tahoma2D install (same gate as G3).

## Satsuei / compositing (gap G2 — PARTIAL)

| File | What it does | Proof |
|---|---|---|
| `satsuei/build_satsuei_template.py` | bpy script that builds the satsuei .blend: BG → A-CHAR → B → C → FG → FX → Glare (fog glow) → Color Balance (grade) → Lens Distortion (grain feel) → Composite. CG-U deliberately NOT in the stack. | Syntax-checked (`py_compile`); first real render awaits a RAM gap (4.5GB free + quiet machine) — and the .blend station is for 3D/VISIBLE shots ONLY, when the owner approves that specific use (BUILD-≠-USE gate, see below) |
| `satsuei/satsuei_stack_proof_v2.py` | Proves the stack order + look chain on the 2D key as its own shot, with PIL. | `satsuei/satsuei_stack_proof_v2.png` (896×512, own-eyes gated PASS 2026-11-14) + `bg_drawn_v2.png` (drawn desk) + `composite_v2_nolook.png` (pre-look) |
| `satsuei/satsuei_stack_proof_v1_WRONG.py` + `.png` | The v1 proof, kept on file as the wrong example. | **WRONG EXAMPLE:** G1 pasted onto the Blender room — rejected by the owner (wrong angle AND unapproved 3D use). Do not repeat. |

**The v1 proof was REJECTED by the owner (2026-11-14) and is kept on file as the
wrong example** (`satsuei_stack_proof_v1_WRONG.png`): the G1 key — a downward
3/4 shot — was pasted onto the Blender room render, a different angle, and the
room itself was unapproved for the episode. His words: the arm and the book
are FLOATING; there is NOWHERE to place that key in that room background that
would make it right. Two errors: wrong angle AND unapproved 3D use.

**The corrected v2 proof** (`satsuei_stack_proof_v2.png`, own-eyes gated PASS):
the 2D key IS the shot — its background is DRAWN for the key's own angle (a
PIL wood desk, same palette and light direction as the key), contact shadows
under the diary, key at 1:1 in its natural position, then glow → grade →
grain. The book sits ON the desk, no floating, no rectangle edge, no 3D
anywhere in the frame. The rules that came out of it: the ONE-CAMERA RULE
(every layer of one shot shares one camera/angle/light), 2D keys are NEVER
cut out and pasted onto 3D backgrounds, and the BUILD-≠-USE GATE (approval
to BUILD a 3D asset is NOT approval to USE it in an episode — every use in
a cut needs his explicit per-use approval). Known proof imperfection,
documented not hidden: the cutout leaves a thin sliver of G1's old desk at
the frame's top edge; in PRODUCTION no cutout is ever needed — keys are
DRAWN on separate layers (douga), so the key layer is clean by
construction.

## Lip-sync — LATE stage only (gap G5 — WIRED)

| File | What it does | Proof |
|---|---|---|
| `lipsync/run_rhubarb_late.sh` | Final line WAV → Rhubarb 1.14.0 → mouth-cue JSON → mouth-library swap. LATE stage only — the episode must be seen and judged before this runs on a Dream Girl line. | `lipsync/proof/rhubarb-cues.json` (36 cues, shapes A/B/C/E/F/X, 0.00–6.24s, real Rhubarb 1.14.0 run 2026-11-14) |

## Sensatsu as schedule insurance (gap G7 — PARTIAL)

| File | What it does | Proof |
|---|---|---|
| `sensatsu/build_sensatsu.py` | Cut layers + timesheet CSV → ffmpeg mp4 line composite (time-remapping per the timesheet, not a PNG-sequence assembly). | Script staged + syntax-checked; first real run owed to the 001R→002R lane's douga landing (nothing to assemble yet) |

## What is NOT installed by this lane (and why)

- **Tahoma2D / OpenToonz / Krita / Kdenlive / Audacity / Ardour / Natron /
  Resolve:** named as the drivers in STUDIO-DEEP-DIVE.md §6 with versions,
  licences, and limits — but NOT installed here. Disk is at 74% and RAM is the
  binding constraint; Tahoma2D's AppImage has a corrupt bundled lib (the
  studio finisher lane owns that fix). Installing them is a studio-finish
  step, listed in §8 with the exact install route per tool.
- **Rokoko Vision / Plask / Move AI accounts:** not created. Accounts need the
  owner's sign-in; standing approval covers Google/GitHub only. Rokoko
  account creation is an OWNER CALL.
- **The corrected v2 proof uses no Blender at all — by design, not by RAM.**
  The satsuei .blend is a script awaiting a RAM gap; its first real render
  runs at the next 0-Blenders + ≥4500MB gap — and only for a 3D/VISIBLE shot
  the owner has approved for use (BUILD-≠-USE gate). A headless Blender run
  right now risks the OOM killer taking a running lane's Blender.
