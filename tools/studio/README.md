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
called done.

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
| `satsuei/build_satsuei_template.py` | bpy script that builds the satsuei .blend: BG → A-CHAR → B → C → FG → FX → Glare (fog glow) → Color Balance (grade) → Lens Distortion (grain feel) → Composite. CG-U deliberately NOT in the stack. | Syntax-checked (`py_compile`); first real render awaits a RAM gap (4.5GB free + quiet machine) |
| `satsuei/satsuei_stack_proof.py` | Proves the stack order + look chain on the real 001R plates with PIL. | `satsuei/satsuei_stack_proof.png` (2304×1296, own-eyes verified — see the honest limit below) |

**Honest limit on the proof:** the composite shows the G1 diary key pasted
whole in the middle of the room — G1 is a full-frame key (896×512, own
background), not a cut-out A-CHAR layer, so its background reads as a
rectangle. That is the key's own background, not a stack failure: the proof
demonstrates the stack mechanics (layer order + glow/grade/grain), not a
finished composite. Real A-CHAR layers are cut out before they enter the stack.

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
- **No Blender .blend is rendered by this lane.** The satsuei .blend is a
  script awaiting a RAM gap; the stack is proven in PIL instead. A headless
  Blender run right now risks the OOM killer taking a running lane's Blender.
