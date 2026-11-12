# 3D Character Pipeline — Dream Girl

**Purpose:** build the show's characters as 3D models in Blender that **read as
2D anime** on screen — real industry-standard parametric tooling, wired up in
this repo, feeding the Grease Pencil production the show already uses.

First build: **Janae** (`characters/janae-3d/`). Owner order 2026-11-11.

## The stack (all pulled in, nothing hand-faked)

| Layer | Tool | Why |
|---|---|---|
| Body | **MPFB 2.0.18** (MakeHuman community, CC0 assets) | Parametric human: macro phenotype (gender/age/weight/muscle/cupsize/firmness/race) + ~700 detail targets (hip scale, buttocks volume, upper-arm fat, thigh circumference…). |
| Face | **Google GNM Head v3.0** (Apache-2.0, code + weights) | Parametric face: 17,821 verts driven by 253 identity + 383 expression parameters. Weights behind a size+SHA-256 hard gate (WH #1684). |
| 2D look | **Toon shading + Grease Pencil Line Art** (Blender 5.2.4, EEVEE) | Shader-to-RGB with a constant 2-step ramp gives flat cel bands; a GP Line Art modifier draws the hand-drawn outline over the mesh. Same Grease Pencil family as the show's 2D puppet rig (`rig/template-v1`), so 3D builds and GP work live in one host. |
| Fit method | Measurement-driven (owner MODEL-TWEAKING PRINCIPLES) | Every character's proportions are measured off their sheets of record and the model is driven to those numbers; unmeasurable stats are never invented (Janae's height is not public — builds use RELATIVE proportions and a labelled staging scale). |

This wiring is ported from the owner's existing Western Heart / Physique Lab
stack (MPFB + GNM were pulled and verified there: WH PR #592, weights fix
#1684) — not re-derived.

## Build flow (per character)

1. **Spec of record** — the character's approved sheets + face spec from
   `docs/CAST.md`. Measure silhouette ratios off the sheet (front view).
2. **Face fit** (`gnm_fit.py`) — analytic target shape from the face spec →
   ridge-regression solve for GNM identity params → gated on measured ratios
   (e.g. jaw/cheekbone, lower-face share). Output: `<char>_gnm_params.json`.
3. **Body build** (`build_janae.py` pattern) — MPFB macro + detail targets
   from `<char>_params.json`, baked; MPFB head removed at the neck ring; GNM
   head regenerated from its params and seated on the neck.
4. **Hair v0** — scalp cap from the fitted head + procedural drape/strands
   (labelled v0; strand-accurate hair is a later pass).
5. **Look** — toon materials (skin tone sampled from the sheet, never
   lightened), eye/teeth materials by GNM vertex groups, GP Line Art over
   everything.
6. **Proof gate** — turnaround renders (front/3/4/side/back) on the sheet's
   pink, + a side-by-side comparison board vs the sheet of record +
   silhouette-ratio measurement of the front render vs the sheet's ratios.
   Nothing is presented as likeness until the comparison holds; the owner
   gates in chat.

## v0 honesty (Janae)

v0 is the **parametric start** her likeness iterates from — correct
proportions, correct face-shape direction, correct 2D read. Deliberately NOT
in v0 (queued, in the character checkpoint): tattoo sleeve, nose piercings /
cheek dermals, stiletto nails, strand hair, expression/pose set. Those are
texture/detail passes on top of the parametric base, never faked into it.

## Files

- `characters/janae-3d/TOOLCHAIN.md` — versions, paths, licences, the weights gate.
- `characters/janae-3d/setup_toolchain.sh` — one-command stand-up + verification.
- `characters/janae-3d/CHECKPOINT.md` — build state, measurements, queue.
