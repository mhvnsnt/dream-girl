# OpenArt in the Dream Girl pipeline — what it is, where it slots in, how to run it

Owner order 2026-11-11 19:55 CT: he saw a YouTube video about making anime
with AI using OpenArt, it looks good and fully generative, and ordered it
incorporated into the pipeline and wired up with everything else — while
KEEPING the Blender / Grease Pencil work. The point: use as much generative
stuff as possible to fill the gaps and speed up, because progress is too slow.
Researched + wired 2026-11-11 (lane 75962e55). Status: CLI installed and
verified; account sign-in + live test PENDING (needs a browser task — see
"First run" below). Nothing in this doc is claimed as tested that wasn't.

## What OpenArt actually is (verified, not marketing)

- openart.ai — all-in-one AI creation platform. Launched 2022 by former
  Google engineers (Coco Mao, CEO; John Qiao, CTO), San Francisco. ~8M
  monthly users. 100+ image + video models in one workspace, one credit pool.
- Models on the platform (verified on its own pages): GPT Image 2, Nano
  Banana Pro / Nano Banana 2 / Nano Banana 2 Lite, Kling 3 Omni, Seedance
  2.0 / 2.5, Veo 3.1, Sora 2, Wan 2.7, Seedream 5.0 Pro, Grok Imagine,
  MiniMax Hailuo, FLUX, SDXL, Qwen Image 3.
- **AI Consistent Characters:** build a character from reference images or a
  text brief, save it to the library, tag/reuse it in every later generation.
  Locks face, outfit, and visual identity across a full chapter. This is the
  feature that matters most to us — it is the same problem as our likeness
  lock, solved as a first-class feature instead of a prompt hack.
- **Edit Image / Magic Brush:** upload an image, paint a mask over one
  region, type what should be there, regenerate only that region. Also
  inpainting, outpainting, and Blend Board (fuse up to 4 images into one).
  Multi-reference input up to 5 images, each tagged by role (subject, style,
  pose). Image Guidance / ControlNet / Sketch-to-Image. Face + anime
  enhancement, 2x/4x upscaling.
- **One-Click Story / Story mode:** one prompt becomes a multi-scene
  animated video (Music Video, Explainer, Character Vlog, ASMR templates).
  This is what the YouTube video shows.
- **Director:** chat-directed video — lay out the storyboard, shape each
  shot in plain language, multi-scene video up to 5 minutes, Smart Shot
  plans 3–5 cinematic cuts first so you approve the framing before spending
  credits, voiceover + SFX + lip-sync, consistent characters + art style
  held across scenes.
- **AI Shorts Generator:** 9:16 shorts with captions, voice, music, up to
  3 minutes. Restyle Video presets: Ghibli, Japanese Anime, Rick and Morty,
  claymation, Retro Pixel Art.
- **OpenArt Worlds:** generate a persistent 3D environment from a prompt or
  reference images, navigable, place characters inside it, export the
  environment to specialized 3D tools. This is the bridge to Blender — a
  set built generatively, then finished in our rig.
- **No public REST API.** Verified three ways (TechBullion, experiment.com,
  APIs.io): "No public API. Developers can't build on top of OpenArt or
  automate workflows externally. Everything runs through the web interface."
  One third-party "API guide" (codeandcoffe.com) invents an endpoint
  (`api.openart.ai/v1/generate/image`) and model names that don't exist —
  disregarded. The programmatic routes are MCP and CLI (below), not REST.

## How it connects: MCP + CLI (the two real wires)

No API key exists for OpenArt. Both routes use OAuth sign-in on the owner's
Google account (standing sign-in approval: Google fmmg.mars@gmail.com first).

### MCP server — the conversational route

- Server: `https://mcp.openart.ai/mcp` (OAuth 2.0, PKCE + Dynamic Client
  Registration, scope `full_access`). Works with Claude, ChatGPT, Cursor,
  Hermes, any MCP-compatible client. One connection = every model, one
  credit pool, one shared library.
- Setup: in the agent, add a custom connector with that URL, sign in with
  the OpenArt account, turn it on in chat. No key to create, rotate, or
  store. Through MCP the agent can: generate images/video, animate a still,
  place a subject in a new scene (Element-to-Video — the character-consistency
  move), reuse library assets as start frames / style references, run Smart
  Shot and preview the shot plan before generating, check credit balance and
  quote a batch before running it.
