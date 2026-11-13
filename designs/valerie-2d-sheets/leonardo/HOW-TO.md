# Leonardo.Ai — HOW-TO for Dream Girl character sheets

## Free tier: Character Reference in the web app (150 tokens/day, no card)
This is the path that works TODAY with no purchase. It needs the web app
(browser or phone) — it cannot be driven from this VM's command line.

1. Open https://app.leonardo.ai and sign in (Google sign-in works).
   You start on the Free tier automatically: 150 Fast Tokens per day.
2. Open Image Generation.
3. Add your master image as image guidance:
   - Use ONE of Valerie's 3 approved portraits as the master:
     `designs/valerie-portraits/valerie-portrait-1-front.jpg` (full body),
     `valerie-portrait-2-closeup.jpg` (face + teeth),
     `valerie-portrait-3-catpaws.jpg` (face + teeth).
   - Choose **Character Reference** as the guidance type.
4. Set the strength:
   - **High** for close portraits that must match the face.
   - **Mid** when you change pose, outfit, or scene (use this for the
     turnaround views — front, 3/4, side, back).
   - Avoid **Low** for identity work.
5. Prompt for the view you want, e.g. for the back view:
   "full body back view, nude bare body, anatomically complete, very large
   round buttocks, thick thighs, wide hips, big voluminous curly black hair,
   deep warm brown skin, thick curvaceous body, plain light grey background,
   head to feet, arms at sides, neutral pose"
   For a view where the mouth shows, add: "mouth open in a smile showing
   white teeth and pointed vampire yaeba fangs, eyes covered by hair, eyes
   never drawn".
6. Generate. Expect to discard some outputs — Character Reference is not a
   face swap and does not produce a perfect replica every time. Keep only
   the generations that match the portraits (curly hair, teeth, skin, body).
7. If Leonardo refuses a bare-body prompt, record the refusal plainly and
   stop. Do not reword it to get around the refusal.

## API: this client (needs a key — a paid top-up, owner decision)
The API is pay-as-you-go and separate from the web-app free tier. A key
needs a top-up (a purchase). No card without the owner's explicit say.

1. Get a key: Leonardo web app → API Access → top up API credit → Create
   New Key. Put the key in the Secure Vault as `LEONARDO_API_KEY`.
2. List models: `LEONARDO_API_KEY=... python3 leonardo_api.py models`
3. Text to image:
   `LEONARDO_API_KEY=... python3 leonardo_api.py txt2img "PROMPT" out.png`
4. Image to image (closest API equivalent to Character Reference):
   `LEONARDO_API_KEY=... python3 leonardo_api.py img2img portrait.png "PROMPT" out.png 0.35`
   STRENGTH 0.35 keeps most of the source; higher changes more.
5. Character Reference via API is UNCONFIRMED. If the API exposes it, add
   it to the client and record the proof here.

## For Valerie's sheets specifically
- Likeness source: the 3 approved portraits (above). NOT the rejected
  v1/v2 sheets, NOT the rejected R2 views — never use rejected images as
  references.
- Physique source: the r2 videos (cuts/valerie-007 — rooftop, mission,
  walkaway) + the real back photo (cast-refs/zurihart-milk-reel-back.jpg).
- Canon gate for every generation: big curly black hair covering the eyes;
  eyes NEVER drawn; mouth shows white teeth + pointed yaeba fangs; deep
  warm brown skin held; thick body, never slimmed; slim face (NOT the
  rejected fat head/fat face).
- Sheet layout follows Janae's full sheet
  (designs/janae-basebody-full-sheet-v1.jpg): 4-view bare turnaround
  (FRONT/3/4/SIDE/BACK) + Panel 01 head/face plates + Panel 02 modular
  hair layers + Panel 03 deconstructed rig pieces.
