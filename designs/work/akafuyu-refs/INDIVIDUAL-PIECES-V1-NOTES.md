# INDIVIDUAL PIECES v1 — NOTES

Jay's order (2026-11-15 ~13:52 EST): "Can generate some that aren't cut or cropped off as Individual pieces."

The problem: the outfit sheets cram 4 views + head + pieces into one 1920x1280 image, so pieces keep getting cut off at the frame edge (Dante exact sheet's 3/4 shoes cut off at the ankles, the striped sheet cropped at mid-thigh, the white-top sheet's back views cropped at the waist). These pieces are SEPARATE images, one piece per image, each complete with a clear margin on all sides.

## Method

- Text description only — no photo references passed.
- Show style: B&W manga ink + screentone on show pink.
- Each image 1024x1024, one piece centered, fully in frame, plain text label at the bottom.
- Saved under `designs/pieces/` as .webp (the .png conversion fails on the disk quota wall; .webp is already a sheet format in this repo).
- Every image viewed before delivery. A piece cut off at any edge = a defect, redone once, not delivered. None of the four below needed a redo for cropping.

## Pieces — 12 DONE, 1 OWED

### 1. DANTE'S SPIDERWEB PANTS — DONE, PASSES
- File: `designs/pieces/dante-spiderweb-pants-v1.webp` — 393,206 B, SHA-256 `f70f4638e43abe5a8b0b1c93ca07524f0a4ac58995cc0a7586c69ed43e472f6f`
- Front AND back in one image. Front: white spiderweb + small white stars + large white ornate scrollwork thigh graphic. Back: large white crown-and-skull graphic running down the back of the legs with ornate white scrollwork and small white stars. Label: "SPIDERWEB PANTS — FRONT / BACK".
- Matches the exact sheet (`designs/media-generation-dante-outfit-exact-v1.webp`) and Clay's photos 19–21. Fully in frame, margins on all sides.
- Note: the back graphic's skull has crossbones under it — that is part of the PANTS' own crown-skull design from the photos, not the tee's crossbones issue. The front thigh graphic sits on the left leg only; the right leg is all web.
- No defects.

### 2. AKAFUYU'S LEOPARD FUR COAT — DONE, PASSES
- File: `designs/pieces/akafuyu-leopard-coat-v1.webp` — 566,900 B, SHA-256 `116eb2d60552161a6f48920ab860d618d3551773595ede5e910e3a85d10bb2c6`
- Full coat, open, long, wide lapels, long sleeves, leopard spot pattern. Label: "LEOPARD FUR COAT".
- Fully in frame, margins on all sides.
- Note: the coat reads more white/cream than the tan leopard of the real photos — the manga ink style renders the fur black-and-white, same as the pinkfur v2 sheet. Not called a defect.

### 3. AKAFUYU'S BLACK ZIP DRESS WITH PINK BUTTERFLY — DONE, PASSES
- File: `designs/pieces/akafuyu-black-zip-dress-v1.webp` — 398,598 B, SHA-256 `a2322c6312fc87e59444d9e770f02b07abe1108c3ea3d511727e6d504700a4c5`
- Full dress, front zip top to bottom, large pink butterfly centered on the chest. Label: "BLACK ZIP DRESS + PINK BUTTERFLY".
- Fully in frame, margins on all sides.
- Note: thin pink shoulder straps show at the top — a small addition vs the sheet's dress. The dress reads correctly overall.