- MCP is included on PAID plans starting at Starter ($14/mo). It is NOT on
  the free plan (OpenArt's own blog). A third-party page claiming "free MCP"
  conflicts with OpenArt's own docs — go with OpenArt's.

### CLI — the pipeline / batch route

Official CLI, installed + verified on this VM 2026-11-11 (openart 0.1.1,
linux/amd64, `~/.local/bin/openart`; install script inspected first — clean,
SHA-256-verified download from GitHub `OpenArt-AI/cli`).

- Install: `curl -fsSL https://raw.githubusercontent.com/OpenArt-AI/cli/main/install.sh | sh`
- Auth: `openart login` (opens a browser tab for OAuth approval) — OR a
  personal access token via `OPENART_TOKEN` env var (create it in the
  OpenArt dashboard after signing in; store it in the Secure Vault, never in
  a file or chat).
- `openart account` — plan, credits, email.
- `openart model list` — model ids available to your account.
  `openart model cost --model <id>` — credit cost before you generate.
  `openart model form <model> <mode>` — input schema for a model + mode.
- `openart upload add <file>` — upload a reference file, prints its URL.
  `openart upload list` — your uploaded reference assets.
- Generate an image (text-to-image, or img2img when `--image` is passed):
  `openart generate image "<prompt>" --model <model-id> --image ./ref.jpg -o ./out/`
  `--image` is repeatable (multiple references). A local file is uploaded
  automatically; a CDN URL is used as-is.
- Generate a video (text-to-video, or image-to-video when `--image` is
  passed as the start frame):
  `openart generate video "<prompt>" --model <model-id> --image ./frame.jpg --duration 8 --aspect-ratio 16:9 -o ./out/`
  Raise `--timeout` for slow models (default 5m). `--async` submits and
  prints the history id; follow with `openart creation wait <id>`.
- `--json`, `--compact`, `--plain`, `--dry-run` (print the request without
  calling the API), `--no-input`, `--timeout`, `--project`, `--workspace`
  are available on every command. The CLI is the route for loops and batch
  jobs ("rendering fifty variations in a loop or wiring generation into a
  pipeline"); MCP is the route for one asset at a time inside a conversation.
  Both can be used on the same account.

## Where OpenArt slots into OUR pipeline (the map)

Blender / Grease Pencil stays the rig and animation core. OpenArt fills the
generative gaps around it — it never replaces the rig, the owner eye-gate,
or the likeness lock. Every OpenArt output is gated the same way as every
other output: own-eyes full frame + zoom, against the real photo + the sheet
of record, before it lands. Nothing ships on OpenArt's word.

| Stage | OpenArt tool | Model (first choice) | Notes |
|---|---|---|---|
| Character sheets, CLOTHED (Tammy wardrobe, Valerie clothed v2, Janae) | `generate image` img2img on the real photo | Nano Banana Pro (40 cr) or GPT Image 2 (5 cr low) | Upload the real photo as `--image`; prompt describes the EDIT, never a from-scratch description. Same rule as Gemini: the head/body comes from her real face, never a typed description. |
| Base-body heads, Valerie v3 (front + 3/4) | `generate image` img2img on real-photo head crops | Nano Banana Pro | TEST PENDING — see "First run". Likely refused (below). The built-in heads already PASS; OpenArt is the second generative route for these. |
| Back-gap inpaint (Valerie clothed back v4, y551–593) | Edit Image / Magic Brush in the web UI, or CLI img2img | Nano Banana Pro | TEST PENDING. The built-in edit REFUSED this inpaint (integrity check, 19:46 CT). OpenArt may refuse the same way — the gap sits on a bare buttock. Try it; if it refuses, record the exact refusal and stop. |
| Storyboard panels (EP1 Acts 1–2 top-up; Act 3 is 10/10) | Consistent Characters + `generate image` | Nano Banana Pro / Kling Omni | Lock Tammy + Quezada + Ozzie as Characters once, then generate panels with the cast held. Panels are DRAWN MANGA PANELS (images) — same standard as Act 3 (built-in went 7/7). |
| Cut animation / motion tests | Director / Smart Shot / image-to-video | Seedance 2.5, Kling 3 Omni | Animate a finished panel or still into a 5–8s clip. Whole-figure motion, silent clips, voices laid in post (same as the Wizard Gang rule). A clip is a MOTION TEST, not an episode — real anime is drawings per second, still-image panning/zooming is BANNED as episode content. |
| Backgrounds / sets | OpenArt Worlds | (Worlds) | Generate the set (Quezada's room, diary paper world) as a persistent 3D environment, export to Blender, finish + light it there. Replaces hand-built placeholder sets, not the rig. |
| Quick fixes | Edit Image / Magic Brush | (any) | One bad hand, one wrong expression, one seam — fix the region, don't regenerate the whole image. This is the sanctioned fix for the S7-style defects (generative, not PIL painting — owner rule 19:44 CT). |

## Cost, credits, limits (read off OpenArt's own pricing page, 20 Oct 2026)

- Free: $0. 40 one-time trial credits, last 7 days, no card. Output is
  WATERMARKED, NON-commercial, public by default, and free creations are
  DELETED after 7 days. Free gets image tools only — NOT video, audio,
  characters, or One-Click Story. A small daily free credit allowance for
  basic image generation exists after the trial (per OpenArt's own pages).
  40 credits ≈ 8 low GPT Image 2 images, 2 Nano Banana 2 images, or 1 Nano
  Banana Pro image. The free tier is a TEST window, not a production route.
- Starter: $14/mo ($13 annual). 4,000 credits/mo. 13 consistent characters,
  5 One-Click Stories, 8 parallel generations. Watermark-free. NO commercial
  use. MCP + CLI + Director included.
- Plus: $34/mo ($27 annual). 12,000 credits/mo. Commercial use YES. This is
  the first tier that can legally sell anything made on it.
- Pro: $56/mo ($44 annual). 24,000 credits/mo. 80 characters, 34 stories,
  32 parallel. Best value per credit.
- Wonder: $240/mo ($175 annual). 106,000 credits/mo.
- Per-model credit costs (OpenArt's own formulas): GPT Image 2 low 1K = 5;
  Nano Banana 2 1K = 20; Nano Banana Pro 1K/2K = 40, 4K = 80; Nano Banana 2
  Lite = 15 flat; Kling 3.0 5s 720p silent = 125, with audio = 175; Seedance
  2.0 5s 720p = 400, 1080p = 1,000; Seedance 2.5 5s 720p = 650; Veo 3.1 8s =
  1,080, Fast 8s 720p = 280, Lite 4s = 80; Hailuo 2.3 6s = 150; FLUX 3 video
  5s 720p = 600. Director ≈ 2,000 credits per minute of video. Failed
  generations are refunded in most cases. Monthly credits expire at reset;
  add-on credits ($15/mo per 5,000, Plus/Pro/Wonder only) roll over and are
  spent first.
- **No card on any service without the owner's explicit say (standing
  rule).** Starter/Plus/Pro/Wonder all need his approval before anyone pays.
  The free tier is the only thing usable without asking him. Do not present
  him a purchase list — the rule is: free first, and a paid tier only on his
  explicit call.
- Custom model training (personalized models / LoRA-style): the old version
  retires 16 Nov 2026 and training had not yet moved to the new workspace as
  of 20 Oct 2026 — treat it as UNAVAILABLE until OpenArt says otherwise.
  Character consistency (the feature we need) is NOT training — it works
  from reference images and is available.

## What OpenArt CAN'T do (honest limits — read before promising anything)

- **It will probably refuse the bare-body base work.** Its image models are
  the same Google / OpenAI models with the same safety filters. AI Studio
  refused the Valerie v3 front prompt twice as "Prohibited content"
  (19:46 CT); the built-in edit refused the back-gap inpaint and the
  clothed-v2 whole-sheet edit (integrity check). OpenArt has NOT been tested
  on this content — do NOT claim it solves the bare-body problem until the
  test below returns an image. If it refuses, that is a real finding, not a
  failure to try.
- **The YouTube video does not show a full anime pipeline.** It shows
  One-Click Story: one prompt → a multi-scene animated short with consistent
  characters, aimed at YouTube Shorts. That is real and useful for our
  storyboard / shorts / motion tests. It is NOT real drawn anime per second,
  NOT a rigged 2D puppet, NOT a base-body sheet. The Blender / Grease Pencil
  rig stays the show's core for exactly that reason.
- **Free tier is not production.** Watermarked, non-commercial, deleted
  after 7 days, no characters / video / Director. Any keeper made on free
  credits must be re-generated on a paid tier (or another route) before it
  ships — a free-tier keeper is a proof, not an asset.
- **No REST API.** Automation goes through the CLI (scripts, batch) or MCP
  (agent conversation). A lane that needs a plain HTTP endpoint must use
  fal.ai or the Gemini API instead (see "Next tools").
- **Credit costs are per-attempt, not per-keeper.** A shot that takes 4
  tries costs 4x the table rate. Budget attempts-per-keeper, not keepers.
- **Model training is currently unavailable** (see above). Do not plan a
  LoRA workflow on OpenArt until it returns.

## First run — exact test spec (PENDING, needs a browser task)

The subagent that wrote this doc cannot sign in (no browser access). The
parent runs this in one browser task. Sign in to openart.ai with Google
fmmg.mars@gmail.com (standing sign-in approval — Google first, never ask the
owner to sign in). No card. Then:

**Test A — Valerie v3 front head (first choice, the pipeline's real need).**
In the OpenArt web UI (Create Image), select Nano Banana Pro, upload the
real photo `~/workspace/user/files/1000183617_46_2c3c.jpg` (Frame 4, outdoor
bikini portrait — her real photo) as the reference, and run a one-turn edit
with the qrgon FRONT prompt (verbatim from
`~/workspace/_valerie-sheet-20261111/CHECKPOINT-V3.md` — front-load the
1:4 face-to-hair ratio, tiny compact head recessed in a massive 3B afro,
wide fleshy nose, pillowy lips, yaeba fangs, slender neck, 2.1:1
waist-to-hip; hardened negative, no "shonen anime", no "slim face, narrow
jaw"). Source ban: NEVER v1/v2 or any warp of them. If it returns an image,
download it, report the path + dimensions, and gate it zoomed (head size,
face width vs hair, nose, lips, fangs, neck) before calling it a pass. If it
refuses, record the EXACT refusal text and stop — do not reword, do not
retry, do not switch models to dodge the filter.

**Test B — Tammy storyboard panel (fallback if A refuses).** Lock Tammy as
a Consistent Character from her V4 sheet of record
(`designs/tammy-wardrobe7-fishnet-cap-v4.png` on main), then generate one
EP1 Act 1 storyboard panel (P-017, the next owed panel) with her held
consistent. Download it, gate it zoomed (face, outfit, style), report
path + dimensions. This proves the character-consistency workflow even if
the bare-body route is closed.

**Test C — CLI login (same browser task, 2 minutes).** After the web
sign-in, run `openart login` on the VM (the browser task approves the OAuth
tab), then `openart account` and `openart model list` and report the plan,
credit balance, and the model ids available. That wires the CLI for all
future lanes — no more manual web generations for batch work.

Report back: which test ran, the exact output path(s) + dimensions, the
gate verdict (own-eyes), the exact refusal text if any, and the plan +
credit balance. The lane that gates it does NOT claim a pass it didn't
verify by looking.

## Current status (2026-11-11 19:58 CT)

- Gemini API key is VALID (verified 19:49 + 19:50 CT, list-models clean).
  Route-switch lane e2b910fa is running BOTH the Gemini API one-turn edits
  AND the open-source GPU route (Lightning first, Qwen-Image-Edit / FLUX
  Kontext) in parallel. OpenArt is a THIRD route, not a replacement for
  either — it covers the clothed / storyboard / video gaps the other two
  don't, and its character-consistency feature is the one neither of them
  has as a first-class tool.
- The old pipeline doc (`UNCENSORED-IMAGE-PIPELINE.md`) says "Gemini API
  connector: dead (revoked key, 403)" — that is STALE since 19:49 CT. It
  also documents the Horde + WAI-NSFW route, which the owner BANNED for
  Valerie + spicy on 19:09 CT. OpenArt does not replace that route for
  uncensored base bodies (likely refused — see limits); the uncensored route
  for base bodies remains an open gap, owned by the route-switch lane.

## Next tools worth wiring up (researched, evidence-backed)

1. **Leonardo.Ai** — the strongest next wire-up. Free tier is 150 Fast
   Tokens PER DAY (resets daily — genuinely usable, not a 7-day trial).
   Character Reference (Low/Mid/High strength) + Elements custom LoRA
   training (10–20 images) + Consistent Character Engine (inference-time,
   no retraining, Phoenix 2.0, Feb 2026). Models include Anime XL, FLUX.1
   Kontext, Nano Banana Pro/2, Seedream 5.0, GPT Image 2.5, Lucid Origin.
   Image Guidance (style / content / character refs, ControlNet pose/depth).
   Production REST API (Creative Engine API: text-to-image, image-to-image,
   image-to-video, editing, training, upscaling) — pay-as-you-go from $9/mo
   (3,500 credits) / $5 credit, separate from app plans. App plans
   $12/$30/$60 mo. Free images are public; paid = full ownership. Caveat
   (their own docs): Character Reference "is not intended as a face swap
   feature and does not produce a perfect replica every time. Expect to
   discard some outputs." Best for: character-consistent anime sheets +
   storyboard panels, with a REAL API for automation. Wire up after OpenArt
   proves out.
2. **fal.ai** — the API-first route for when a lane needs a plain HTTP
   endpoint. 1,000+ models behind one REST API. Pay-per-use, prepaid
   credits, no monthly subscription, no permanent free tier (a signup trial
   credit may exist — verify at signup). Flux Kontext Pro $0.04/image
   (in-context editing, character consistency), Kontext Max $0.08, Qwen
   Image $0.02/megapixel, Qwen Image Edit $0.03/MP, Seedream V4 $0.03/image,
   Nano Banana $0.0398/image. FLUX.2 Pro Edit takes up to 9 reference
   images. LoRA trainers (Flux $5/1,000 steps, Qwen $2/1,000). You only pay
   for successful outputs. Also has an MCP server + CLI. Best for: scripted
   img2img edits in the pipeline (the exact job OpenArt's CLI does, but as
   HTTP calls a lane can make directly). Needs an API key via the Secure
   Vault; no card without the owner's say.
3. **Runway MCP** — Runway shipped its own MCP server (May 2026), the same
   pattern as OpenArt's: generate images + video from inside an agent chat.
   Gen-4 video + Aleph (edit video with a prompt). Worth wiring if OpenArt's
   video (Director / Seedance / Kling) disappoints on our cuts, or as a
   second video route. Not yet deep-researched — next after Leonardo.

## Sources (all read 2026-11-11)

- openart.ai — AI Anime Generator, AI Anime Video Generator, AI Shorts
  Generator, AI Animation Generator, homepage (features, models, Worlds,
  Director, Smart Shot).
- openart.ai/blog/generate-ai-videos-from-claude-with-openart-mcp/ — MCP
  server URL, setup, model list, plan gating (MCP from Starter).
- i18n.openart.ai/blog/mcp-vs-cli-ai-image-video-generation/ — MCP vs CLI,
  install command, exact CLI examples, `openart model list/cost`.
- voyager.so/blog/openart-pricing — plans + per-model credit costs, read off
  openart.ai/pricing 20 Oct 2026.
- apis.io/providers/openart/ — "does not publish a conventional REST API",
  MCP server at mcp.openart.ai/mcp, OAuth 2.0.
- techbullion.com, experiment.com — "No public API", pricing, cons.
- aiblogfirst.com, freevisuals.net, aimagic.fun, aitrendtool.com — free tier
  (40 credits / 7 days), plan prices, commercial-use gating.
- ainycity.com, toolify.ai — Magic Brush / inpainting workflow, 1 cr per
  1024 image, 4 cr per 2048.
- gist.ly — "Create Animated Stories with AI in Minutes" (the YouTube video
  workflow: One-Click Story, consistent characters, Shorts).
- aidiscoverr.com, aiunpacking.com, iimagined.ai, aibirdview.com — Leonardo
  pricing, Character Reference, Elements, Consistent Character Engine, API.
- fal.ai/learn/tools/flux-vs-qwen-image, modellix.ai, aireiter.com,
  beri.net — fal.ai pricing, Kontext/Qwen rates, pay-per-use, no free tier.
- `openart --help`, `openart generate image --help`,
  `openart generate video --help`, `openart model --help`,
  `openart upload --help` — run on this VM 2026-11-11 (CLI 0.1.1).
- `~/workspace/_valerie-sheet-20261111/CHECKPOINT-V3.md` — qrgon prompts,
  anchors, source ban, method rules.
