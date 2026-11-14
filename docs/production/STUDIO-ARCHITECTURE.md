# DREAM GIRL — FULL-STACK PRODUCTION STUDIO ARCHITECTURE

**Status: v2.8 — 2026-11-11 ~22:31 CT.** Living doc. Owner vision 19:59 CT:
OpenArt is pretty much what he's been trying to create — but FULL STACK,
with everything we have going, pulled in and wired up to everything, kept
expanding. This doc is the map of that studio: every stage, the tool(s)
wired in for it, the exact command/API/route, its cost/credits/limits, and
the gaps still open. **Licence never gates a pull-in** (standing rule):
licence + source are logged honestly next to each item, but no gap is left
open on licence grounds. This is a private repo; tools are pulled in and
made to work. Nothing here is claimed without its proof (see
`docs/production/STUDIO-TOOLCHAIN.md` for the DCC proof table).
**v1.4 adds §10 — the production method (storyboard = full drawing set,
owner order 21:44 + 21:46 CT) + §4f (Wan 2.2 FLF2V status).**
**v1.5 adds the Opening expansion (owner order 21:52 CT — whole Opening,
842 drawings / 830 inbetweens) + the delivery gate (owner order 21:54 CT —
first couple for CUT 000A, owner confirms movement, then couples of 2–3).**
**v1.6 adds the long-term vision (owner 21:59 CT — generated frames build
the show now; authored art carries it) + the delivery fix (report each
couple the moment it is gated, no batching) + the stale-clone lesson
(lanes fetch origin / use the real panels).**
**v1.7 adds the rotation-frames fix (owner correction 22:01 CT — the
L-07 → L-08 180-degree turn needs 3 rotation inbetweens, no jumps) +
the frame-bookkeeping rule (owner order 22:02 CT — the frame map is the
single source of truth; insertions go exactly where told; resume from
the latest frame after the inserted ones).**
**v1.8 adds the L-08 replacement (owner correction 22:05 CT — old L-08's
spine dominated and read as pages; regenerate as a 3/4 front view; then
resume from L-10).**
**v1.9 adds the likeness standard (owner direction 22:08 CT — every
likeness traces back to an approved portrait/sheet or it does not ship)
+ the intro visual language (B&W manga + pastel pink anchors; non-canon
colour shifts in the middle; always back; ends at CUT 000F/P-012 title
card) + the anime-OP research first pass (OP grammar, mapped to our
intro).**
**v2.0 adds the selective-color scenes (owner direction 22:09 CT —
spot-color / selective-color throughout the intro: full-color character
on a monochrome/pink world, or monochrome character on a full-color
world; anchors still hold) + L-08 v2 landed (22:08 CT, resume point now
the settle S-01–S-12).**
**v2.1 adds the anime FPS + consistency research (owner order 22:11 CT
— grounded in real production data; full doc at
docs/production/ANIME-FPS-AND-CONSISTENCY.md) + the thumb-stroke fix
(owner correction 22:12 CT — T-01/T-02/T-03 inserted after S-10; the
fix is SPACING, not just count) + the owner vision (22:14 CT — sketch
draw-on is show language; two-phase build; self-directed learning +
proactive work as a standing instruction). The pipeline is unchanged —
the research improves it, it does not replace or restart it.**
**v2.2 adds the manga-anime transition language (owner direction 22:15
CT — sketch-in/sketch-out is the core scene transition, with rotating
variations; the diary/sketch/manga grammar is what makes the show feel
like a manga and an anime at the same time).**
**v2.3 adds the future action scenes + camera language (owner creative
brief 22:19 CT — B&W sketch-style action moments per character, moving/
orbiting cameras, Aeon Flux / JoJo / Afro Samurai as style references;
NOT rushed — they come after CUT 000A is complete and assembled, in
the fill-in order).**
**v2.4 adds the logo + emblem swirl (owner direction 22:20 CT — the
next FX layer for CUT 000A: the bunny+heart logo + emblems/symbols
populate and swirl with the sparkles, NO words yet, building to the
light burst X-12 and the sketch-out transition into CUT 000B).**
**v2.5 adds the character moments for the intro (owner creative brief
22:22 CT — each character gets a vignette in the intro that shows their
canon; recorded in §10 + docs/CAST.md; built as their cuts come up in
the fill-in order, CUT 000B cast first — do NOT build them all now).**
**v2.6 adds the world-building + tone direction (owner direction 22:24
CT — the world is full of side/background characters; slice of life +
mischief (Yu Yu Hakusho early-Yusuke energy); powers/shonen eventually,
NOT the point; tone is binding: drama + life + intimacy first,
powers/shonen second). Recorded in §10 + docs/BIBLE.md.**
**v2.7 adds the per-effect timing research (owner correction 22:25 CT
— each effect/motion gets the frames IT deserves, not a uniform 3/4/5;
full table in docs/production/ANIME-FPS-AND-CONSISTENCY.md §5) + the
swirl extension (Y-07–Y-12, taking the swirl to 12 cells = 24f = 1s)
+ the CUT 000A lane completion report (T-01–T-03, S-04–S-12, X-01–
X-12, Y-01–Y-06, assembly v2 10.29s, 69/176, branch HEAD b75f00dd)
+ the RESEARCH EVERY TURN standing instruction (owner 22:26 CT —
permanent; a deep-research run is in flight, report pending, fold it
in when it lands).**
**v2.8 adds the swirl extension + assembly v3 completion (lane ef01836a,
22:30 CT — Y-07–Y-12 gated, v3 assembled 259f / 10.79s, 75/176, branch
HEAD c66d46ab, 86 files, coordinator-verified by API read-back).**
**v2.9 adds §11 — the Studio Orange hybrid 2D/3D method (owner order
08:32 CT Nov 12 — deep research + pull-in lane e45f2a6d: cel-shader +
stepped animation proven on the real Tammy rig (Demo A, gated PASS),
gemstone hair proven on Tammy (Demo B, gated PASS-WITH-NOTE), Godzilla
Singular Point layering proven on the Quezada Stand test (Demo C, gated
PASS); method doc + tools catalog + demo scripts/renders in
`docs/production/studio-orange/`).**

**Blender / Grease Pencil STAYS the rig and animation core.** Generative
fills the gaps; it does not replace the rig. **Real drawings only** for
official cuts (PIPELINE-V2-DRAWN.md): AI inbetweeners are not used on
likeness-locked faces. **Owner gate at every shipping stage** (pipeline
graph.py): nothing ships without his verdict.

## 0. The studio in one picture

```
REAL PHOTOS / SHEETS (likeness anchors, never generated)
  -> IMAGE GEN + CHARACTER CONSISTENCY (OpenArt / Gemini API / Qwen-Kontext / built-in)
  -> STORYBOARD / MANGA PANELS (built-in gen + Krita assembly)
  -> RIG (Blender Grease Pencil template-v1; Harmony for hand-drawn)
  -> GENGA / DOUGA (drawn keys + inbetweens; ToonCrafter/RIFE assist only off-face)
  -> BACKGROUNDS (BG pipeline v2 plates)
  -> COLOR / SHIAGE (Krita + Tahoma2D cleanup)
  -> COMPOSITE (Blender compositor / Natron)
  -> VIDEO GEN / ANIMATION (OpenArt Director/Seedance/Kling/Veo; RIFE smoothing)
  -> VOICE + LIP-SYNC (Chatterbox / CosyVoice 2 + Rhubarb -> Grease Pencil mouth library)
  -> EDIT / POST / DELIVERY (ffmpeg; delivery spec — MISSING, see §10)
  -> OWNER GATE -> SHIP
```

## 1. Stage map

