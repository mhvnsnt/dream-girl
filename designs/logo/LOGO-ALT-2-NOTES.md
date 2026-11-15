# Logo alternate 2 + white paintbrush bunny mark — NOTES (2026-11-15)

Jay's order (2026-11-15 ~12:57 EST, replying to the Akafuyu anime sheet v1):
save the font and logo at the top of that sheet — the "DREAM GIRL" wordmark
and the little stylized things around it — as the SECOND ALTERNATE of the
logo we have. And make a WHITE version of the little bunny logo in the style
of that font, like white paint / a thick paintbrush.

## The logo we have (for the record)

- Main wordmark lockup v1: `designs/logo/logo-lockup-v1-black.png` +
  `logo-lockup-v1-pink.png` (BIBLE: "DREAM GIRL" in the hand-lettered diary
  font, TWO DOTS over the i in GIRL, big ドリームガール underneath — do not
  restyle without the owner).
- The mark (owner's pick 2026-11-10 11:42 CT): **A — BUNNY + HEART**, in a
  clean thick ring — `designs/logo/mark-a-ring.png` (ring outer 55 / stroke
  13, both Fibonacci; bunny + heart cheek inside; no @ tail, no side stem).
  That is THE MARK beside the wordmark unless Jay reopens it. This is the
  "little bunny logo" Jay means.

## Alternate 2 — the Akafuyu-sheet wordmark

**File:** `designs/logo/logo-alt-2-akafuyu-wordmark.png` — 619×180, transparent.
SHA-256: `2dedeef64d5ed136c2e35810eee7e88dd2e914be41d5eaa40254c04812beb9fc`

Source: the top of `designs/media-generation-akafuyu-anime-sheet-v1.png`
(the Akafuyu anime sheet v1, which is now the real-life reference).
What is in it: "DREAM GIRL" in the big hand-lettered horror/manga font
(white fill, black outline, spiky edges) + the decorative bits around it —
the small stars/sparkles, and the horizontal swirl flourish with a star in
the middle underneath the wordmark. Cut CLEANLY around the edges (no square
crop): the sheet's pink background was removed by the pink-sheet color rule
(R>200, G 140–235, B>170 = background), isolated specks dropped, trimmed to
the ink bbox, padded 20px. Checked on dark (#111111) and on show pink
(#FFD6E8) — clean on both.

Notes, plainly:
- The wordmark on the sheet is BLACK AND WHITE (white-filled letters, black
  outline) on pink — Jay called it "green" in his message; the saved file is
  the logo exactly as it appears on the sheet he was looking at.
- The "AKAFUYU / CHARACTER DESIGN SHEET" text below the flourish is the
  sheet's title, NOT part of the logo — it is NOT in this file. The cut sits
  in the clean gap (sheet y ~160–170) between the flourish and the title.
- This is alternate #2. It does NOT replace the main lockup v1.

## White paintbrush version of the bunny mark

**File:** `designs/logo/mark-a-ring-white-paintbrush.png` — 1153×1153, transparent.
SHA-256: `c2eb3c77010bd4c44586b02e7bbd035ca1994aecd2e5c11577f90aa7d3e4c966`

Built from the EXISTING mark (`designs/logo/mark-a-ring.png`, built by
`designs/logo/build_marks.py` from golden-ratio circle geometry — NOT
redrawn): the build script's own `white_ver` (black parts → white, white
eye/heart cuts stay transparent), then the strokes thickened ~3px
(MaxFilter) and the edge softened slightly (GaussianBlur 1.0) so it reads
as thick white paint / a thick paintbrush instead of a clean vector.
Trimmed to the mark bbox, padded 20px. Checked on dark (#111111) — the ring
and the bunny (ears, head, eyes, heart cheek) all read clean in white.
The white cuts (eyes + heart) stay transparent, so on a dark background
they show the background through — same as the black original.
