# FLA BANK — STRUCTURE

How new poses / drawings / perspectives are organized. Defined in phase 1; populated in phase 2.

## 1. LIKENESS ANCHORS (per character — the approved sheet each bank drawing is gated against)
| Character | Likeness of record | Body lock | Notes |
|---|---|---|---|
| Tammy Fudo | V4 sheet (v1 eyes, v2 nose+lips, v3 body = official body) + 9 portraits | Thick, curvaceous — NEVER slimmed | Settei face = anime likeness, perfect. Wigs interchangeable. Cross tattoo under ear, spiked choker + bat-wing heart, face gems. |
| Janae Vanenburg II | d45 profile portrait (#1 likeness of record) + v6 face | Thick, curvaceous — NEVER slimmed | Glossy cartoon-face BELT BUCKLES = secondary visual language. |
| Valerie (Zuri Hart) | 3 approved portraits (cat-paws, close-up, front) | Thick in all right places, never slimmed | Eyes NEVER drawn (hair covers them). YAEBa fangs visible in every head panel where mouth shows. Nose broad + prominent; teeth defined white + fangs; lips full/plump; ass very large + round from back. |
| Quezada Christopher | First-image likeness lock | — | Thin black branch/twig mark under one eye; full dark neck tattoo w/ eye-like symbol at throat (never bare neck); septum ring always; thick shoulder-length dreads hanging in front of face over eyes; letters/symbols across fingers + backs of hands (never invented). Blue Nigi-mitama + red Ara-mitama guardians. |
| Ozzie Blackheart / Dion | Corrected DEADBEAU study + body/outfit sheet, 5'6" | — | Three forms: base no-wig, wigged (#BEAUWAY), zombie (#DEADBEAU). Rainbow wig. |
| Montray Brooks | Approved sheets | — | Skateboarder. Wave+star deck, 8.5". |
| Boochie Boo | Scheme-pose refs (000C P-006) | — | Tall afro, clear-frame glasses, chains + cross pendant, dragon-pattern jacket, crossbody pouch. Dreads/mohawk — NOT loose afro. |
| Terico Vega | v2 sheet (plaid, beard, fade, vinyl, REFINED ingot) | Heavyset, NEVER slimmed | Full thick beard, short fade. NO DRAG anywhere. |

## 2. BANK LAYOUT
```
bank/
  CHECKPOINT.md            — this lane's checkpoint (append-only)
  INVENTORY.md             — phase 1 reference inventory (this file's companion)
  STRUCTURE.md             — this file
  MANIFEST.md              — every bank drawing: id, character, pose, angle, use, reference, gate
  characters/
    <character>/           — tammy, janae, valerie, quezada, ozzie, montray, boochie, terico
      poses/               — NEW POSES: <pose-slug>/ (e.g. turn, walk, laugh, scheme, shrug, ollie, skate-push)
        <pose-slug>_<angle>_<nn>.png   — one drawing per file, 1280x1280
      perspectives/        — NEW ANGLES of existing poses: front, three-quarter, profile, back,
                             top-down, low-angle, orbit-positions, close-up / ECU, medium / wide
      by-use/
        intro-show/        — drawings for future intro/show cuts (12 dps on twos; grid method, 12 per grid)
        blender-puppet/    — drawings sized/framed as Blender puppet pieces (clean outline, separable parts)
      unused/              — failed / UNUSED drawings, kept on file, NEVER used as reference
  grids/                   — source grids (12 drawings per image) before cropping, kept for provenance
```

## 3. NAMING
`<character>_<pose>_<angle>_<nn>.png` — e.g. `tammy_turn_three-quarter_01.png`, `janae_walk_profile_07.png`, `valerie_smirk_back_03.png`.
Angles: `front`, `three-quarter`, `profile`, `back`, `top`, `low`, `orbit-<deg>`, `ecu`, `ms`, `wide`.
Poses use the intro's pose language first (turn, walk, laugh, buckle-pop, scheme, shrug, vinyl-lift, ollie, skate-push, wig-in, hat-in, transformation beats), then genuinely new poses.

## 4. PER-DRAWING RECORD (MANIFEST.md entry — required, no exceptions)
- id, character, pose, angle/perspective, use (intro-show and/or blender-puppet)
- conditioned on: FLA piece id(s) + approved sheet/portrait id(s) + intro reference drawing(s) (set + drawing no.)
- gate: likeness PASS/FAIL (own-eyes vs anchor), body NOT slimmed, skin tone held, on-model
- UNUSED entries stay listed with the specific defect (never deleted, never reused)

## 5. METHOD (phase 2, fixed)
- Grid method: one image of 12 drawings per beat/pose, conditioned on the FLA piece(s) + approved sheet, cropped into cells (crop only, no re-generation). Tweening only — NO interpolation, NO RIFE, no pixel blending.
- 12 dps on twos for intro/show use (each drawing held 2f @24fps); Blender puppet pieces framed clean for cutting.
- Gates in order: (1) safety (check_flash.py) for any assembled clip before showing; (2) likeness own-eyes zoomed vs anchor; (3) movement — every drawing a different pose/position; (4) dps measured from the files, never below 12 for show use.
- NO-SLIMMING LAW + never whitewash/lighten skin tone, in every drawing, every character.
- BANNED as reference: Montray skate v2, Ozzie transformation v1, 000C v2 sword beat, and any UNUSED/rejected material listed in INVENTORY.md.

## 6. STAGING (phase 2)
- Bank drawings + MANIFEST stage to a branch in the dream-girl repo (branch name TBD with coordinator at phase 2 — workdir is NOT a git repo), no merge, no PR.
- Phase 1 stages nothing (inventory + structure docs only, in this workdir).