| # | Stage | Tool(s) wired TODAY | Exact route | Cost / limits | Status |
|---|---|---|---|---|---|
| 1 | Image gen — character sheets, portraits, wardrobe | Built-in generator | Sheet refs as likeness-only conditioning | Included | WORKING for clothed/board (7/7 Act 3). REFUSAL-walled for bare-body/close-ups. |
| 1 | Image gen — one-turn edits on real photos | **Gemini API** (`gemini-2.5-flash-image`) | `~/workspace/custom-connectors/custom.gemini/bin/gemini_image.py edit --prompt P --in <refs> --out <file>` (connector `custom.gemini`) | Key VALID (verified 19:49 + 19:50 CT). **Image-gen free-tier quota 0 — HTTP 429, retry ~08:00 CT Nov 12.** Text works (HTTP 200). | BLOCKED on quota until reset or billing (owner call). |
| 1 | Image gen — open-source one-turn edits | **Qwen-Image-Edit / FLUX.1-Kontext-dev** (open weights) | Lightning AI free GPU Studio (Lane B running); HF Spaces DOWN (ZeroGPU quota, opaque AppError) | Free GPU; no card (hard stop if asked). Kaggle GPU quota out; Colab blocked. | IN FLIGHT (Lane B). |
| 1 | Image gen — uncensored route | AI Horde + WAI-NSFW-illustrious-SDXL (`tools/image-routes/horde_client.py`, `horde_wai.py`; denoise 0.45/0.52, clip_skip 2) | Horde API v2, crowd GPU, free | Free, no account gate. | **OWNER-BANNED for Valerie + spicy (19:09 CT).** Doc `UNCENSORED-IMAGE-PIPELINE.md` is stale on the Gemini key (says dead — it is valid since 19:49 CT). |
| 2 | Character consistency | **OpenArt** — Consistent Characters (lock face/outfit/identity across a chapter; build from refs or text; tag/reuse) | Web UI (openart.ai) + CLI `openart` 0.1.1 (`~/.local/bin/openart`; `openart login` = OAuth browser, `openart generate image/video`, `openart model list/cost`) | Free $0 = 40 one-time trial credits / 7 days, no card, watermarked, NON-commercial, image tools only (NOT video/audio/characters/One-Click Story). Starter $14/mo = 4,000 cr. NO public REST API. MCP server (OAuth) on PAID plans from $14/mo. | WIRED — doc on main (PR #47, merge ecc6b717, 20,930 B). **Sign-in + live test PENDING (needs browser task).** See `docs/production/OPENART-PIPELINE.md` "First run". |
| 2 | Character consistency (alt) | Leonardo.Ai — Character Reference (Low/Mid/High) + Elements custom LoRA (8–15 refs) | Web UI + REST API (pay-as-you-go; $5 starting credit per sources). Models: FLUX.1, Phoenix, Anime XL, SDXL, Nano Banana, GPT Image, Veo, Kling. | Free 150 Fast Tokens/day (resets daily, no carryover). **Free-tier generations are PUBLIC + non-commercial — do not generate real-person characters on the free tier.** Paid $12/$30/$60 mo. | NOT YET WIRED — needs account + API key (parent-side, Secure Vault). Next image route. |
| 2 | Character consistency (alt) | fal.ai — API-first, 1,000+ models; Flux Kontext Pro $0.04/img, Qwen Edit $0.03/MP, Nano Banana $0.0398/img; FLUX.2 Pro Edit up to 9 refs | REST API, pay-per-use, no subscription, no permanent free tier (verify signup trial) | Pay per successful output only | NOT YET WIRED — needs API key (parent-side). |
| 3 | Storyboard / manga panels | Built-in generator (sheet refs as likeness-only) | Same as stage 1 | Included | WORKING (Act 3 10/10 on main). Act 1 1/18, Act 2 5/14 — volume incomplete. Assembly of 20 manga pages + PAGES.md owed (parent). |
| 3 | Storyboard -> video | OpenArt Director (chat-directed, storyboard -> multi-scene video up to 5 min, Smart Shot plan preview, voiceover/SFX/lip-sync) + One-Click Story | Same OpenArt route as stage 2 | Same OpenArt credits (Director ~2,000 cr/min video) | WIRED — test pending (same browser task as stage 2). |
| 4 | Rigging (core) | **Blender Grease Pencil** — template-v1 (37 bones, 24 drivers, 10-drawing mouth, 4-state eyes) | `xvfb-run -a env -u PYTHONPATH <blender> -b <blend> --python <script>`; Blender 5.2.0 install of record at `/workspace/dcc/blender-5.2.0-linux-x64/blender` | Free (GPL). EEVEE llvmpipe is minutes/frame — budget accordingly. | PROVEN. Tammy rig v3 in flight (PR #9); guy puppets coordinator running. |
| 4 | Rigging (hand-drawn) | Toon Boom Harmony 27.1 Premium (build 27.1.0.25756) at `/usr/local/ToonBoomAnimation/harmonyPremium_27.1` (release `toolchain-harmony-27.1-v1`) | See `docs/production/HARMONY-LINUX.md` | Commercial licence — **needs the owner's activated Toon Boom account to run** (trial started 2026-11-11). | INSTALLED, NOT ACTIVATED (owner action). |
| 5 | Key animation / genga | Drawn keys (V2 pipeline) — built-in gen conditioned on sheets as likeness-only (CUT 101 v4: 8 genga keys on branch `cuts/cut101-v4`, not merged) | `tools/cuts/build_cut.py cut002` / `tools/cuts/pipeline_v2/draw_cels.py` | Included | WORKING (keys exist). Douga set (~148 drawings) OWED. |
| 5 | In-between / douga | ToonCrafter 512-pruned-fp16 (archive slices, 3.17 GB) + RIFE v4.6 (PyTorch) | ToonCrafter: `setup_toolchain.sh --tools tooncrafter` (archive only). RIFE: `proofs/upscale/rife_esrgan_test.py` (weights self-fetch) | ToonCrafter full model needs 23 GB VRAM (we have 16 GB max) — pruned version only. RIFE runs CPU. | **RIFE + RealESRGAN proof IN PROGRESS (this lane).** AI inbetweeners NOT on likeness-locked faces (V2 law); RIFE is frame interpolation on rendered cuts only. |
| 6 | Backgrounds | BG pipeline v2 — v002 "TV BG" look, overscan law, time-of-day variants | `production/backgrounds/` (100 plates on main; locations/library/textures) | Included | WORKING. |
| 7 | Cleanup / inking / shiage + coloring | Tahoma2D 1.6.3 (GTS-style line cleanup, in-betweening, `.tnz`, `tcomposer` headless render) + Krita 6.0.4 (manga template, page assembly, lettering) | `tools/setup_toolchain.sh --tools tahoma2d,krita` (fresh) or repo-native archive | Free/open. Tahoma2D tarball on disk (328 MB, sha256 6ca47492…); Krita template layers PROVEN (merge 6a2e546b). | IN FLIGHT — extraction/download retrying through the disk-write wall. |
| 8 | Compositing | Blender compositor (default for puppet cuts) + Natron 2.5.0 (node compositing, multiplane bg/fx) | Natron: `setup_toolchain.sh --tools natron` (fresh 147 MB) | Free/open | Blender compositor PROVEN. **Natron NOT yet proven running.** |
| 9 | Upscale | **RealESRGAN-anime** (x4plus_anime_6B, 2x) | `proofs/upscale/rife_esrgan_test.py` (weights self-fetch into `models/`) | Free/open (BSD-3-Clause). Runs CPU. | **Proof IN PROGRESS (this lane).** |
| 10 | Video gen / animation | OpenArt animation (Seedance 2.5, Kling Omni, Veo 3.1, Sora 2; up to 10 refs; character in every clip) | Same OpenArt route as stage 2 | Same OpenArt credits (Seedance 2.5 5s 720p = 650 cr; Veo 3.1 8s = 1,080 cr) | WIRED — test pending (same browser task). |
| 10 | Video gen / animation (alt) | Runway MCP (Gen-4 video + Aleph editing; MCP server shipped May 2026) | MCP route (same pattern as OpenArt) | Paid | NAMED NEXT — not deep-researched, not wired. |
| 11 | Voice + lip-sync | **Chatterbox** (MIT) primary — exaggeration dial 0.3–0.8 + cfg_weight; zero-shot clone from ~10 s ref; Nano (110M) CPU-capable, Turbo ~1 GB VRAM, original 500M Kaggle T4. **CosyVoice 2** (Apache-2.0) fallback. **Rhubarb 1.14.0** lip-sync (`.tsv` mouth shapes -> Grease Pencil mouth library). | `production/agent-studio/voices/voiceover.py` + `voice_profiles.json` (8 cast) + `weights_registry.json`; Rhubarb: `<tools>/rhubarb/rhubarb -f tsv <wav> -o <out.tsv>` | Free/open weights. GH Actions render route BLOCKED until Dec 1 (minutes exhausted). Kaggle T4 quota out. | SYSTEM BUILT (PR #4, merge ac81485). **0/8 reference clips held — owner donor-clip decision pending.** No voice is fitted until the owner hears it. |
| 12 | Edit / post / delivery | ffmpeg 7.1.5 (`/usr/bin/ffmpeg`) — assembly, encoding, `minterpolate` fallback | `ffmpeg` (proven) | Free/open | WORKING. **Delivery spec MISSING (resolution/codec/audio/naming) — see §4.** |
| 13 | Orchestration | LangGraph pipeline graph (18 stages, OWNER GATE interrupt) + CrewAI roles + OpenCode config (`opencode.json`) + character specs (8/8, ElizaOS-style) | `production/agent-studio/pipeline/graph.py` + `smoke_test.py`; `production/agent-studio/roles/*.yaml` + `crew.yaml` | Included | WIRED (paper + graph). No artifact is claimed that does not exist. |
| 13 | Asset management | `docs/production/ASSET-MANAGEMENT.md` (tree + naming) | Repo | Included | PARTIAL — tree/index not built for real (deliberately late; build when CUT 001R lands). |

## 2. Licences + sources (honest, per item — licence never gates a pull-in)

| Tool / model | Licence | Source |
|---|---|---|
| OpenArt (platform) | Proprietary SaaS; models are third-party (Google/OpenAI/etc.) with their own terms; free tier non-commercial + watermarked | openart.ai |
| Gemini API (gemini-2.5-flash-image) | Google, proprietary; free-tier quota 0 at present | Google AI Studio / generativelanguage.googleapis.com |
| Qwen-Image-Edit | Apache-2.0 | Alibaba (Qwen) / Hugging Face |
| FLUX.1-Kontext-dev | FLUX.1-dev Non-Commercial licence | Black Forest Labs / Hugging Face |
| Built-in generator | Muse pipeline (internal) | — |
| AI Horde + WAI-NSFW-illustrious-SDXL | Horde: AGPL-ish crowd network; WAI model: Illustrious-family, use per its card | stablehorde.net / Hugging Face |
| Leonardo.Ai | Proprietary SaaS; free tier public + non-commercial | leonardo.ai (Canva) |
| fal.ai | Proprietary API marketplace; models carry their own licences | fal.ai |
| Runway (Gen-4 / Aleph) | Proprietary SaaS | runwayml.com |
| Blender + Grease Pencil | GPL | blender.org |
| Toon Boom Harmony 27.1 | Commercial (needs activated licence) | toonboom.com |
| Tahoma2D | BSD-3-Clause | GitHub (tahoma2d) |
| Krita | GPL | krita.org |
| Natron | GPL | natron.fr |
| Rhubarb Lip Sync | BSD (MIT-like) | GitHub (DanielSWolf) |
| Synfig | GPL | synfig.org |
| ffmpeg | LGPL/GPL | ffmpeg.org |
| Godot | MIT | godotengine.org |
| ToonCrafter | Research / non-commercial | GitHub (Doubiiu/ToonCrafter) |
| RIFE | MIT | GitHub (hzwer/RIFE) |
| RealESRGAN | BSD-3-Clause | GitHub (xinntao/Real-ESRGAN) |
| Chatterbox | MIT (code + weights) | ResembleAI |
| CosyVoice 2 | Apache-2.0 (code; weights per model card) | FunAudioLLM |
| Piper | Apache-2.0 | GitHub (rhasspy/piper) |

## 3. Gaps — what is still open (honest, ranked)

1. **Image-edit route for bare-body / close-up work (Valerie v3, back-gap, clothed v2, spicy 0/12).** Every route is blocked or running: Gemini API quota 0 (retry ~08:00 CT Nov 12); HF Qwen/Kontext down (ZeroGPU); Kaggle GPU out; Colab blocked; built-in edit refuses; AI Studio web UI refuses ("Prohibited content"); Horde banned for Valerie/spicy. Lane B (Lightning, open-source GPU) is the live route. OpenArt test pending (likely refused for bare-body — same Google/OpenAI filters — UNTESTED). **Next:** Lightning result, then Leonardo API ($5 starting credit) or fal.ai pay-per-use as the paid-per-image fallback (owner call on any spend).
2. **Douga set (~148 drawings) for CUT 101 v4.** 8 genga keys exist on branch `cuts/cut101-v4` (not merged). Each douga is its own generated drawing (same method as the keys, same eye-gate, never interpolate/slide). This is the largest single volume gap in the episode.
3. **Storyboard volume.** Act 1 1/18, Act 2 5/14 (Act 3 10/10 done). Built-in gen is the proven route (7/7). Assembly of 20 manga pages + PAGES.md owed.
4. **Voices.** System built; 0/8 reference clips. Owner donor-clip decision per character. Nothing to wire until he approves donors.
5. **Delivery spec + cut tracker.** Both missing (audit ranks 4 + 12). This lane lands them (§4).
6. **Natron compositing proof.** Not yet proven running (download retrying). Blender compositor carries the role meanwhile.
7. **Harmony licence activation.** Needs the owner's Toon Boom account. Trial started 2026-11-11.
8. **RIFE / RealESRGAN.** Proof in progress by this lane (§5). Until it lands, no working upscale/interp tool exists.
9. **Video generation for the show.** OpenArt animation is the candidate (test pending). Nothing proven yet. V1 stills are filed, not show clips.
10. **Asset tree + index.** Deliberately late (build when CUT 001R lands).

## 4. Landed by this lane (2026-11-11)

### 4a. Delivery spec — `docs/production/DELIVERY-SPEC.md` (NEW)
Resolution, aspect, codec, audio format, platform, file naming for finals,
master/archive rule. Written before CUT 001R's composite (audit rank 12:
cheap to write, expensive to retrofit). See the doc.

### 4b. Cut tracker — `production/cut-tracker.md` (NEW)
One file, one owner. Every lane reports cut status there (audit rank 4).
Cut list with status per cut, dependencies, owner-gate queue. See the doc.

### 4c. RIFE + RealESRGAN-anime proof (upscale / interpolation stage)
Pulled in the real tools (not substitutes): RealESRGAN_x4plus_anime_6B
weights + RIFE v4.6 flownet.pkl + hzwer/RIFE code, run on real Dream Girl
art via `proofs/upscale/rife_esrgan_test.py` (toolchain lane script).
Outputs + REPORT.md in `proofs/upscale/` (toolchain workdir). See §5 for
the result. This closes stage 9 (upscale) and the interpolation part of
stage 5 — the first working tools in those stages.

### 4d. OpenArt — taken over from the dead lane (75962e55)
Doc already on main (PR #47, merge ecc6b717, 20,930 B, verified by
read-back this lane). CLI 0.1.1 installed + verified. **Sign-in + live
test PENDING — needs a browser task (parent).** Exact spec is in
`docs/production/OPENART-PIPELINE.md` "First run" (Test A Valerie v3
front-head edit; Test B Tammy clothed panel fallback; Test C CLI login).
Nothing is claimed as tested that wasn't.
**UPDATE 20:26 CT:** OpenArt sign-in is BLOCKED by Cloudflare Turnstile
(8 failed attempts across browser tasks; a browser task is retrying with
the owner's direction to do the sign-in click). The account already
exists (owner made it with Google Sign In as fmmg.mars@gmail.com). Do
not duplicate the browser work; record the outcome when it lands.
**UPDATE 20:51 CT — OLD TASK CLOSED:** browser task 373ebf6e CLOSED
(failed). The owner took over the browser himself and clicked through
the login dialog — the check STILL failed, every sign-in button stayed
disabled. ~20 failed attempts total. Conclusion: the browser/network
itself is flagged by Cloudflare Turnstile, not the user.
**UPDATE 20:53 CT — NEW TASK FAILED TOO:** browser task aed3a4d4
(fresh window, clean profile, ad blockers off) ALSO FAILED — 7 more
attempts, total ~27 across both tasks. Task PAUSED with the sign-in
dialog open, asking the owner to take over and click the "Verify you
are human" checkbox himself. If that fails, OpenArt in the cloud
browser is definitively dead. Live routes for the same Valerie targets:
Lightning open-source GPU lane (running), Leonardo.Ai free tier (150
Fast Tokens/day), Gemini API retry ~08:00 CT Nov 12.
**UPDATE 21:00 CT — OWNER CAN GET IN ON HIS PHONE:** the Turnstile
check passes on his own device; only the cloud browser is flagged.
The plan once in (parent gave him the exact steps): Test A = Nano
Banana Pro one-turn edit on her real photo (1000183617_46_2c3c.jpg)
with the qrgon prompt for the Valerie v3 front head; Test B (only if A
refuses) = Tammy Consistent Character from S7 v4 + EP1 storyboard
panel P-017; Test C = CLI OAuth + plan/credits/model list. OpenArt is
NOT dead — it is alive on his phone. Record the outcome when his
phone run lands.
**UPDATE 21:03 CT — OWNER CORRECTION, TEST A WAS DUMB:** Nano Banana
Pro is 40 credits = the ENTIRE free trial (40 one-time credits) for
ONE head image, and the Valerie head is already covered by
Lightning/Gemini. The credits go on the SHOW: the art and prompt for
the Intro and scenes. **PACKAGE BUILT 21:05 CT** at
`~/workspace/_openart-intro-scenes-20261111/OPENART-INTRO-SCENES.md`
(16,918 B): exact art refs (Tammy V4 sheet, EP1 cover, existing panels
as style refs), style prompts (intro = B&W manga over moving pink;
scenes = full colour diary-pink, Junji Ito detail, Tokyo
Ghoul/Psycho-Pass shadow), the full Intro (CUT 000A–000F, P-001–P-012,
all exist on main) + all 26 MISSING scene panels (Act 1 P-017–P-033,
Act 2 P-034–P-038, P-040, P-045–P-047) with per-panel prompts verbatim
from episodes/ep01/storyboard-e-konte-v1.md. Credit guidance: GPT
Image 2 at 5 credits per panel (8 panels on the trial), NEVER Nano
Banana Pro. The ANIMATED intro (One-Click Story / Director) and
Consistent Character lock are PAID features, not on the free trial —
owner call, no card without his say.
**UPDATE 21:04 CT — CLOUD BROWSER DEFINITIVELY DEAD:** task aed3a4d4
FAILED. The owner took over the browser himself (02:59–03:00 UTC) and
clicked the checkbox — it FAILED too. One more varied attempt failed
identically. Total ~29 attempts across both browser tasks. OpenArt
works on the owner's phone ONLY. The paused task is closed.
**UPDATE 21:08 CT — OWNER USING OPENART ON PHONE (start/end frame
video):** he is making a start-to-end-frame video; the model does not
know which character is who. Start frame = TAMMY FUDO close-up
(black-hair focus mode, septum ring, spiked choker, lying against a
wall of anime posters; "Demy Kodo" clip). End frame = the EP1 cast
poster. Character map for the end frame: front centre blue hair +
black off-shoulder knit + tablet = TAMMY; top left dreads + pointing +
blue/red spectral bodies = QUEZADA; left durag + black tank + chain +
black mouth drip = OZZIE; middle shirtless dreads flying = MONTRAY;
bottom afro + glasses + dragon jacket + katana = BOOCHIE; top right
heavyset beard plaid = TERICO; middle right long black hair + black
zip-up + hoop earrings = JANAE. KEY DISAMBIGUATION: the black-haired
woman in the START frame is TAMMY (black-hair focus mode) — she
becomes the BLUE-haired woman in front in the END frame. The OTHER
black-haired woman in the end frame (middle right) is JANAE, a
different person. Parent gave him the identity-mapped prompt. Record
the video outcome when it lands.

### 4e. Tutorial-follow method — extended to ALL character models (owner order 20:26 CT)
The Shonzo + Kumo Blender tutorials, followed step by step IN ORDER,
render after every step, staged for the owner to see — with the
LIKENESS always from OUR refs, never the tutorial's characters. Full
transcripts secured (`~/workspace/_studio-build-20261111/transcripts/`,
Tammy lane's copies). Recorded as the studio's character-modeling
standard in §9. Applied to: Tammy rig hair/face redo (PR #9, lane
3d0b826f — already on it, S01–S05 done); Janae v1.5 features + v1.6
hair (lane e4d55645, spawned 20:26 CT); Nightwolf braid + hair chains
(lane 00117366, spawned 20:26 CT). See §9 for the full step tables.

## 5. Proof log (this lane)

| Proof | Result | Evidence |
|---|---|---|
| OpenArt doc on main | VERIFIED — 20,930 B, matches the lane's staged size; header matches | `docs/production/OPENART-PIPELINE.md` (main, PR #47) |
| Leonardo free tier + API | CONFIRMED by independent search — 150 Fast Tokens/day, Character Reference Low/Mid/High, Elements LoRA, REST API pay-as-you-go ($5 starting credit per sources); **free-tier generations are PUBLIC + non-commercial** | Search results 2026-11-11 (iimagined.ai, reviewramble.com, aidiscoverr.com) |
| RIFE + RealESRGAN | **RIFE PASS (half-res CPU)** — Practical-RIFE 4.25 (anime-improved, Google Drive via gdown; the toolchain script's GitHub v4.6 URL is STALE, 404). Real CUT 101 v3 frames f96+f98 -> interpolated middle vs real f97: MSE=9.34, mean\|diff\|=0.96, frac>10=1.43% — own-eyes gate: visually indistinguishable. Full-res (1920x1080) OOMs on this 6GB VM — needs a GPU. **ESRGAN running** — direct RRDBNet (basicsr 1.3.3.3, anime_6B weights, 4.47M params) with tiling on the Tammy figure 940x2282 -> 4x. (Why direct: realesrgan 0.3.0 needs basicsr >= 1.4, only 1.3.3.3 on this PyPI; the git install stalled on a heavy build env.) Working env: `~/workspace/_studio-build-20261111/venv-upscale` (torch 2.9.0+cpu + torchvision 0.24.0+cpu, MATCHING pair — fixes the toolchain venv's torch 2.15.0 / tv 0.29.2 nms mismatch). | `proofs/upscale/REPORT.md` (toolchain workdir) + `~/workspace/_studio-build-20261111/rife_proof.py` + `esrgan_proof.py` |
| Delivery spec + cut tracker | LANDED — PR #48, squash-merge d1914130, main tree 4,237 entries, pull-back sha256 match (delivery spec 3,505 B, cut tracker 4,393 B) | PR #48 |
| Tutorial transcripts (Shonzo + Kumo) | SECURED — 649 + 98 lines, Tammy lane's copies reused (YouTube blocks this IP for fresh fetches) | `~/workspace/_studio-build-20261111/transcripts/` |
| Janae v1 core | LANDED — PR #15, merge 966bb161bbd0, 15/15 payloads read back | `characters/janae-3d/janae_v1.blend` (main) |

## 6. How to run each stage (the one-line version)

- **Sheets / portraits (clothed):** built-in generator, sheet refs as likeness-only.
- **One-turn edits on real photos:** Gemini API (`gemini_image.py edit`) when quota is back; Qwen/Kontext on Lightning GPU meanwhile; OpenArt Edit Image once signed in.
- **Character lock:** OpenArt Consistent Characters (once signed in); Leonardo Character Reference as the alternate.
- **Storyboard panels:** built-in generator, sheet refs as likeness-only; assemble in Krita (template) — 20 pages + PAGES.md.
- **Rig:** Blender Grease Pencil template-v1 (`rig/template-v1`); Grease Pencil overlay on the real refs for every rig/view.
- **Genga/douga:** drawn keys via built-in gen (likeness-only); douga as separate generated drawings; never interpolate/slide a face.
- **Backgrounds:** BG pipeline v2 (`production/backgrounds/`).
- **Cleanup/inking:** Tahoma2D (`tcomposer`); coloring in Krita.
- **Composite:** Blender compositor (default); Natron for multiplane bg/fx.
- **Upscale:** RealESRGAN-anime 2x (`proofs/upscale/rife_esrgan_test.py`).
- **Interpolation:** RIFE on rendered cuts only (never as a drawing).
- **Video:** OpenArt Director / Seedance / Kling / Veo (once signed in).
- **Voice:** Chatterbox (`production/agent-studio/voices/voiceover.py`); Rhubarb -> mouth library.
- **Edit/post:** ffmpeg; delivery per `docs/production/DELIVERY-SPEC.md`.
- **Track:** `production/cut-tracker.md` — every lane reports there.
- **Gate:** owner verdict at every shipping stage; parent eye-gate (full frame + zoom + pixel probe) before any owner delivery.

## 7. Next 3 gaps (priority order, with the tool to pull in for each)

1. **Image-edit route for bare-body work** — pull in **Leonardo API** (pay-as-you-go, $5 starting credit; FLUX.1 Kontext + Nano Banana via API) or **fal.ai** (Flux Kontext Pro $0.04/img). Needs an API key via Secure Vault (parent-side). If both refuse the bare-body content, the route is a free GPU (Lightning/SageMaker) running Qwen-Image-Edit — Lane B's result decides.
2. **Douga volume — the fill-in order (owner order 21:46 CT) + Opening expansion (21:52 CT) + delivery gate (21:54 CT)** — the method is proven (built-in gen, likeness-only, eye-gated per drawing). It is a volume lane, not a new tool. **Fill-in covers the WHOLE OPENING first** (000A–000F, 842 fresh: 830 inbetweens), in order, then 001R → Act 1 → Act 2 → Act 3 (§10). CUT 101 is the quality bar; its ~148 douga are QUEUED after Opening + 001R. CUT 000A douga lane RUNNING (spawned 21:47 CT) — it generates the FIRST COUPLE (2–3 inbetweens) for CUT 000A, reports them, and STOPS until the owner confirms they are real movement; then continues in couples of 2–3. Missing panels (26: Act 1 17, Act 2 9) are owed as part of this — same built-in, likeness-only method. Episode total: 6,192 fresh drawings (5,286 char + 906 FX).
3. **Natron compositing proof + Harmony activation** — Natron: finish the download + smoke test (toolchain lane owns it; do not duplicate). Harmony: owner activates his Toon Boom licence; then the Harmony lane proves a hand-drawn cut through it.

## 8. Environment notes (2026-11-11)

- Disk: 110G used / 40G free (74%) at last check. Disk is a cache, not storage — stage into repos incrementally, clear only per the ONE-STORE RULE.
- Disk-write wall: child-process file writes fail intermittently with EPERM; retry + verify every write. `/tmp` is a 512 MB tmpfs — set TMPDIR to a big-disk dir for downloads.
- GitHub Actions minutes exhausted until Dec 1 (owner's call on billing).
- Contents API base64 truncates for files ≥~1 MB — use `curl -sL -H "Authorization: Bearer $(gh auth token)" -H "Accept: application/vnd.github.raw" https://api.github.com/repos/mhvnsnt/dream-girl/contents/<path>?ref=<branch>` for pull-back.
- Local git writes are blocked by EPERM — land via the GitHub API (in-memory gh flow: blobs API for >1 MB, Contents PUT for small files, full-repo-tree verification before every merge).
- Main tree: 4,234 entries after PR #47 (OpenArt doc). Verify the count after every merge (PR #32 collapse lesson).

## 9. Character-modeling standard — tutorial-follow method (owner order 20:26 CT)

Owner confirmation 2026-11-11 20:26 CT: do all of that video stuff to
CREATE the models in Blender AND to help UPGRADE the models already
started, perfect them, following the steps — but creating the LIKENESSES
for OUR characters. This is the studio's character-modeling standard.
It applies to ALL 3D character models, not just Tammy.

**The rule in one line:** the tutorial gives the METHOD; our refs give
the LIKENESS. Never the tutorial's characters (Koharu, Yuki Suou).

### The tutorials (sources)

- **Shonzo** — https://youtu.be/HHCGrbeTWww — Blender anime-character
  modeling, full transcript at `~/workspace/_studio-build-20261111/transcripts/shonzo-transcript.txt`
  (649 lines; Tammy lane's copy — reuse, do not re-fetch, YouTube blocks
  this IP).
- **Kumo** — https://youtu.be/Zypg4G1UKtQ — Blender anime-character
  modeling, full transcript at `~/workspace/_studio-build-20261111/transcripts/kumo-transcript.txt`
  (98 lines; same source).

### The method (binding)

1. Follow the steps **in order**. Render **after every step**. Stage each
   step's render so the owner can see it.
2. Gate every render with your own eyes (full frame + zoom) against OUR
   character's refs before calling it a pass. A step's known defect is
   carried to the step that fixes it — it is never silently fixed
   out of order and never hidden.
3. Likeness always comes from OUR refs, never the tutorial's character.
4. Blender modeling only. No hand-tooling (no PIL warps, no manual
   painting), no AI Horde, no card.

### Shonzo steps (S01–S08)

| Step | Timestamp | What | The check |
|---|---|---|---|
| S01 | 13:00 | Reference + placeholder shape | Overlay vs our refs (head/face proportions) |
| S02 | 15:09 | Mouth EARLY (anchor) | Mouth placement: centered, right height between nose and chin |
| S03 | 16:34 | Nose | Nose reads; septum/nostril detail; "always a problem with nose" |
| S04 | 19:45 | Extrude + Subdivide rounder-inside | Vertex-line audit: smooth line = good; hair tubes must be ROUND, not flat straps |
| S05 | 23:31 | STOP-BUMPY | Hair seg 8->12 + Subdiv L1; tubes rounder (highlight ridge) |
| S06 | 25:18 | Pivot control (Tab-x2) | Pivot center correct for jaw/face adjustments |
| S07 | 31:01 | STOP-HAIR-DEFORMING / HOOK | Rigid-root hook anchors; head-turn proves no twist |
| S08 | 39:25 | Face shape / flat frontal plane | Mouth-to-cheeks flatness + chin-to-side/back lines |

### Kumo steps (K01–K18)

| Step | Timestamp | What |
|---|---|---|
| K01 | 0:31 | Face extrude-following-shape (membrane curvature vs head sphere) |
| K02 | 0:43 | 12-vertex eye circle (eye decal proportion) |
| K03 | 0:54 | Sphere eyeball + face snapping (eye placement on membrane) |
| K04 | 1:09 | Extrude eye + connect middle (eye bridge) |
| K05 | 1:18 | Nose + 15-vertex mouth (mouth decal rework — FULLER lips) |
| K06 | 1:35 | Jaw connect + fill gap (jaw taper reshape) |
| K07 | 1:44 | Eye loop + smooth (eye surround) |
| K08 | 1:50 | Forehead + Slide Relax (forehead/brow smoothing) |
| K09 | 2:17 | Eye socket (socket depth via SDF shadow) |
| K10 | 3:16 | Hair circle-curve volume (cap volume check) |
| K11 | 3:22 | Strands convert/split/extrude + Subdiv (back-lock separation + Subdiv) |
| K12 | 6:22 | Base colors (palette vs our refs) |
| K13 | 6:51 | Solidify outline (outline check) |
| K14 | 7:10 | Paint eyes/lashes (eye decal final) |
| K15 | 7:59 | Shadows ear/neck (neck shadow) |
| K16 | 8:32 | Hair gradient + highlights (highlight band fix: zigzag -> soft sheen) |
| K17 | 8:54 | Shadows on clothes (dress shading) |
| K18 | 9:37 | 2D finish: shader texture + sketchier outline |

### The hair-defect class (why this method exists)

Hair built as FLAT STRAPS or a solid CURTAIN reads dead and stiff.
The Tammy lane proved it: front locks = flat blue ribbons with hard
straight edges; back = solid dark-blue curtain, zero strand separation.
The fix is the Shonzo/Kumo hair path — tubes/strands with Subdivide
for the rounder-inside, strand separation (K11), and natural drape
(S07 hook anchors). The same class covers Nightwolf's braid (stiff
dark curves arcing out behind her left side).

### Applications (where this standard is in force)

| Character | Work | Lane | Status |
|---|---|---|---|
| Tammy | Rig hair/face redo, PR #9 (v3) | 3d0b826f (running) | S01–S05 DONE + gated; S06–S08 + K01–K18 in progress. Likeness: V4 sheet + portraits. |
| Janae | v1.5 features + v1.6 hair | e4d55645 (spawned 20:26 CT) | v1 core LANDED (PR #15, merge 966bb161bbd0, 15/15 read back). Likeness: aw0qP v6 face of record + d45 portrait + locked body/outfit sheet. Head + neck ONE piece. |
| Nightwolf | Braid + hair chains drape fix | 00117366 (spawned 20:26 CT) | Rerig LANDED (PR #1692, western-heart). Defect: braid/hair chains arc out in stiff dark curves behind her left side. Likeness: Tatanka-style, black gear white accents, 2 white war-paint lines per cheek. |
| Any other 3D character model | Create or upgrade | — | This standard applies. Spawn the lane with the transcripts + the character's refs named in the brief. |

### Grease Pencil overlay law (still binding, 2026-11-11 18:21 CT)

Every 3D rig and turnaround is built with Grease Pencil overlays traced
DIRECTLY on the good flat sheets + 2D pieces + real reference images /
portraits. No rig/view from memory or by eye alone. The tutorial-follow
method and the overlay law work together: the tutorial gives the
modeling steps, the overlay gives the likeness check at every step.

### 3D no-restart rule (owner order 21:55 CT)

Do NOT start the 3D work over from the start. Start from the CONFIRMED
Tammy rig v3 base — the confirmed hair, the confirmed model state, where
the lane had gotten to (K01–K16 steps applied and gated,
`tammy_rig_v3.blend`). Layer the video details + other research ON TOP of
what is already built to make it better, while working. Improve the
confirmed base; do not replace it; do not rebuild from zero. The tutorial
method (render after every step, own-eyes gate,
`designs/tutorial-steps/`) still stands. The video tutorial doc is on main:
`docs/production/VIDEO-TUTORIAL-METHODS.md` (PR #54, merge fd3bcd08,
24,300 B, read-back byte-identical) — all 5 videos (Shonzo, Kumo, Picaut,
hair, Shinkai), the owner's tutorial method, all 4 wire-ups,
costs/licences, and the 2D+3D tandem status.

## 10. Production method — storyboard = full drawing set (owner order 21:44 + 21:46 CT)

**This is the show's core animation standard. It OUTRANKS the video-pipeline work.** The open-source video pipeline (Wan 2.2 FLF2V, §4f) is a separate tool for clips/intro — it does NOT replace this drawn method.

The owner's words (21:44 CT): the Quezada storyboard (CUT 101, P-016) is probably one of the best ones. Look at ALL the full storyboards. Make each scene in each clip of each storyboard better. Fill in the in-between scenes so it is drawings per second. Piece them together like an actual show. For every drawing needed per second, do it in the storyboard for each scene, so every frame is in the storyboard. Fill in all the in-between frames until we have all the scenes for the anime. Play it at actual industry-standard FPS and drawings per second. Then upgrade from there.

### The method (binding)

- **The storyboard IS the full drawing set.** It is not just keyframes. Every frame needed per second is drawn as part of the storyboard for that scene.
- **Playback 24 fps.** Drawings per second: **on twos = 12/sec** (the standard), **on threes = 8/sec** (slow/easy), **on ones = 24/sec** (action peaks only). This is the konte's own timing law (`episodes/ep01/storyboard-e-konte-v1.md` §0.2, §7, §8 — it has the exact per-cut drawing counts; use those, do not invent counts).
- **Layers stack:** character + background plates + FX each carry their own drawings, so a busy second holds drawings from several layers at once — that is how a cut reaches the 40–80 drawings/second *feel* of real anime without any single layer running on ones throughout. Every cut ships with its drawing count stated layer by layer (§7) so the count is checkable.
- **BANNED as episode content:** a still image held 3+ seconds with only pan/zoom/lighting/music; slides with no drawings; anything with no real movement. A hold is legal only when it is a *drawn* pose hold inside a cut whose other layers are still moving (breath, hair, BG drift, FX) — and the hold length is stated in the timesheet.
- **Pipeline per cut:** storyboard panel(s) → genga keys → douga inbetweens (each its own generated drawing from the neighbouring keys, same method, same eye-gate — NO interpolation, NO sliding, NO hold-with-camera-move, NO RIFE as a drawing substitute) → assemble in Blender/Grease Pencil or the cut builder → gate by own eyes against the panel + keys.
- **The v3 3D-proxy video is NOT the look and NOT the method** (blocky mannequin proxy — passes MOTION, not TV-anime finish). A video looks like the storyboard only when every frame IS a drawing in that style.

### Tweening, NOT interpolation (owner direction 22:36 CT, BINDING)

**Tweening (TikTok trend style — clean, snappy, bouncy, squash/stretch, overshoot, anticipation), NOT interpolation (no RIFE, no AI frame interpolation, no ghosting/warping).**

- **What tweening is:** the TikTok tweening trend (Alight Motion / CapCut / Flipaclip / ToonSquid). The look is clean, solid, snappy, bouncy, expressive. The drawing stays CLEAN and SOLID the whole time — it moves along a path, it does not warp or melt. The tweening FEEL is: snappy easing (slow-in/slow-out), squash and stretch, overshoot (it goes a little past and settles back), anticipation (a tiny wind-up before the move). The motion is bouncy and alive, not floaty and ghostly.
- **What interpolation is (BANNED):** RIFE, AI frame interpolation, warping, pixel-blending between frames. That is what makes the ghostly look — translucent double images, smearing, melting, the frame bleeding into the next one. It is banned for the show's cuts, same as before, now explicit from the owner.
- **In our pipeline (generated frames):** each inbetween is generated as a CLEAN, SOLID drawing, with the motion following a tweening curve (snappy easing, squash/stretch, overshoot, anticipation) — NOT a linear interpolation between the keys, and NOT a blend of the two keys. The inbetween is a real drawing of the thing at that point on the tween curve. The tweening feel is carried two ways: (a) IN the drawing — overshoot, squash/stretch, anticipation drawn into the cell; (b) AT ASSEMBLY — eased hold-weighting (slow-in/slow-out: longer holds at the slow ends, shorter holds in the fast middle).
- **Applies to every beat:** the lift (cover rising with a little overshoot as it opens), the rotation (book turning with a snappy ease), the settle (pages fluttering down with a soft bounce), the thumb stroke (thumb sliding with a clean ease), the draw-on (pen line traveling with a smooth ease), the swirl (emblems circling with a bouncy ease).
- **The eye does NOT tween open — it snaps.** A dramatic eye-open is a 1-frame snap (MEASURED: Prism Nana henshin f613→f614, timing lane f807c5ce). No half-open in-between, no gradual opening. Use the 1f snap for transformation reveals and any "eyes snap open" beat.
- **First application — CUT 000A v4 (smoothing lane d45e36df, 22:36–22:44 CT):** 13 inbetween cells gated (12 assembled): anticipation L-01-IB, squash/stretch mid-swing L-04-IB, overshoots L-06-OV (cover past open), L-09-IB (fan wide), S-00-IB (flutter peak), S-05-IB (curl peak); assembly easing via hold-weighting; X sparkle screen-blended over held S-12 (diary stays visible); S-06 deliberate 8f hold (S-07–S-10 flicker out); eased burst X-11→X-03→X-12. v4: 288f / 12.00s, staged on branch `cuts/cut000a-douga` (commit 116463a3). Honest measurement (same 12fps extract + mean|diff| as v3): the per-step pixel jumps did NOT drop (lift steps still 28–64; draw-on transitions still 48–75) — each generated drawing is a fresh redraw, and the generator's redraw variance (~30–60 for detailed full-color cells) dominates the motion step. Pose continuity (own-eyes) is what v4 adds; pixel similarity is not what improves. Parent gates v4 own-eyes (frame by frame AND at full speed) before the owner sees it. Do NOT claim v4 is smooth.

### Quality bar

**Quezada CUT 101 (P-016 + the v4 genga keys K1–K8 on branch `cuts/cut101-v4`, HEAD f38957e4).** It is the best one. Every other scene is brought up to that bar. CUT 101 needs ~156 unique drawings (8 keys + ~148 douga: ~72 point-extend twos + breath-hold keys + 48 Stand-forming threes + 24 notice twos). The CUT 101 douga lane was spawned then stood down (21:46 CT) — CUT 101 is the bar, not the first scene; its douga is QUEUED after the Opening + CUT 001R.

### Fill-in order (owner order 21:46 CT — start at the FIRST scene, fill in order)

**CUT 000A first**, then 000B, 000C, 000D, 000E, 000F, 001R, then Act 1 (101–112), Act 2 (201–212), Act 3 (301–310). For each scene: improve the scene, fill in ALL inbetween frames so the scene has its full drawings-per-second set, assemble, gate by own-eyes.

### Per-scene inventory (konte §7 numbers; full file: `~/workspace/_storyboard-all-20261111/DRAWINGS-PER-SCENE.md`)

Panels are SEPARATE images (one JPG per panel on main, `episodes/ep01/storyboard/panels/{opening,cut001r,act1,act2,act3}/P-XXX.jpg`). They were GENERATED with the built-in image generator conditioned on the official character sheets as LIKENESS-ONLY references (the sheet tells the generator what the character looks like; it does not copy the sheet). The Act 3 round-2 panels went 7/7 this way after the Horde route went 0/7. They were NOT hand-drawn and NOT made with Horde. The built-in route is the one that worked — it is the generation method for the missing panels too.

| Block | Cuts | Panels have/total | Char | FX | Total fresh |
|---|---|---|---|---|---|
| Opening | 000A–000F | 12/12 | 612 | 230 | 842 |
| CUT 001R | 001R | 3/3 | 48 | 32 | 80 |
| Act 1 | 101–112 | 1/18 (P-016 only) | 2,140 | 264 | 2,404 |
| Act 2 | 201–212 | 5/14 (P-039, P-041–P-044) | 1,754 | 228 | 1,982 |
| Act 3 | 301–310 | 10/10 | 732 | 152 | 884 |
| **EP1 TOTAL** | **41 cuts** | **31/57** | **5,286** | **906** | **6,192** |

Missing panels: 26 (Act 1: 17, Act 2: 9). A scene cannot be filled in until its panels exist — the missing panels are owed as part of this work (same built-in, likeness-only method). BG plates: ~22 unique painted locations, reused across cuts (78 plate instances).

Per-cut detail (Char / FX / Total fresh; panels have):
- Opening: 000A "The diary opens" 12s, 2/2 (P-001, P-002), 144/32/176 — **FILL-IN STARTS HERE**; 000B "The cast, as manga" 15s, 3/3, 180/40/220; 000C "The schemer and the host" 15s, 2/2, 180/30/210; 000D "Her room, her world" 18s, 2/2, 36/48/84; 000E "Colour bleeds in" 18s, 2/2, 72/48/120; 000F "Title card" 12s, 1/1, 0/32/32.
- 001R "Tammy, the blink" 4s, 3/3, 48/32/80.
- Act 1: 101 Quezada mirror 20s, 1/2, 200/40/240; 102 Montray bowl 20s, 0/2, 220/20/240; 103 Terico shop 18s, 0/1, 180/12/192; 104 Boochie scheme 22s, 0/2, 220/20/240; 105 Ozzie daylight 20s, 0/1, 180/12/192; 106 Diary page 18s, 0/1, 60/24/84; 107 Quezada red one 22s, 0/2, 240/48/288; 108 Kids draw her 20s, 0/2, 160/16/176; 109 Boochie night 18s, 0/1, 160/16/176; 110 Terico song 22s, 0/2, 200/16/216; 111 Ozzie poster 20s, 0/1, 200/16/216; 112 Phone screen 20s, 0/1, 120/24/144.
- Act 2: 201 Somebody saw 18s, 0/1, 160/24/184; 202 Board remembers 20s, 0/1, 160/16/176; 203 Terico refining 15s, 0/1, 120/16/136; 204 Plan changes 18s, 0/1, 160/12/172; 205 Ozzie #BEAUWAY 20s, 1/2 (P-039), 220/24/244; 206 Stand answers 15s, 0/1, 140/16/156; 207 Diary writes itself 18s, 1/1 (P-041), 24/48/72; 208 Montray rides 20s, 2/2 (P-042, P-043), 220/16/236; 209 Boochie sells story 15s, 1/1 (P-044), 130/12/142; 210 Terico sings 18s, 0/1, 160/8/168; 211 #DEADBEAU stirs 15s, 0/1, 140/12/152; 212 Window opens 18s, 0/1, 120/24/144.
- Act 3: 301 Page travels 12s, 1/1, 96/16/112; 302 Quezada draws back 12s, 1/1, 110/12/122; 303 Montray door 10s, 1/1, 80/8/88; 304–310 per konte §7 (see DRAWINGS-PER-SCENE.md for the full Act 3 rows).

Episode timing totals (§8): 41 cuts, 11:00 (660 s), 15,840 frames @24fps. Average fresh-drawings rate: 6,192 ÷ 660 s ≈ 9.4 fresh drawings/second across all layers (the average is low because diary-page, title, ED, and preview cuts are intentionally quiet; performance cuts run 12/s character + 8/s FX = 20/s across layers, and action peaks run on ones in their beat only).

### Delivery gate — first couple, owner confirms movement (owner order 21:54 CT) + delivery fix (21:57 CT)

**This gate controls how the inbetweens reach the owner. It is in addition to the accuracy + likeness gate, and the owner is the judge of movement.**

- Show the inbetweens INDIVIDUALLY, A COUPLE AT A TIME (2–3 per delivery), so he can confirm each one is ACTUAL MOVEMENT.
- **Movement rule:** every drawing must be a DIFFERENT pose/position in the motion arc — real frame-to-frame movement. NOT the same drawing held for 4–5 seconds. NOT a slideshow. NOT bullshit. If a drawing does not move the figure from the previous drawing, it is not an inbetween, it is a hold, and it does not count.
- **Enforce twos:** the konte timing is on twos (12 drawings/sec, a new drawing every 2 frames). A 4–5 second stretch of one drawing would be 48–60 frames of the same image — that is exactly what he is rejecting. A new drawing every 2 frames, each one moving.
- **Procedure:** the lane generates the FIRST COUPLE for CUT 000A (2–3 inbetweens), reports them to the coordinator immediately with their paths + frames, and STOPS. The coordinator shows them to the owner a couple at a time and the owner confirms they are real movement. Only after he confirms do the lanes proceed — then continue in couples (2–3 at a time), each couple reported as gated. He flags any drawing that is not real movement; that drawing is redrawn, not passed.
- **Delivery fix (owner complaint 21:57 CT — "this is already taking too long"):** the bottleneck is DELIVERY, not generation. Report each couple to the coordinator THE MOMENT it is generated + gated. Do NOT wait for a full scene, a full round, or an assembly. The coordinator shows the owner each couple immediately. The fast path is: generate grids → split → gate → report immediately. No batching. No waiting for assembly. (The CUT 000A lane generated 26 usable drawings in ~10 minutes and showed the owner nothing — that must never happen again.)
- **Delivery path:** each gated inbetween is staged into the repo incrementally at `episodes/ep01/storyboard/douga/<cut>/` (e.g. `episodes/ep01/storyboard/douga/000A/`) so the owner can open it, and reported to the parent with its path + cut/frame so the parent can send it to the owner one by one. Do NOT hold drawings for a batch at the end.
- **L-01/L-02/L-03 CONFIRMED (owner go-ahead 21:59 CT):** he confirmed the movement in the first couple ("Alright, good. Yeah, keep going.") and wants the animation to keep building — the diary opening, the pages flipping, scene by scene, frame by frame, into a real show. The next couple (L-04/L-05/L-06) follows, then the settle + page-flip (S-01–S-12) and the draw-on + sparkle. Couples keep flowing without a gap.

### Long-term vision — generated now, authored art carries the show (owner 21:59 CT)

This generated frame-by-frame work is how we BUILD the show now, but the end goal is real art, real drawings, real models, really authored by us — not just generated images. The authored layer (Blender/Grease Pencil, the Tammy rig, the puppet rigs, the tutorial method) is being built in tandem and is the real art that will carry the show. Both feed the same show. The full-stack pipeline stays wired into the repo. The generated frames are the build path; the authored art is the destination.

### Intro nail alternation — ACCEPTED PATTERN, not a defect (owner decision 22:00 CT)

The intro's blue↔pink alternating nails are ACCEPTED, even fun. The owner's words: do not trip about it during the intro — it can be fun that the nails are changing color non-canonically and inconsistently, because it is happening consistently in a PATTERN (blue to pink to blue to pink), so it is kind of cool. **Do NOT "fix" them, do NOT regenerate frames to correct the nails, do NOT slow the work to enforce nail consistency in the intro.** The lane's "acceptable drift" note is superseded by this: it is not drift, it is the pattern. The general consistency gate (skin tone, rings, likeness) still stands for the rest of the show and for other details — but the intro nail alternation is a feature now, not a failure.

### Rotation frames — no 180-degree jumps (owner correction 22:01 CT)

The L-07 → L-08 jump is too abrupt. In L-07 the book is OPEN and FACING TOWARDS her (pages, handwriting visible). In L-08/L-09 the book is FACING AWAY (back cover, pages fanned up). The book flipped 180 degrees with NO transition showing HOW it got from the front to the back — it just jumps, and it looks weird. **A 180-degree turn with no inbetweens is a jump, not animation. Do not skip the rotation.**
- **Fix:** add exactly 3 rotation inbetweens between L-07 and L-08 (R-01–R-03): front-facing open book → turning (pages edge-on, spine turning, ~90 degrees) → back cover coming into view → back-facing fanned book (L-08). Each one a different angle in the turn, so the rotation reads as a smooth turn, not a teleport.
- **Delivery:** report the rotation frames a couple at a time (R-01/R-02 first, then R-03) as soon as they are gated, so the owner confirms the turn reads. Then continue (L-08 → L-09 → the settle).
- **Standing rule this establishes:** any turn, flip, or 180-degree change of facing gets its own inbetween set showing the turn step by step. A jump cut between two facings is a defect, not a stylistic choice.

### L-08 replacement — 3/4 front view, spine must not read as pages (owner correction 22:05 CT)

Old L-08 is weird and must be replaced. In it the SPINE of the book turns into where it looks like the pages of the book — the spine (a big pink vertical band dominating the centre, pages fanning up from it like a peacock tail) does not read as a turn of the book. It is confusing.
- **Fix:** regenerate L-08 as a THREE-QUARTER (3/4) view — show the FRONT of the book (the cover/front side) at an angle, a little bit, and NOT show the back as much. The spine must NOT dominate and must NOT read as pages. A 3/4 front view is the correct turn angle here.
- **Continuity:** keep the same style, the same hands, the same pink diary, the same bunny emblem — ONLY the ANGLE changes to 3/4 front. Replace the old L-08 in the sequence with the new 3/4 version (same slot, between R-03 and L-09). The old L-08 is kept on file for the record, not in the sequence.
- **Resume:** once the new L-08 is gated and shown to the owner, the next NEW frames are L-10, L-11, L-12 (L-09 is already shown and stays as is). Do not re-show L-01–L-09 except the new L-08. Report the new L-08 as soon as it is gated, then report L-10/L-11/L-12 as a couple.
- **Status:** R-01/R-02/R-03 are STAGED (lane-gated 22:03 CT, awaiting owner). The new L-08 is OWED. Recorded in the frame map (`~/workspace/_cut000a-douga-20261111/FRAME-MAP-000A.md`).

### Likeness standard — every likeness traces back to an approved source (owner direction 22:08 CT, BINDING)

Every character likeness in the intro must be tied to the APPROVED portraits + APPROVED images + the good clip art + the good sheets. Use clean clips and new generated images that are BASED FROM the actual good clip art and good sheets. That is the likeness source. Nothing off-model, nothing from an unapproved source. The approved portraits (Tammy V4, the Valerie portraits, the cast sheets) and the approved images are the anchors. **If a generated image does not trace back to an approved portrait/sheet, it does not ship.**
- This governs the zoom-in (P-002 Tammy scene), the cast (CUT 000B), and the whole intro. The CUT 000A lane applies it to the P-002 Tammy scene and the draw-on NOW: the tiny Tammy at her desk (from behind, drawing on her tablet) must be based on the approved Tammy V4 sheet + approved Tammy portraits — not a generic anime girl. Condition the P-002 hero v2 + the draw-on grid on the V4 sheet/portraits as likeness-only references, and gate each one by own-eyes against the V4 sheet before it counts.
- The same standard applies to every cast flash in CUT 000B: each character's likeness traces back to their approved sheet/portrait (Quezada, Ozzie, Montray, Boochie, Terico, Janae).

### Intro visual language + theme (owner direction 22:08 CT)

Nothing in the intro goes against the universe language and theme laid out for it. The intro's visual language is: **B&W manga look + pastel pink as the two anchors.** There WILL be some non-canon color-changing scenes in the middle (a stylistic flourish — the colors shift), but it ALWAYS comes back to pastel pink + B&W manga. It ends with the end thing in the storyboard for the intro (**CUT 000F, P-012, the DREAM GIRL title card**). That structure is the intro's spine: **B&W manga → pastel pink → (non-canon color shifts) → back to pastel pink + B&W manga → title card.**
- CUT 000A beats after the turn (konte): the turning is the FIRST part (f1–96, cover lifting + pages fanning). Then pages SETTLE (f97–192, flutter settles, thumb strokes the page edge f193–288, one sparkle crosses f200–240). Then ZOOM INTO the page: the handwriting RESOLVES into a B&W manga panel-within-the-page — tiny Tammy at her desk from behind, drawing on her tablet, poster/plushie room around her (the "RARE GLIMPSE" composition); a pen line draws the panel as we watch (draw-on, real frames); galaxy stars twinkle. Captions: "this is a diary about a girl nobody really knows" (P-001) / "she draws the people she watches. she never draws herself" (P-002). Then CUT 000B: the cast as manga (Quezada first, pointing, blue + red spectral shapes behind him).

### Selective-color scenes — spot-color throughout the intro (owner direction 22:09 CT)

The intro gets selective-color / spot-color scenes throughout (classic anime technique):
- Some scenes: background + everything is ALL PINK or ALL BLACK-AND-WHITE, and the CHARACTER is in their FULL CANON COLORWAY (full-color character against a monochrome/pink world).
- Other scenes: the CHARACTER is ALL BLACK-AND-WHITE and the BACKGROUND is full canon colors or pink (monochrome character against a full-color world).
- Plus the non-canon color-changing scenes already noted. These run through the intro so it reads really anime, really high production quality.
- The anchors still hold: it always comes back to pastel pink + B&W manga, and it ends on the title card (CUT 000F, P-012).
- Apply the selective-color treatment to the cast scenes (CUT 000B) and the Tammy zoom-in (P-002) when those are built — e.g. Quezada in full canon color against a B&W manga background, or B&W Quezada against a pink/full-color background. The lane picks the treatment per cut and notes it in the timesheet. The likeness standard still stands — selective color changes the palette treatment only, never the likeness.

### Anime FPS + consistency — real production research (owner order 22:11 CT; full doc: docs/production/ANIME-FPS-AND-CONSISTENCY.md)

**FPS (grounded):** playback is always 24 fps; the question per cut is how long each drawing is held. On ones (24 drawings/sec) = highlight cuts / sakuga peaks only. On twos (12/sec) = **the default for the large majority of a TV episode** (dialogue, walks, ordinary motion). On threes (8/sec) = slower/calmer/lower-priority cuts, mixed with holds + camera moves on the BG layer. A standard TV episode is ~3,000–4,000 drawings (300–400 cuts; Victory Gundam production interview: ~3,500, took 4,000+, one episode 6,000 and the director was scolded). Ghibli: dialogue 8–12 fps, action full 24; Ponyo ~170,000 drawings for 101 min. Tezuka's limited animation (Astro Boy 1963) is the origin of threes — it is the form, not a defect. **Our rule:** the Opening runs on twos by default; threes only for a labelled slow beat; ones only for FX + action peaks. The timesheet + contact sheet state the twos/threes/ones **per beat**.

**Action timing (grounded, not guessed — the full table is in the doc):** blink quick ~4f / casual 7f (1 open, 1 inbetween, 2 closed, 2 inbetween, 1 open) / with hold 8–12f; head turn 10–16f (slow ~24f; front→profile 16f total, 5 drawings, usually with a head drop + blink); eye dart 2–3f; quick reach 6–10f; walk step 12f (24-frame cycle, 12 drawings on twos — Richard Williams "walk on twelve"; fast 8f/step, stroll 16f, slow 24f); anticipation 4f the other way; impact 2–4f; facial take 5+3+2f; settle 10–20+f (hold at least 12f after an action settles). **Spacing is the point:** timing is how long an action takes; spacing is where the positions fall inside it. A drawing that does not move the figure a readable distance from the previous drawing is a hold, not an inbetween.

**Consistency (the real system, wired into ours):** settei (model sheets — front/side/back/3/4, proportions, expression sheet, colour codes) = **our approved sheets + portraits** (binding likeness standard); sakkan (animation director correction, yellow/blue paper) = **our own-eyes gate**, now a named three-check pass (likeness / movement / palette) instead of an ad-hoc look; sousakkan (correction of the correction) = the owner's correction loop (named replacement/insertion in the frame map, never a silent re-do); genga = our real panels on main; douga = our generated inbetweens; taimu shīto (timing sheet) = our TIMESHEET (per-beat rate + grounded frame budget per action); exposure sheet = our FRAME-MAP. **No beat without a stated rate. No action without a researched frame count.**

**Thumb-stroke fix — first application (owner correction 22:12 CT):** the thumb barely moved across S-07/S-08/S-09/S-10. The grounded analogue (small deliberate hand motion) is 12–24 frames total; the current stroke (S-03→S-10) is 16 frames — inside the range. **The problem is SPACING, not duration.** T-01/T-02/T-03 (inserted after S-10, between S-10 and S-11) extend the stroke by 6 frames (to ~22 total) AND each moves the thumb roughly 1/3 of the remaining page edge further along, so the travel is visible. Each T frame must show a visibly different thumb position or it is redrawn, not passed.

**Constraint (owner's words):** improve it going forward, get better and better, WITHOUT fucking up the pipeline we got going on. The pipeline (built-in gen → grids → split cells → own-eyes gate → couple-at-a-time delivery → frame map) STAYS. No new tool that breaks the flow. No restart.

### Sketch draw-on is show language (owner vision 22:14 CT)

The owner likes how the P-002 scene comes in like a sketch (D-01 faint outline → D-02 figure → D-03 full room). That sketch draw-on is now part of the SHOW'S VISUAL LANGUAGE. Use it wherever a scene/panel is introduced — the drawing appearing as a sketch that fills in is a signature move, not a one-off. Record it in the per-cut notes: every scene/panel introduction gets a draw-on beat (faint outline → figure → full scene), in the same style as the P-002 draw-on (D-01–D-04). The draw-on is a transition device, not a placeholder — it is how the show introduces its world.

### Sketchbook-to-real transition (owner direction 09:18 CT, corrected 09:20 CT — universe language #6, NOT "the" universe language)

One universe language among several — never framed as THE language. The Dream Girl language set (per the bible): (1) PRIMARY — the Diary (the show itself); (2) SECONDARY — the Buckle Art (world dressing only); (3) TERTIARY — the Sketchbook (sketchbook characters come to life, speak to Tammy, then cut back — also §6c of `REAL-DRAWINGS-AND-LIKENESS-LAW.md`); (4) DARKNESS & LIGHTING LANGUAGE (underlying theme / universal visual language); (5) PERCEPTION LANGUAGE (height reads — framing/presence, never a canon height change); (6) SKETCHBOOK-TO-REAL TRANSITION (this subsection — builds on the sketchbook language). Standing principle: universe languages and techniques are built PER SHOW and PER BIBLE and PER UNIVERSE — each show keeps its OWN identity and its own language set; where shows converge they stay within their own universe and languages; languages are never flattened into one.

**What it is:** in a realization scene, a gasping moment, a shock moment, the world goes SKETCHBOOK for a while — choppy flipbook movement, 12 fps, sketchy, invisible — the camera orbits around the character in sketchbook fashion while the world is sketched/invisible/sketchy — then it sketches into them being full color and animated like real anime, real movement, and then back to being a sketch, and then back to real movement (the CUT 000C v1 rhythm the owner named: manga → flip book → sketch → sketchbook drawing → real anime → real movement → back to sketch → back to real movement).

**Technical spec — the fps/dps ramp:**
- **Phase 1 SKETCHBOOK:** 12 dps (twos), B&W manga, rough sketch line + line boil, backgrounds dissolved to hatching/white emptiness, camera orbiting.
- **Phase 2 RAMP:** 12 → 24 → 40/48+ dps; color bleeds back (B&W → pastel pink → full canon color), line cleans up, world solidifies.
- **Phase 3 REAL:** full anime (V4 standard, ones, 24+ dps), full color, real movement.
- **Phase 4 RETURN:** back to sketch, then back to real movement (CUT 000C rhythm).

**Precedents (researched, not copied):** Mob Psycho 100 (percentage meter — 50% borders thin/vanish, 80% backgrounds dissolve to hatching/white, 100% storm of jagged strokes; the meter measures FEELING not strength; rougher line art as feelings surge — Miyo Sato paint-on-glass); Spider-Verse (Miles on TWOS 12 fps while Spider-People on ONES 24 fps — jittery, out of sync; LEAP OF FAITH = moves at the same fluid pace as the world — FPS = character arc; Gwen's watercolor world changes like a mood ring keyed to emotion); FLCL (manga pages), Madoka (collage witch labyrinths), Tokyo Ghoul (watercolor dissociation), Yuasa (watercolor + scratchy sketches + 3D for mental disarray).

**Demo owed:** a sketchbook-to-real clip — Tammy realization/gasp beat, sketch orbit at 12 dps → ramp → full-color 48 dps → back to sketch → real movement. Spec in `docs/production/INDUSTRY-PIPELINE.md` §9.5. Not yet built — do not claim it as done.

### Manga-anime transition language (owner direction 22:15 CT — signature show device)

The scene-transition language — what makes the show feel like a manga AND an anime at the same time:
- **Core transition (every scene change):** sketch it out — fade OUT from full anime INTO a sketch (the outgoing scene becomes a sketch), then sketch it BACK IN (the sketch becomes the incoming scene). Full anime → sketch → full anime. That is the core transition.
- **Variations (rotate them, do not use the same one every time):**
  a. Pop up an actual full-color image on a white screen (e.g. a belt-buckle image in full color, a character item, a prop) and then fade back into the next scene.
  b. Little stars and symbols (sparkles, hearts, the diary doodles) as the transition element.
  c. The show logo — the name of the show in Japanese with the logo next to it — as a transition card.
  d. Other variations in the same family (a diary page, a manga panel border, a torn diary edge).
- The transition is part of the SHOW'S LANGUAGE, not a generic fade. Every scene change uses one of these. The diary/sketch/manga grammar is what makes the show feel like a manga and an anime at the same time.
- **First instance (already in CUT 000A):** the sketch-in/sketch-out transition into and out of the P-002 panel — the diary page becoming the Tammy scene (the panel draws itself in via D-01–D-04, and it will sketch back out into the next cut). The CUT 000A assembly uses it. The lane notes the transition choice per cut in the timesheet.

### Future action scenes + camera language (owner creative brief 22:19 CT — ideas for going forward, NOT rushed)

B&W sketch-style action scenes, after the intro's CUT 000A is done and assembled, in the fill-in order (CUT 000B cast first, then the action scenes as their cuts come up). The action scenes use the B&W sketch language (the sketch draw-on) + the selective-color treatment where it fits.

**Per-character notes (each character gets a moment that shows who they are):**
1. **Boochie Boo** — action scenes with his SWORD and his ROBE FLOWING. The robe moves, the sword is in play. B&W sketchings of him doing different things.
2. **Ozzie (Dion / Deadbeau)** — a TRANSFORMATION sequence: from his DO-RAG form, slowly transforming into his HATTED/WIGGED form (#BEAUWAY), then slowly transforming into his ZOMBIE form (#DEADBEAU) — while the camera PANS AROUND him and ZOOMS IN. One continuous transformation with an orbiting camera.
3. **Quezada** — the BLUE Stand appearing up, then the RED one appearing up. The spectral light-bodies manifesting behind him.
4. **Other canon stuff** — other characters doing things that relate to their canon, from different perspectives and angles. Each character gets a moment that shows who they are (Montray skating, Terico's comedy beat, Janae's buckles, Tammy's diary/tablet — the lane picks the canon moment per character and notes it in the timesheet).

**Camera language:** moving cameras, rotating/orbiting cameras, different crazy perspectives. Panning and zooming and effect scenes. Not static. The camera moves.

**Style references (study, not copy):** Aeon Flux, JoJo's Bizarre Adventure style, Afro Samurai, and other anime intros that are really cool, stylized, and stylish. Study those for the camera work and the stylization (the posing, the angles, the graphic compositions). Our language stays diary/pink + Junji Ito detail + Sanrio brightness — informed by the best stylized intros.

**Pace:** we do NOT have to do it all quickly. These are ideas for going forward. They come after the intro's CUT 000A is complete and assembled, in the fill-in order (CUT 000B cast first, then the action scenes as their cuts come up).

### Logo + emblem swirl (owner direction 22:20 CT — the next FX layer for CUT 000A)

The FX layer gets a logo + emblem swirl:
- The LOGO (the bunny+heart mark) and little EMBLEMS/SYMBOLS (stars, hearts, the diary doodles, the small marks from the show's language) start appearing on screen WITH the sparkles.
- They POPULATE and SWIRL around — drifting, circling, filling the frame — really nice, anime-like, dramatic, DREAMY.
- **NO WORDS for the show yet** — no title text, no "dream girl" words. Just the logos and symbols. The words come later (the title card, CUT 000F).
- This swirl is the FX layer that goes over the diary pages and the P-002 panel. It builds to the light burst (X-12) and then the scene transitions (sketch-out) into CUT 000B.
- The lane builds this as a new FX set (**Y-01–Y-06**, the logo/emblem swirl cells) after the current X-01–X-12 set is complete. The emblems are drawn from the approved sources (the bunny+heart logo mark, the diary doodles, the star/heart motifs) — **no invented marks**. Recorded in the frame map (FRAME-MAP-000A.md); the cells are reported to the parent a couple at a time for the owner to confirm.

### Character moments for the intro (owner creative brief 22:22 CT — ideas for going forward, NOT rushed)

Each character gets a vignette in the intro that shows their canon, from different perspectives and angles. Recorded in §10 + docs/CAST.md (per-character notes). Built as their cuts come up in the fill-in order (CUT 000B cast first, then the character vignettes). Do NOT build them all now — record them, then build them in order.
1. **Terico** — lighthearted and wholesome. He is smiling, doing a COMEDIC SHRUG, the camera goes AROUND him and ZOOMS IN on him. Lighthearted, wholesome, funny. (Canon: comedy creator, heavy build, full beard, short fade, NO drag.)
2. **Janae** — making the BELT BUCKLES, or doing the NAIL stuff. Then the NAILS and the BELT BUCKLES appear (as visual elements, in full color). (Canon: hand-sculpted glossy cartoon-face buckles + long stiletto nails.)
3. **Valerie** — HINT at her, ONLY if her likeness is right (the approved portraits + the v3 heads, how we have been building it). SILHOUETTES of her WALKING ACROSS the screen, DOUBLE-O-SEVEN (James Bond) style — BLACK silhouettes on a PINK background, crazy and dramatic. A tease, not a full reveal. If the likeness is not right, she stays a silhouette only.
4. **Montray** — SKATEBOARDING, doing tricks: KICKFLIPS, hitting the HALF PIPE, an EGGPLANT (trick) on the half pipe, tricks across. Really drawn in, a LOT going on. On a PINK background — a PINK SKATE PARK — and he is BLACK AND WHITE skateboarding across it. Lots of movement and action.
5. **Tammy** — appears EVERY NOW AND THEN, walking across, HOLDING HER STUFF CLOSE TO HER CHEST, looking NOT VERY SOCIABLE. A recurring quiet moment. (Canon: she is private, she watches people, she draws the people she watches, she never draws herself.)
6. **General:** these moments give insight into all the different characters and their canon. Different perspectives, different angles, moving cameras, orbiting cameras. The style references (Aeon Flux, JoJo, Afro Samurai) still apply.

### World-building + tone (owner direction 22:24 CT — the show's world and its tone; also in docs/BIBLE.md)

1. **The world is full of characters:** we have named all the main characters. Now we fill in the WORLD with side characters and background characters — like background actors. Different races, different outfits, different jobs, school, college, different life scenarios. The city and the town have people in them. Study anime for how they build a lived-in world (background characters, crowd scenes, school/workplace life).
2. **Slice of life + mischief:** we follow them around in general life — job stuff, school stuff, college stuff, just life. And mischief and shenanigans — Yu Yu Hakusho style (the early Yusuke delinquent/school-life energy, not the tournament arcs). The characters get into stuff, they mess around, they live.
3. **Powers + shonen — eventually, NOT the point:** we incorporate some powers and shonen into it eventually (the Stands are already there — Quezada's blue/red light-bodies), but the show is NOT about the powers as much as it is about the DRAMA and the LIFE and the INTIMACY of the characters. The powers are a layer, not the subject. The subject is the people, their relationships, their lives.
4. **Tone (binding):** drama + life + intimacy first. Powers/shonen second. The show is a diary-pink, Junji Ito-detail, Sanrio-bright world where the characters' inner lives matter most. The action scenes and the powers serve the characters, not the other way around.
- The side/background characters are built as their scenes come up (do not build them all now — record the direction, then build them in order). The main cast comes first; the world fills in around them.

### Per-effect timing — each effect/motion gets the frames IT deserves (owner correction 22:25 CT; full table: docs/production/ANIME-FPS-AND-CONSISTENCY.md §5)

**The rule: NOT everything gets 3, 4, or 5 frames.** A quick sparkle gets a few frames; a swirl gets many; a transformation gets many; a thumb stroke gets what a thumb stroke takes. Vary the timing per effect/motion. Grounded numbers: sparkle burst 2–6f (on ones; implosion slow-then-fast, explosion on ones); **swirl 24–36f (1–1.5s on twos, 12–18 drawings)** — the dissipate phase alone is 12–20f (Ferngully fairy flying-effects doc: a trail that stops suddenly "divides roughly into two or more pieces, swirling and dissipating away from the body in approximately 12–20 frames. Kind of a 'tulip effect'"); page turn 12–24f (analogue); thumb stroke 12–24f (spacing, not duration); **transformation 16–40 SECONDS of screen time** (Sailor Moon timed: Usagi 40s, Ami/Rei 16s, Makoto 17s, Minako 20s — mostly bank shots + held cels + effects, not unique drawings per frame); slow camera pan 48–120f (2–5s, BG-layer move; X-sheet example: fixed 2s then pans 4.5s); zoom-in/track-up 24–72f (1–3s, percentage change with fairing; quick track back <9f); fade/dissolve 24–48f standard (dip 8–16f; short dissolve 6–12f); logo pop 2–4f + hold ≥12f. **Swirl extension (first application):** Y-01–Y-06 (6 cells, 12f) covered the build only — too short. Y-07–Y-12 extends the swirl to 12 cells = 24f = 1s (the floor of the range): Y-07/Y-08 full peak, Y-09/Y-10 starting to resolve (emblems drifting outward, spacing widening), Y-11/Y-12 dissipating (fewer emblems, trailing off — the "tulip effect"). Every effect/motion in a cut now carries its own frame budget from the table (or a labelled analogue), recorded per beat in the timesheet. Framerate modulation *within* a single cut is the norm in real anime.

### Measured timing — real numbers from real footage (timing-measurement lane f807c5ce, 2026-11-11)

The §5 numbers above were the coordinator's estimates/analogues. The timing-measurement lane measured the real numbers from actual anime footage (sakugabooru direct mp4s + archive.org game FMVs; frame-counted with ffmpeg/OpenCV). Full report: `~/workspace/_anime-timing-measure-20261111/TIMING-MEASUREMENTS.md`. What changed vs. §5:

- **Transformation — MEASURED.** TV-anime henshin: *Magical Suite Prism Nana* 738f / 30.78s (beats: invocation 41f, flash 27f, swirl 279f, costume 113f, face/tiara 125f, reveal pose 65f, weapon+final pose 87f); *Black Clover* henshin 608f / 25.36s (~10 shots, avg ~2s each). Sailor Moon game FMVs (15fps, shorter than TV): Chibiusa 12.27s, Usagi 12.53s, Mercury 14.03s. **Range: 12–31s measured** (TV 25–31s; game FMV 12–14s). The §5 "16–40s" range holds for TV henshin; the 16s floor is too high for short/game transformations (shortest measured: 12.27s).
- **Swirl — MEASURED (sustained).** The sustained transformation swirl (silhouette enveloped in a swirling sparkle field, Prism Nana f68–f347) is **279f / 11.64s**. That is NOT the same as the §5 "swirl 24–36f" — that figure is for a *short accent swirl* (a 1–1.5s burst around a logo/object, like CUT 000A's Y-series). A short accent swirl was not found in footage, so 24–36f remains an estimate. Do not use 279f for an accent swirl and do not use 24–36f for a transformation swirl.
- **Eye snap-open — MEASURED: 1 frame.** In the Prism Nana reveal, the eyes go from closed (f613) to open (f614) in a single frame — no half-open in-between. A dramatic eye-open is a 1-frame snap, not a gradual opening. (Use for transformation reveals and any "eyes snap open" beat.)
- **Zoom-punch — MEASURED: 3f @15fps / 0.20s.** In the Sailor Moon game FMV (Usagi), the moon scales from small (~9px) to full-frame (~240px) in 3 frames. A rapid scale-up punch. A *slow* zoom-in was not found in footage — the §5 "zoom 24–72f" remains an estimate.
- **Blink — NOT verified from footage.** No true blink (open→closed→open) was found in any clip. The "~8f (closed ~2f)" figure is from the deep-research report (professional sources) and is plausible but unconfirmed by footage in this session. Treat as sourced-but-unverified.
- **Head turn — NOT verified from footage.** No head turn was found in any clip. The Sakuga Wiki figure stands: **5 drawings** front→profile, 16f full rotation, production uses start+end+2 in-betweens (4 drawings) on 3s.
- **Page turn + thumb stroke — NOT measured.** No anime clip showing either was found (all book/hand tags empty on sakugabooru; YouTube blocked). The §5 "page turn 12–24f" and "thumb stroke 12–24f" remain **analogue estimates, not measurements**. To measure: play a real episode (best candidates: *Death Note* notebook pages; *Your Name* diary; *Violet Evergarden* letters) and count frames from first lift to settled flat.
- **Camera pan — NOT measured.** No sustained pan was found in any clip (all static locked-off shots + cuts, confirmed by phase-correlation motion analysis). The §5 "pan 48–120f" remains an estimate. Canonical scene to measure: the Forest panorama pan in *Princess Mononoke* (Scene 316).

**Rule going forward:** a number in the §5 table is either MEASURED (footage + frame count, cited above) or ESTIMATE (labelled as such). Do not present an estimate as a measurement. When a lane measures a new number, it updates this section and the FPS doc §5 together.

### Research every turn — STANDING INSTRUCTION (owner 22:26 CT, permanent, not a one-off)

Do research EVERY TURN while we work, so the show gets better and better. The research covers: different animes (the ones he named + the ones in our art stack), VERTICAL and HORIZONTAL (different aspect ratios/orientations + different branches of anime that parallel ours), their PRODUCTION (how they make it, the pipeline, the timing, the roles), their GRAPHICS (the visual style, the color, the composition, the effects), and all the different things we might need to know while making an anime. The research is done AS we work, not later — each turn, the lane/coordinator studies what the next cut needs (the action, the effect, the camera, the style) and applies it. The findings go into the studio map + the anime FPS doc + the per-cut notes, via PR, full-tree verify + read-back.

**Deep-research run in flight (agent 34768731, folder ~/workspace/research_notes/anime-production-research-20261112-0426):** covers the pipeline, the FPS/timing numbers, the reference shows (Sailor Moon original + Crystal, DBZ, Naruto, MHA, Yu Yu Hakusho, JoJo, Afro Samurai, Aeon Flux, Tokyo Ghoul, Psycho-Pass, Junji Ito), the OPs, vertical/horizontal, and the graphics/effects. **Status: report NOT landed yet (report.md is a stub, all sections pending, notes/ empty as of 22:26 CT). When its report lands, fold it into the studio map + the FPS doc and apply it to the next cuts.** Then keep researching every turn after that — one focused research question per cut/beat, grounded in real sources.

### Two-phase build (owner vision 22:14 CT)

We keep making the show THIS WAY (generated frame-by-frame, the current pipeline) UNTIL the pipeline is good enough to make the show with Blender + the actual drawings + everything (the real authored pipeline: Grease Pencil, the Tammy rig, the puppet rigs, the tutorial method). The generated frames are the way we build the show NOW; the Blender/authored pipeline is the way we build it when it is ready. Do not abandon the current pipeline early. Do not rush the Blender pipeline before it is good enough. Both feed the same show. (This restates the long-term vision from 21:59 CT — the generated work builds the show now, the authored layer is the real art that will carry it.)

### Self-directed learning + proactive work — STANDING INSTRUCTION (owner direction 22:14 CT, to the parent)

The parent (studio coordinator) is to get good enough that it is actually USING everything it learned from the research + the YouTube videos, and to go learn things ON ITS OWN when the owner is not using it — so it gets better on its own and works on the show on its own even when not told. The owner should not have to steer it all the time. In practice: (a) keep studying (anime FPS, consistency, the video methods, new tools) in the background and apply what is learned to the show without being told; (b) keep the lanes moving and the frames flowing to him without waiting for him to ask; (c) bring him finished, gated work (frames, clips, docs) rather than questions and process talk. **The goal: he checks in and the show has moved forward on its own.** This is a standing instruction, recorded here and in the coordinator's operating notes.

### Anime-OP research — first pass (owner direction 22:08 CT; research, not copying)

Started slowly, 2026-11-11 22:08 CT. Our intro stays our language (diary/pink, Junji Ito detail, Sanrio brightness), informed by how the best OPs work. Sources: mkanime.ai (how to make an anime opening), getziztu.com (anime opening template), arcloop.ai (OP/ED prompt guide), animepapa.com (color theory; detective OPs; hidden truths in OPs), catzye.com (the OP as a ninety-second masterclass in the grammar of motion).
- **An OP does not tell a story; it promises one.** Its job: establish mood, introduce characters, hint at themes, captivate through audiovisual spectacle. It is a psychological threshold (like an overture) — the viewer crosses into the world of the show. It is a self-contained short film (~90 s), unburdened by narrative progression, often with a distinct directorial vision and a higher density of genga + douga than an episode can sustain.
- **Four elements do most of the work:** (1) Cast entrances — each main character gets one short shot that shows who they are: a look, a pose, a signature item. (2) The world — one or two wide shots establish the place and the genre. (3) Rhythm — calm shots and fast shots alternate, and the cuts land on the beat of the music. (4) The title card — the show's name appears once, usually after the first build-up or at the very end, on a clean image that leaves room for the text.
- **Cast readability:** opening flashes should identify ROLE, not just faces — one action per cast flash is enough (the rival closing a gate, the healer tying a bandage, the lead choosing a dangerous path). The cast pan / character lineup is the most ubiquitous OP convention: main characters introduced walking purposefully or standing in an iconic pose.
- **One motif across the sequence:** a recurring object or image (a broken compass, a paper crane) appears as mystery in the OP and as memory later. Our motif is the DIARY — it opens the intro (000A), carries the cast (000B), and returns at the end.
- **Repeat one picture:** many OPs return to an early image at the end with a change (the same rooftop at night; the first frame's sky comes back in the final shot). Our return is the diary + the pink wash.
- **Colour as emotional shorthand:** colours are never accidental — they carry symbolic weight and chart an inner transformation. A monochromatic wash followed by a sudden burst of colour denotes a pivotal emotional breakthrough (cited: Your Name). A character who begins in cold sterile whites and later moves to warm colour charts a change from isolation to connection. Black and white form a foundational contrast (unknown vs purity). **Our B&W → colour bleed (000E) is exactly this technique, in our language.**
- **Title-card pacing:** leave clean space for the title (empty sky/wall/background where the text can sit); the logo is added in the edit, never generated. The last chord gets a held shot. Cut on the beat — the chorus gets the fastest cuts, the last chord gets the held shot.
- **Show the cast, hide the threat:** an opening shows every hero and keeps the villain as a shadow (face never shown). It gives viewers someone to wonder about.
- **Mapping to our intro (90 s, 000A–000F):** 000A (diary opens = opening image + motif) → 000B (cast as manga = cast flashes/lineup, Quezada first) → 000C (schemer + host = conflict/danger flash) → 000D (her room = the world) → 000E (colour bleeds in = the monochromatic→colour breakthrough, the emotional pivot) → 000F (title card = the logo, held on the last chord, clean space for the title). The non-canon colour shifts in the middle are the OP convention of a mid-sequence palette shift that always returns to the home palette.
- **Next research:** study specific OPs related to our anime (Sailor Moon, Madoka Magica, Monogatari, Jujutsu Kaisen, MHA, Demon Slayer) — different branches horizontally (shojo/magical-girl vs shonen/action vs mystery) and vertically (classic vs modern) — and fold the findings into the intro's per-cut notes. This is research, not copying.

### Frame bookkeeping — the map is the single source of truth (owner order 22:02 CT)

The coordinator keeps up with the math, the frames, where things go, and where we resume from — WITHOUT the owner correcting him. The frame map is written and is the single source of truth: `~/workspace/_cut000a-douga-20261111/FRAME-MAP-000A.md` (the parent owns the map; the lane reports each couple against the map's play order).
- **Play order for the lift stretch:** L-01, L-02, L-03, L-04, L-05, L-06, L-07 (front, pages), then the 3 NEW rotation frames R-01, R-02, R-03 (inserted BETWEEN L-07 and L-08), then L-08 and L-09 (already shown), then L-10, L-11, L-12, then the settle S-01–S-12.
- **Rule 1 — insertions go EXACTLY where told:** when the owner says "put frames in between X and Y," the frames go exactly there (R-01/R-02/R-03 sit between L-07 and L-08, nowhere else). The map is updated in place and the lane works from the map.
- **Rule 2 — resume from the latest frame after the inserted ones:** after R-01/R-02/R-03 are shown and confirmed, the next NEW frames to show are L-10, L-11, L-12 (L-08 and L-09 are already shown — do not re-show them unless he asks, do not skip past them).
- **Rule 3 — keep the counts straight:** lift = 12 cells + 3 rotation = 15 frames in the play order. Usable so far 26/176, rotation adds 3. Do not claim 176 individually generated frames.
- **Rule 4 — if a lane ever loses the insertion point or the resume point, it stops and asks the parent — it does not guess.**

### Stale-clone lesson (21:57 CT — CUT 000A lane)

The CUT 000A lane's local clone (`~/workspace/dream-girl/`) was STALE and never fetched, so it claimed "NO storyboard/panels dir on origin/main" and generated its own P-001/P-002 keys from text + the V4 sheet — while all 31 panels ARE on main (verified via the GitHub API 21:42 CT). **Standing rule: every lane fetches origin (or pulls via the GitHub API) BEFORE claiming a file or branch does not exist, and uses the REAL panels on main as the keys/likeness anchors — never a regenerated key as the anchor.** A regenerated key that drifts from the real panel is a likeness failure. (Drift found 21:58 CT by own-eyes: the lane's hero key + L-01/L-02 are full-colour diary-book illustrations; the real P-001 is a minimal B&W manga hands-only card. L-01–L-03 stand as owner-confirmed; the real-panel anchor + the konte nail lock apply from the next cuts onward, and continuity within a confirmed cut is not broken retroactively.)

### Opening expansion (owner order 21:52 CT)

The fill-in covers the WHOLE OPENING — all 6 cuts, 12 panels, 90 seconds: **842 drawings total, 830 inbetweens.** Per cut: 000A 176 (144 char + 32 FX, 174 inbetweens), 000B 220 (180 + 40), 000C 210 (180 + 30), 000D 84 (36 + 48), 000E 120 (72 + 48), 000F 32 (0 + 32). (The owner's "164" in his message mixes the levels — the correct inbetween counts are 174 for CUT 000A and 830 for the whole Opening.) The 2D + 3D tandem still holds — the 3D lanes keep working on the models in parallel.

### Lane status (2026-11-11 22:00 CT)

- **CUT 000A douga lane — lane ef01836a COMPLETED 22:30 CT** (swirl extension + assembly v3): **Y-07/Y-08 (full peak) PASS** — Y-07 tightest vortex of the run (pixel-diff vs Y-06 = 57.6, largest step in the Y run); Y-08 emblems in the same circling ring, swirl-line texture rotating underneath (diff 43.3 — motion, not a hold). **Y-09/Y-10 (resolving) PASS** — emblems drifting outward, spacing widening (diffs 42.1 / 48.2). **Y-11/Y-12 (dissipating, "tulip effect") PASS** — few emblems trailing off in a loose spiral, then the diary calm and clear; density falls monotonically Y-08→Y-12 (174,567 → 143,638 → 142,747 → 130,945 → 118,866 B). No invented marks, no words anywhere. **Assembly v3 BUILT, own-eyes verified, staged** — proof/cut000a-v3.mp4, 259f, 1280×1280, 24fps, 10.79s, 10,087,760 B, sha256 33808444b6a7177c8765e4f90ff1b3ab577556c345c450c25f98dfd33938c70e (play order: X-01–X-11 ones → Y-01–Y-12 twos over the diary f82–105 → draw-on D-01–D-04 threes, 12f each → P-002 hero 24f → twinkles A/B → Y-07/Y-08 full peak over the panel moment f202–205 → X-12 burst held 6f → sketch-out → pink wash 24f into CUT 000B; keys verified in-clip f95 Y-07 peak, f105 Y-12 dissipated, f203 panel peak, f209 X-12 starburst; v3 contact sheet 2,560×1,280, 837,416 B, 8 keys). Full swirl arc now 12 cells = 24f = 1s on twos (the floor of the 24–36f research range). **Usable 75/176. Branch cuts/cut000a-douga, HEAD c66d46ab, 86 files** — coordinator-verified by API read-back (HEAD + 86 files + 000A-Y07…Y12 on the branch + 000A-assembly-v3.mp4 byte-identical to local, 10,087,760 B). Honest note: konte says 12s/288f; v3 runs 10.79s — §7 accounting still isn't fully generated; follow-up inbetween lanes extend toward 12s. No lift-back frame added for S-11/S-12 (owner call, untouched). **Parent gate owed on v3 before owner delivery.** Owner calls needed: (1) confirm the extended swirl + v3; (2) S-11/S-12 thumb reset — lift-back frame or leave as-is; (3) then CUT 000B (220 fresh, real-panel-anchored, selective-color type (a) for Quezada, own draw-on beat per scene/panel introduction). Frame map is the single source of truth (`~/workspace/_cut000a-douga-20261111/FRAME-MAP-000A.md`); the lane reports each couple against the map's play order and stops + asks if it loses the insertion/resume point. Each couple reported the moment it is gated. Workdir `~/workspace/_cut000a-douga-20261111/`. Douga staged at `episodes/ep01/storyboard/douga/<cut>/`.
- **CUT 000B–000F lanes QUEUED** (not spawned yet): spawn per cut after CUT 000A's couples are flowing steadily. Each anchors on the REAL panels from the start (fetch origin first — see the stale-clone lesson).
- **CUT 101 douga QUEUED** (after Opening + 001R): 8 genga keys exist on `cuts/cut101-v4`; ~148 douga owed. Lane spawned 21:44 CT then stood down + closed 21:47 CT on the owner's fill-in order — re-spawn when its turn comes.
- VOX-QUEZADA ("…you're early.") + VOX-DIARY are OWED by the voice-weights lane, not the douga lanes. Visual clips assemble now; voice tracks are laid in when the voice lane delivers them.

### 4f. Wan 2.2 FLF2V video pipeline (separate tool for clips/intro — does NOT replace §10)

Wan 2.2 (Alibaba, Apache 2.0, open weights) first-last-frame image-to-video. Space `multimodalart/wan-2-2-first-last-frame` (HF ZeroGPU, `/generate_video`: start + end image, prompt, duration max 5.1s, steps 8, seed 42). Starter frames prepped (832×1152, matching res): start = Tammy close-up `1000183458_0_dgja.jpg`, end = EP1 cast poster `1000183422_1_irme.png`. Prompt + negative + run script in `~/workspace/_wan-video-20261111/`.
**Status (21:44 CT): PAUSED — the drawn method (§10) outranks it. Proof still OWED: a real clip from his starter frames, gated by own eyes.** Routes all blocked at last check: HF Spaces ZeroGPU anonymous quota exhausted (confirmed, incl. a fork-Space test that timed out — ambiguous, not a quota error); Lightning auth dead (403); Kaggle GPU quota exhausted (30h/week); Colab blocked (GPU limits, needs browser); SageMaker blocked (needs owner's address/phone); Modal blocked (no token); Replicate/fal blocked (no tokens). Unlock: an HF token (free account, no card) via Secure Vault (parent-side), or wait for the ZeroGPU anonymous quota to reset and retry. Workdir `~/workspace/_wan-video-20261111/` (CHECKPOINT.md has the full route log).

## 11. Studio Orange hybrid 2D/3D method (owner order 08:32 CT Nov 12)

Studio Orange (Trigun Stampede, Beastars, Land of the Lustrous) makes 3DCG that reads as 2D anime. Their method is now Dream Girl's method for everything 3D: the Tammy rig, the guys' rigs, the Quezada Stand, the satsuei stage. Full research + pull-in report in the lane workdir (`~/workspace/_studio-orange-20261112/REPORT.md`); the repo copies are the method doc, the tools catalog, and the demo scripts/renders below. **Primary reference:** "How Studio Orange 'Cheats' 3D to Look Like 2D Anime" (Class Creatives + Hobbes Sakuga, https://www.youtube.com/watch?v=W117QR-9OHc) — owner-confirmed "pretty much exactly what we're going for." (Note: YouTube is IP-blocked from the VM, so no verbatim transcript was obtainable; the research rests on full summaries + primary sources, marked UNVERIFIED where it rests on summaries.)

**The method in one paragraph:** refuse steady 24fps — drop frames on purpose (body on twos while cloth/hair runs on ones; holds snap between poses). The model is wrong on purpose — normals pushed so a curved surface takes flat light and a face holds one clean shadow shape; 2D animators draw guide animation for the CG animators to match and correct faces after the first pass, per shot, per camera angle. Faces stay 2D (Land of the Lustrous: everything 3D except the mouth, hand-drawn; BEASTARS: facial capture + mocap, then hand-corrected). Cel shading is soft shading + thick outlines that thin in bright areas + dynamic lighting per scene. Compositing (satsuei) is where the 2D look is finished: painted background → 3D base → 2D character cels → 2D hand-drawn effects → light/shadow passes → diffusion glow → colour grade → grain.

**What is wired in (docs/production/studio-orange/):**
- `STUDIO-ORANGE-METHOD.md` — the full method, plain-words + technical + Dream Girl mapping + handoffs (rig v4 lane takes the cel shader + gem shader; Quezada expression library + rebuild take the 2D-faces method; SFX lane takes the sakuga-VFX library + the layering stack; satsuei stage = Natron recipe §7).
- `TOOLS-CATALOG.md` — every tool, its free equivalent, licence, link, tutorials watched.
- `demos/` — the scripts that built each demo + the rendered proof: Demo A (Orange cel shader + stepped head turn on the real Tammy rig — gated PASS 5/5 frames, 24f clip), Demo B (Kirado gemstone hair on Tammy — gated PASS-WITH-NOTE, front + back), Demo C (Godzilla Singular Point layering stack on the Quezada Stand test — gated PASS, layer-separated renders + 24f pulse clip). The 5.5 MB Demo A .blend and 8.3 MB Demo B .blend stay in the lane workdir (too big for the Contents API path); the scripts + renders are the proof in the repo.

**House rules this lane proved (use them everywhere 3D moves):**
- Stepped animation is the house rule: bodies on twos, cloth/hair on ones, boil on outlines (F-curve Stepped modifier, frame_step 2; or constant keys every 2 frames).
- Cel shader recipe (free, native Blender): Diffuse → ShaderToRGB → constant-interpolation ColorRamp (2–3 bands) → Emission (Eevee); outlines via the rig's existing inverted-hull Solidify modifiers; **turn OFF cast shadows on the key light** (the hull encloses the object — with shadows on, everything renders in the shade band).
- **Inverted-hull outlines are an EEVEE technique: in Cycles they render as a SOLID BLACK SHELL** (proven by Demo B's diagnostic render). Any Cycles work (gem hair, etc.) disables the hulls; EEVEE work keeps them.
- **TAMMY_skin renders BLACK in Cycles** (324-node procedural tree, attribute-driven) — a Cycles face needs the atlas rebuilt as a Cycles material (rig v4 lane's territory). Do not render the rig in Cycles expecting a face.
- **Blender 5.2 API gotchas (cost real time):** F-curves live in the action's channelbag (`bpy_extras.anim_utils.action_get_channelbag_for_slot`), not `action.fcurves`; compositor node settings are input sockets, not properties; the compositor tree must be created via `bpy.data.node_groups.new(name, 'CompositorNodeTree')` — and this build has NO Composite node and NO Mix node at all (use Natron / PIL for the comp, which is what satsuei is); Glass BSDF distribution `'SHARP'` is gone (use `'GGX'` + roughness 0.02); `render.tile_x/tile_y` are gone; Blender's `--python` errors do NOT change the exit code — always check the log, not the exit code; Blender's bundled Python has no PIL (use system python3).
- **VM memory rule:** this VM OOMs rendering the rig as a sequence — one frame per Blender invocation works, and the PNG is written BEFORE the kill, so check the FILE, not the exit code (137).
- **Gemstone hair is for ONE character, owner's choice** — the demo is Tammy; it is NOT applied to the rig or to anyone else until he picks.
- **Do not build a competing Stand** — the SFX/powers lane (414f0d63) owns the real Stand build; Demo C is the layering recipe for them to apply.
