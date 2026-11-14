# HYBRID METHOD — GENERATIVE ART + DRAWN, BOTH, WITH THE FADE PATH

**Owner order 2026-11-14 ~13:39 CT:** use generative art to generate the scenes and
the stuff in pieces AND draw it too — figure out how to do BOTH — until eventually
we don't need to generate stuff anymore. We generate to help us; it transitions from
being so much generative AI to us doing way better so we only need generative AI to
help with pieces.

## 0. THE RULE IN ONE LINE

**AI generates pieces. We draw the performance. AI's share of the drawings falls
every cut as our drawn share rises — and the split is written down per layer, so
anyone can audit it.**

No whole shot is ever "AI" silently. No whole shot is ever "drawn" falsely when
AI pieces are inside it. Every drawing carries its origin: `AI` (generated piece),
`DRAWN` (hand-drawn), or `AI+DRAWN` (generated base, drawn over / corrected / finished).

## 1. WHAT AI GENERATES (per layer)

| Layer | AI generates | AI never generates |
|---|---|---|
| L0 BG far | Plate drafts, texture/reference plates, poster and set-dressing art (the V1/V2 poster packs are the model). A plate draft is a starting plate, not the plate. | The final plate. A plate is finished by paint/draw-over, own-eyes gated. |
| L1 BG near | Set-dressing pieces (plush shapes, garland, props) as separate pieces. | The plate assembly. The shelf reads as one room because a human places it. |
| L2 CHARACTER | Reference pieces only: pose refs, turnarounds, cloth/hair studies, inbetween HELP (a generated inbetween is a proposal the animator redraws or accepts). | Likeness. No AI face, no AI body, no AI likeness ever. The character's face/body come from the approved sheets and the drawn keys. Genga keys are DRAWN. |
| L3 SECONDARY | Sim/reference motion (hair/cloth behaviour studies), lag-position proposals. | The final lag drawings. Hair/cloth settle is drawn or simmed in Blender, never AI-morphed. |
| L4 FX | FX element pieces (petal shapes, sparkle bursts, debris) as separate pieces. | The FX timing. When a petal lands is a timing decision, drawn on the xsheet. |
| T-PHOTO / T-CHAR | The photograph still (the 001R frame as a photo) and zoom-stage reference frames. | The "coming alive" drawings. The moment the photo moves, it is drawn. |

## 2. WHAT WE DRAW (per layer)

- **Genga (keys):** always drawn. Every key pose in every cut is a human drawing.
  No exceptions. A generated key is not a key.
- **The performance:** head turns, blinks, weight shifts, points, grins — drawn.
  These are the acting beats (animator-craft report: holds in seconds, moves in
  frames). AI does not act.
- **Likeness-critical drawings:** any drawing where the face, body, or skin tone
  is the point — drawn from the approved sheet/portrait, never generated.
- **Cleanup (shiage) + paint:** drawn/painted in Tahoma2D (ingest proven:
  PNG→TLV rc=0) or by hand. The line is ours.
- **The transition's "coming alive":** the photo's Tammy starts moving — drawn.
  That is the whole point of the transition: the drawing wakes up.

## 3. THE FADE PATH — HOW AI SHRINKS TO PIECES-ONLY

The transition is measured, not wished. Every cut records its AI share
(AI drawings ÷ total drawings, per layer) on its drawing-count card.

| Stage | AI share of drawings | What AI does | What we do |
|---|---|---|---|
| NOW (001R→101 stretch) | High — AI generates plates, pieces, refs, inbetween proposals | Most of the volume: BG plates, set dressing, FX pieces, reference frames | All keys, all acting, all likeness, all cleanup, all compositing decisions |
| NEXT (Act 1 cuts 102–112) | Falling — AI generates plates + pieces only | Plates and pieces; no inbetween proposals | Keys, acting, inbetweens, cleanup |
| LATER (Act 2–3) | Low — AI generates pieces only | Single pieces on request (a prop, a texture, an FX element) | Everything else, including plates |
| TARGET | Pieces-only, on request | A helper you call for a piece, not a pipeline you depend on | The whole show, drawn and composited by us |

**The fade is gated, not scheduled:** AI's share falls when the drawn share is
proven — own-eyes gates passing, dps holding, likeness locked. If a cut's drawn
work slips, AI's share does NOT silently rise to cover it; the cut is gated and
the gap is named.

## 4. THE ROUTES (free-first, recorded per drawing)

Routes in priority order (route-switching law: when one is down, switch, never wait):
(a) AI Horde (clean prompts, no "cat" tokens for Valerie); (b) Leonardo (balance
30/150 — check first, spend carefully); (c) Qwen (anonymous hard-capped; may need
HF auth — no accounts, no payment); (d) Kaggle GPU when a slot frees (both slots
held 2026-11-14 — check, do not force); (e) free image-gen tool in `tools/free-image-gen`
(GPU-ready; local CPU PROVEN DEAD — OOM at every size, do not retry).
**No card, no purchase, no new account without the owner's explicit say.**
Every generated piece records its route on the count card.

## 5. AUDIT RULES (the split stays visible)

1. Every drawing file is named with its origin: `*_ai.*`, `*_drawn.*`, `*_ai-drawn.*`.
2. The drawing-count card lists, per layer: total drawings, AI count, drawn count,
   AI+DRAWN count, AI share %.
3. Own-eyes gate EVERY drawing — AI or drawn. A generated piece with garbled text,
   wrong likeness, or a duplicate is rejected and regenerated or redrawn, never passed.
4. Likeness lock binds both paths: Tammy V4 composite (v1 eyes / v2 nose+lips /
   v3 body), never slimmed, skin tone held; Quezada bleached dread tips in every
   drawing; Valerie's eyes never drawn, fangs wherever the mouth shows.
5. The logo is never generated in-video — composited in post from `designs/logo/`.
6. No rejected/unapproved material in either path. A rejected AI piece is dead the
   same as a rejected drawing.

## 6. WHAT THIS LANE PROVES FIRST

The transition (Transition Style One) is the first hybrid proof: the diary, hands,
and photograph are generated pieces + drawn finish; the "coming alive" is drawn.
Its count card is the first AI-share measurement, and it sets the baseline the
fade is measured against.