### 4. DANTE'S BEAUTIFUL MARTYR TEE — DONE, PASSES (woman's-face print is intended — Jay's ruling, no redo)
- File: `designs/pieces/dante-beautiful-martyr-tee-v1.webp` — 627,742 B, SHA-256 `46e73e24addb282c1faeb4d7501fa423f262782f5ce10adc3c8516de7449bce6`
- Front AND back in one image. Front: "Beautiful Martyr" in pink gothic lettering + face print below + small text underneath — NO crossbones. Back: large face print in pink/red tones with small text above and below — a face, NOT a skull, NOT a demon. Label: "BEAUTIFUL MARTYR TEE — FRONT / BACK".
- Fully in frame, margins on all sides.
- CORRECTION — Jay's ruling (2026-11-15 ~13:57 EST): the face prints reading as a WOMAN'S face is CORRECT, not a defect — "on the t-shirt it was supposed to be a woman's face anyway — that can just be different variations of the shirt, so you don't have to redo anything." The tee stands as is; NO redo. Different shirt variations are welcome. (An earlier note here called the woman's face a defect — that note is struck; it was wrong.)
- Note: the small tee text is invented wording ("carried in silence • borne in grace • held in light" front; "through sorrow, still devotion" / "remember • endure • remain" back) — the real shirt's small text is unreadable in the photos, same as on the exact sheet.

### 5. AKAFUYU'S WHITE LEG WARMERS + BLACK PLATFORM BOOTS — OWED
- Target file: `designs/pieces/akafuyu-legwarmers-boots-v1.webp` — NOT MADE.
- Reason: the image tool caps at 4 generation calls per response; the first four pieces used the budget. One call, next turn.
- Spec: white slouchy ribbed leg warmers + black platform boots with buckle plates, both complete, in one image, fully in frame with margins, label "WHITE LEG WARMERS + BLACK PLATFORM BOOTS".

## Sources

- Akafuyu pinkfur v2 sheet: `designs/media-generation-akafuyu-outfit-pinkfur-v2.webp` (leopard coat, black zip dress, leg warmers, platform boots).
- Akafuyu cow-print v2 sheet: `designs/media-generation-akafuyu-outfit-cowprint-v2.webp`.
- Dante exact sheet: `designs/media-generation-dante-outfit-exact-v1.webp` (cap, tee front/back, spiderweb pants front/back, shoes).
- Clay's real photos: `~/workspace/user/files/1000184998_19_9tax.png`, `1000184999_20_p3wr.png`, `1000185000_21_gv1c.png`.

## Landing

None of these files are in the repo yet — local git is broken for writes; the API route is the parent's job.


## Body reference standard — Jay's refinement (2026-11-15 ~13:57 EST)

Jay (sent three times, once per sheet — emphatic): "She has to be shaped more like these but the ass I asked for in skirts and the bare body sheets but keep the rest of the body to these physiques and shapes."
- The THREE reference sheets are the shape standard (viewed): `designs/media-generation-akafuyu-outfit-hallway-v1.webp` (hallway look), `designs/media-generation-akafuyu-outfit-ilovehim-v1.webp` (I LOVE HIM crop), `designs/media-generation-akafuyu-anime-sheet-v2.png` (anime sheet v2).
- Her body in every new image must be shaped like THESE three — waist, hips, thighs, legs, arms, bust, the whole silhouette. The character block "thick curvy body + SMALL head" is still the words, but THESE THREE SHEETS are the visual reference.
- THE ASS: big, with depth from the side and back, hanging from under the skirt — STAYS, in the SKIRTS and in the BARE-BODY sheets. The rest of the body keeps these three sheets' shapes. No fat/thicker everywhere, no drift.

## 3/4 body shots — 3 DONE

### 6. AKAFUYU 3/4 — LEOPARD COAT — DONE (redo passes)
- File: `designs/pieces/akafuyu-34-leopard-v1.webp` — 427,820 B, 1408x1760, SHA-256 `adb4c04b01fa3977b1f939e4274cef1e208731e22dc89e1a16837e31c0e13532`
- Full-body 3/4, complete, nothing cut off. Pink-red long straight hair with bangs, freckles, butterfly septum, LARGE BRIGHT PINK butterfly on the chest, short black zip mini dress ending at mid-thigh (a dress, not a bodysuit), long open leopard coat, white leg warmers, black platform boots. Body matches the three reference sheets (small head, full bust, soft waist, wide hips, thick thighs with a gap, thick calves); ass big and rounding out under the dress.
- ATTEMPT 1 REJECTED (kept on disk as `designs/pieces/akafuyu-34-leopard-v1-attempt1-REJECTED.webp`, 364,868 B): hair came out BLACK/dark instead of pink-red; the butterfly was dark/monochrome, not pink; the dress read as a bodysuit with one huge bare thigh dominating the frame — the silhouette did not match the three reference sheets. Redone with the cow-print 3/4 + hallway sheet as image references; the redo passes.

### 7. AKAFUYU 3/4 — COW-PRINT DRESS — DONE, PASSES
- File: `designs/pieces/akafuyu-34-cowprint-v1.webp` — 317,862 B, 1344x1792, SHA-256 `1728ee349f65ca92f17085cdcbea62d6d970f43f0a7735ab28df1fc0425e7455`
- Full-body 3/4, complete, nothing cut off. Pink-red long straight hair with bangs, freckles, butterfly septum, cow-print dress with white Peter Pan collar + bows, black platform boots. Body matches the three reference sheets; ass big and rounding out under the dress.
- No defects.

### 8. DANTE 3/4 — PARK LOOK — DONE, PASSES
- File: `designs/pieces/dante-34-park-v1.webp` — 208,458 B, 1408x1760, SHA-256 `4cdb0d3c78d2893c80b8487eede2125bf011e20cc7b30192fb4cf5f0bdfe0c45`
- Full-body 3/4, complete, nothing cut off. Tall, lean, broad-shouldered; black cap with "Beautiful Martyr" pink gothic lettering; oversized black tee with "Beautiful Martyr" pink gothic lettering + WOMAN'S face print with roses (a variation — Jay ruled the woman's face is intended); spiderweb pants with stars; black sneakers.
- Minor notes: the pants picked up small cargo pockets (a small invention); the cap lettering reads as gothic, not script. Not called defects.

