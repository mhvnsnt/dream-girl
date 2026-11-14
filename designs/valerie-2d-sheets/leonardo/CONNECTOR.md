# Leonardo.Ai

## Purpose
Use Leonardo.Ai for reference-driven image generation that holds a character's
likeness while changing pose/outfit — the strongest free alternative for
character-sheet work. Character Reference (web app) and image-to-image /
ControlNet (API) are the likeness-holding features.

## Access model (verified 2026-11-13, from Leonardo.Ai docs + pricing)
- **API (this client): PAY-AS-YOU-GO, separate from web-app subscriptions.**
  To get a key: log in to the Leonardo web app → API Access → BUY / TOP UP
  API credit → Create New Key. A top-up is a PURCHASE. No card goes on any
  service without the owner's explicit say. The API key lives in the Secure
  Vault as `LEONARDO_API_KEY`, NEVER in the repo, NEVER in chat.
- **Free tier (150 Fast Tokens/day) is WEB-APP ONLY.** It does NOT cover the
  API. Character Reference is a WEB-APP feature.
- **Character Reference (web app):** in the image generation tool, add your
  master image as image guidance and choose Character Reference. Strength:
  High for close portraits that must match; Mid when you change pose, outfit
  or scene; avoid Low for identity work. Character Reference is not a face
  swap and does not produce a perfect replica every time — expect to discard
  some outputs.
- **Character Reference via API: UNCONFIRMED.** The API supports
  image-to-image (`init_image_id` + `init_strength`) and ControlNet, which
  are the closest API equivalents. Whether the API exposes Character
  Reference directly needs verification with a real API key.
- **Bare-body / NSFW:** Leonardo.Ai's content policy is not confirmed for
  bare-body character sheets. If it refuses, record the refusal plainly and
  move on. Do NOT reword, retry, or bypass a refusal.

## Tooling
- `leonardo/leonardo_api.py` — Python client (stdlib only, no deps).
  - `leonardo_api.py models` — list available models.
  - `leonardo_api.py txt2img PROMPT OUTFILE [WIDTH HEIGHT]` — text to image.
  - `leonardo_api.py img2img INPUT_PNG PROMPT OUTFILE [STRENGTH]` — image
    to image (upload → init_image_id → generate). STRENGTH is the init
    strength (0.35 = keep most of the source; higher = more change).
  - Auth: `LEONARDO_API_KEY` env var. Never pass the key as a flag.
  - Base: `https://cloud.leonardo.ai/api/rest/v1`. Async: POST /generations
    returns a generationId; poll GET /generations/{id} until COMPLETE.
- `leonardo/HOW-TO.md` — how to use Character Reference in the web app
  (free tier) and how to use this API client (when a key exists).

## What it proved / refused (2026-11-13)
- Client built + staged. NOT yet proven on a real generation — no API key
  exists (a key needs a paid top-up; owner decision, no card without his
  say). Free-tier Character Reference NOT yet proven — it needs the web app
  (browser/phone), which this lane cannot operate.
- No bare-body refusal recorded yet (no generation attempted — no key).

## Operating rules
1. Never ask the user to paste a raw key in chat. Keys go in the Secure Vault.
2. Never put a key in the repo, in a file, or in a log.
3. A 401/403 is a question about the request before it is a question about
   the key. Check the key was attached at all before assuming it is wrong.
4. If a generation is refused (content policy), record it plainly and move
   on. Do not reword, retry, or bypass.
