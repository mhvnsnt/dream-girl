# DREAM GIRL — IDENTITY KIT v1

**Status:** v1, staged 2026-11-12 (Production pull-in, Batch C). Format adapted from
Mochiichao Diamond `show/bible/IDENTITY-KIT.md` + `identity-kit.json` — the format only.
Every value below is Dream Girl's own, sampled from Dream Girl art on main or marked TBD.
Nothing here is Mochiichao canon, palette, or characters.

**Show bible of record:** `docs/BIBLE.md` (this kit is a companion, not a replacement).
**Machine-readable twin:** `docs/bible/identity-kit.json`.

## Logo (the brand)

- **Wordmark:** "DREAM GIRL" in English, in the hand-lettered diary font style used across
  the design sheets, with TWO DOTS over the i in GIRL (ï-style), and underneath it big
  Japanese text: ドリームガール. (Owner, 2026-11-10 11:25 CT — "that's it, that's the logo.")
  File: `designs/logo/logo-lockup-v1-pink.png` — used as-is, never redrawn, never restyled
  without the owner.
- **Mark:** A — BUNNY + HEART, inside a CLEAN CIRCLE (B's thick ring, no @ tail, no side
  stem). Final form: `designs/logo/mark-a-ring.png` — ring outer 55 / stroke 13 (both
  Fibonacci), bunny + heart cheek inside. (Owner pick, 2026-11-10 11:42 CT.) The mark sits
  beside the wordmark unless he reopens it.
- **Logo construction note (measured 2026-11-12):** in the pink lockup
  (`logo-lockup-v1-pink.png`) the PINK is the FIELD (#FFF0F6, 68.9% of pixels) and the
  letters + mark are BLACK (#181719). The lockup is black-on-pink, not pink-on-white.

## Palette — sampled from the real art

Sampled 2026-11-12 from files on main (method: PIL quantize + region medians on the
actual files — not eyeballed, not invented). Where a value could not be sampled from a
file on main it is marked TBD, never guessed.

| Role | Hex | Sampled from |
|---|---|---|
| Diary paper | #F6E2DA | Tammy V4 sheet paper (dominant paper cluster) |
| Logo field pink | #FFF0F6 | `designs/logo/logo-lockup-v1-pink.png` (68.9% of pixels) |
| Diary pink field | #FADCE0 | Janae aw0qP render, pale pink background field |
| Bow pink | #F8BEC5 | Janae aw0qP render, pink bow clusters |
| Deep bow pink | #EA9AAA | Janae aw0qP render, deep bow-pink clusters |
| Pastel pink hair (Tammy) | #F7C3C6 | Tammy V4 sheet, hair-study circle, light-pink cluster |
| Tammy skin (sheet) | #A8877B | Tammy V4 sheet (thigh #A78271 32%, face #B29688 / #AC8977) |
| Janae skin (photo) | #C98356 | `cast-refs/janae-vanenburg-profile.jpg` (cheek #CC7F4A / #DC8E58 / #B86C3E; hand #CF7E53) |
| Janae skin (anime render) | #9F674C | `designs/generated-art/janae-aw0qP-v4-realface.webp` (face cluster 29%) |
| Janae lips (gloss) | #D77161 | Janae profile photo, lips cluster |
| Royal blue hair (Tammy, main) | #203F7C | Tammy V4 sheet (dominant blue cluster; highlight #2D4B8D) |
| Black hair / black knit | #151515 | Tammy V4 sheet (black hair study + knit) |
| Ink / outline | #151617 | Tammy V4 sheet (14.1% of all pixels) |
| Logo ink | #181719 | `designs/logo/logo-lockup-v1-pink.png` (letters + mark) |
| Mark ink | #0A0A0C | `designs/logo/mark-a-ring.png` (median opaque pixel) |

**Skin-tone note (binding, BIBLE.md Skin-Tone Lock, owner 2026-11-10 10:10 CT):** a
character's skin tone is part of their IDENTITY. It stays THE SAME in every figure,
study, hair color, costume and form — styling never lightens it. The two skin rows above
are MEASUREMENTS of two different renderings (sheet vs photo vs anime render), not two
allowed tones: the lock is the person's real tone, and any rendering that lightens it is
a defect, never to repeat, for any character. (Tammy's sheet skin #A8877B is the
sheet-rendered value; her natural warm brown is defined by her unfiltered close-ups per
BIBLE.md. Janae's photo skin #C98356 is from a filter-lit real photo; her anime-render
skin #9F674C is the render value. Neither replaces the lock.)

## Rules

- **One dominant colour per screen.** Diary-pink scenes read pink; B&W manga intro
  scenes read black-on-pink; dark-pole scenes read dark. The dominant is decided in the
  colour script before grading (see `docs/bible/EP-COLOUR-SCRIPT-FORMAT.md`).
- **Logo used as-is, never redrawn.** Wordmark + mark as locked above. No restyle without
  the owner.
- **Title card (intro end):** the intro ALWAYS ends on the DREAM GIRL title card
  (CUT 000F, P-012) — see `docs/bible/COLOR-SYSTEM.md` anchors.
- **Characters never look like the buckles.** The secondary (buckle) language dresses
  small surfaces, logos, transitions and items only — never character design (BIBLE.md,
  Secondary Language hard rule).
- **Dion blood is BLACK at all times, in every form including zombie.** The only RED
  blood is when he BITES someone — the bite's blood. (BIBLE.md, Dion Blood Law.)
- **Per-character palettes enforced at finish.** Tammy V4 sheet is the sheet of record;
  Janae profile d45 is the forefront likeness anchor (see TBD note below — the d45 file
  itself is not on main yet). Finish checks a drawing against its character's sheet,
  never against a generic anime palette.

## TBD (never filled silently)

- **Janae profile d45 palette:** the d45 portrait
  (`designs/bootstrap-phase2/janae-portraits/janae-vanenburg-profile__d45__wai.webp`) is
  NOT on main — it lives on branch `bootstrap/tammy-phase2` (CAST.md). Its palette values
  are TBD until that file lands on main and is sampled the same way.
- **Tammy red-hair-study hex:** the "RARE RED" hair circle on the V4 sheet could not be
  isolated cleanly in sampling — TBD.
- **B&W manga paper white:** no B&W manga panel was sampled for this kit — TBD (the diary
  paper #F6E2DA is the sheet paper, not a manga-page white).
- **Quezada light-body hexes:** his blue + red spectral light-bodies are canon (CAST.md)
  but no hex was sampled from art on main — TBD.
- **Dion blood black hex:** canon-stated BLACK (BIBLE.md); the exact hex is TBD.

Full machine-readable kit: `identity-kit.json` (same values, same TBDs).
