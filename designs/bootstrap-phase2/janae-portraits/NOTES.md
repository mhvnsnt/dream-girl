# Phase 2 — Janae's FIRST Horde portrait set (2026-11-11)

Owner order 2026-11-11 10:27 CT: more AI Horde portraits — "some of Janae's photos,
her actual photos, make them into anime Horde portraits… they feel like anime art
covers, posters."

Route: **AI Horde** (connector custom.ai-horde), model **WAI-NSFW-illustrious-SDXL**
— the proven hero recipe. img2img off her ACTUAL photos in `cast-refs/`
(janae-vanenburg-* person photos), 832x1152, k_euler_a, cfg 6, steps 30, karras,
clip_skip 2, denoise 0.45 AND 0.52 per source (the owner's two winning settings),
nsfw:false, censor_nsfw:false. Facebook UI strips cropped off the screenshot
sources before submission (a tighter face-forward re-crop on the GIR shot).

Prompt base = her owner-approved face-of-record spec (aw0qP v6): extreme winged
eyeliner sweeping far out, long dramatic lashes, multiple nose piercings (septum +
studs), cheek dermal piercings, full glossy lips, arched brows, narrower
heart-shaped face with a SHORT SOFT jaw and small rounded chin, deep warm brown
skin never lightened, thick curvaceous body with full soft midsection, tattoo
sleeve, very long stiletto nails. Her hoop earrings and piercings are hers and stay.
Prompt text avoids filter-flag words (the word "nude" returns black censor
placeholders on this route).

Files: 7 sources x denoise {0.45, 0.52} = 14 portraits.
- janae-vanenburg-profile (silver/grey hair close-up — LEAD source)
- janae-vanenburg-face-1 (mirror selfie, wavy black hair)
- janae-vanenburg-mirror (long straight black hair, zip top)
- janae-vanenburg-blue (royal blue straight hair)
- janae-vanenburg-ginger (ginger waves, leopard top)
- janae-vanenburg-gir (GIR green hat, fishnet + corset)
- janae-vanenburg-puffcon (pink bob, on-stage profile with mic — her own resin
  heart buckle reads on the belt in both takes; bonus poster framing)

Lane eye-check verdicts (checked against the source photos, 2026-11-11):
ALL 14 read as HER — the face-of-record features (extreme wing, multi nose
piercings, cheek dermals, glossy lips) carry in every file; deep warm brown skin
held (the ginger pair renders slightly warmer/lighter, matching its source's
lighting — still in her brown range); hoops kept where the source wears them;
no screenshot UI, no text, no censor artifacts in any file. Puffcon pair is the
standout poster of the set. Profile pair (the lead) is the strongest likeness.

No owner approval implied — he gates in the main chat.
Production note: Horde's R2 downloads were flaky late in the run (repeated
IncompleteRead via urllib); the last 8 files were fetched with curl
resume+retry from the status endpoint. All 42 files of this lane (14 here +
28 Tammy expansion) verified decodable, >5KB, none a black censor placeholder.