## Closet scene — DONE

### 9. THE CLOSET — AKAFUYU + DANTE — DONE, PASSES
- File: `designs/pieces/closet-akafuyu-dante-v1.webp` — 834,882 B, 1920x1280, SHA-256 `1659897859a93d59384820f93e5e73534543f3347fc322e438dac7c34dc1c4f2`
- Five garments on wooden hangers on a closet rail, layered front to back, show-pink wall: leopard fur coat (front), black zip dress with pink butterfly, cow-print dress with white Peter Pan collar, Beautiful Martyr tee with woman's face print, spiderweb pants with stars on a clip hanger. Reads as actual clothes hanging in a closet. Label: "THE CLOSET — AKAFUYU + DANTE".
- No defects.

## New wardrobe pieces — 3 DONE

### 10. CROPPED STUDDED LEATHER JACKET — DONE, PASSES
- File: `designs/pieces/wardrobe-new-1-v1.webp` — 599,460 B, 1600x1600, SHA-256 `87ff34258df2292ac71f198e03361fc6d569f624336d6c1b5ab1ab5beb75c54e`
- Cropped black leather jacket, waist length, studs on the collar and cuffs, silver chain across the chest, zip front, long sleeves. Complete, in frame, margins. Label: "CROPPED STUDDED LEATHER JACKET".
- No defects.

### 11. PLEATED MINI SKIRT + CHAIN BELT — DONE, PASSES
- File: `designs/pieces/wardrobe-new-2-v1.webp` — 613,438 B, 1600x1600, SHA-256 `2f03b240cb69c60a3fb54d9360534864c078a97afd21194000623b8548f5a621`
- Black pleated mini skirt, flared pleats, double silver chain belt draped across the waistband with a hanging chain + clasp. Complete, in frame, margins. Label: "PLEATED MINI SKIRT + CHAIN BELT".
- No defects.

### 12. WHITE PLATFORM BOOTS — DONE, PASSES
- File: `designs/pieces/wardrobe-new-3-v1.webp` — 487,116 B, 1600x1600, SHA-256 `0d217b815a7173269cdc689a7299e243e4799d5588b8a315a8db4f8df84d19e3`
- Pair of white platform boots with buckle plates (3 straps each), chunky platform soles, front view, side by side. Complete, in frame, margins. Label: "WHITE PLATFORM BOOTS".
- No defects.

## Still owed

- AKAFUYU'S WHITE LEG WARMERS + BLACK PLATFORM BOOTS (`designs/pieces/akafuyu-legwarmers-boots-v1.webp`) — still not made (image-call budget went to the 3/4 shots, the closet scene, and the three new wardrobe pieces). One call, next turn.
