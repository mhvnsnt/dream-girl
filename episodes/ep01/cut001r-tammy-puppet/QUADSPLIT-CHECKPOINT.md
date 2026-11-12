# QUADSPLIT CHECKPOINT — Sheets 10–13 from the owner quad-sheet

Task: split `designs/tammy-variants-quadsheet-OWNER-20261111.jpg` (4 variants) into FOUR full
individual wardrobe sheets in the exact format of `designs/tammy-wardrobe1-blackhair-horrorbikini-OWNER-20261111.jpg`:
full-body turnaround FRONT/3/4/SIDE/BACK w/ dashed height guides + Panel 01 HEAD, FACE & BARE EARS
+ Panel 02 MODULAR HAIR LAYERS + Panel 03 SEPARATED RIG PIECES & PROPS.

- SHEET 10 = V1: black straight hair+bangs, black lipstick, green tee, dark denim shorts, fishnet arm sleeves, combat boots.
- SHEET 11 = V2: pink long hair + black cat-ear headband, black zip jacket open over dark shorts, pink heart choker, black thigh-high socks, boots.
- SHEET 12 = V3 (VELMA): brown bob, black glasses, orange turtleneck, red pleated skirt, orange knee socks, dark red Mary Janes.
  OWNER CORRECTION HISTORY (2026-11-11): 09:24 CT — Sheet 12 dropped (quad V3 = same look as refused-batch photo Velma, their Sheet 8). 09:25 CT — RESTORED by owner: "if we make another Velma sheet it's fine, it'll just be more of that outfit." BOTH Velma sheets proceed and are kept; no conflict. This lane builds all four sheets 10–13.
- SHEET 13 = V4: black bob + white flower clip, light pink ribbed long-sleeve mini dress, black thigh-high socks, black boots.

LIKENESS: quad faces + settei translation proof govern. Thick body held, warm brown skin never lightened.
HARD RULES: NO EARRINGS anywhere; no "(<IMAGE N>)" prompt tags / quad furniture in outputs.
TOOLING ORDER: (1) Gemini connector one attempt/sheet → (2) likeness chain (Kontext → Qwen rewrite_prompt=False → Horde low-denoise) → (3) built-in generation last.
LANDING: side-branch + gh api merges; commit ONLY my files; read back payload sizes from main.

## Progress
- [x] 2026-11-11 ~09:23 CT — checkpoint created; sources located on main (quad 399,216 B; wardrobe1 336,806 B; settei turnaround 317,588 B).
- [x] Studied quad + wardrobe1 with own eyes. Quad faces: soft oval, full glossy lips, winged liner, small heart/dot under one eye, brow dots; skin warm brown; body thick in all 4 variants. Wardrobe1 format confirmed (title / 4 views + dashed guides / 01 HEAD FACE & BARE EARS / 02 MODULAR HAIR LAYERS / 03 SEPARATED RIG PIECES).
- [x] Quadrant crops cut: designs/work/quadsplit/quad-v1..v4.jpg (~1030x600 each).
- [x] SHEET 10 DONE — designs/tammy-sheet10-greentee-fishnet-rigsheet-v1.jpg via built-in generation (quad-v1 + wardrobe1 refs). v1 title wrongly copied wardrobe1's title verbatim; fixed by targeted resume-edit (title only). Eye-verified: turnaround complete, black lipstick, heart mark + brow dots, bare ears, hair layers, Panel 03 complete (tee/shorts/fishnet sleeves/boots/hands). Minor: small front bald head in Panel 01 has natural lips (big close-up carries the black lipstick).
- [x] SHEET 11 DONE — designs/tammy-sheet11-pinkcatear-rigsheet-v1.jpg via built-in generation (quad-v2 + wardrobe1 refs). v1 defects: '3/4 view' was a duplicate side profile; Panel 02 header wrongly read 'JET-BACK'. Both fixed in one targeted resume-edit (true 3/4 figure redrawn; header now 'MODULAR PINK HAIR LAYERS'). Eye-verified final: cat-ear headband + pink heart choker + open zip jacket + thigh-highs all present, bare ears, likeness held.
- [x] SHEET 12 DONE (RESTORED per owner 09:25 CT — second Velma sheet, both kept) — designs/tammy-sheet12-velma-rigsheet-v1.jpg via built-in generation (quad-v3 + wardrobe1 refs), clean on first pass. Eye-verified: title correct, true 3/4 view, glasses on turnaround + bald base heads, Panel 02 header correct, Panel 03 complete (turtleneck/skirt/glasses/knee socks/Mary Janes/hands), bare ears, likeness held. Minor: Panel 02 back-layer minis read front/side rather than pure back mass.
- [x] SHEET 13 DONE — designs/tammy-sheet13-pinkminidress-rigsheet-v1.jpg via built-in generation (quad-v4 + wardrobe1 refs), clean on first pass. Eye-verified: title correct, true 3/4 view, flower clip on turnaround + Panel 02 layer, Panel 01 marks + bare ears, Panel 03 dress/clip/boots/hands (thigh-high socks merged into the boot piece — same combined convention as wardrobe1's 'Socks & Boots').
- [x] Final report to parent — all four sheets on main, sizes read back.

## Route log
- GEMINI CONNECTOR (all sheets — same credential): attempt for Sheet 10 with credential properly attached via PYTHONPATH fix → **HTTP 403 Forbidden** (revoked key, 2026-11-10). Route dead for the whole batch; recorded once, not re-attempted per sheet (identical credential failure).
- LIKENESS CHAIN tooling note: likeness_gen.py / trippedd-studio NOT present on this VM (same as Sheet 5 lane found). Chain executed via its documented primary backend directly: FLUX.1-Kontext-dev HF Space via gradio_client (script: designs/work/quadsplit/kontext_expand.py).
- KONTEXT Sheet 10: launched ~09:26 CT on quad-v1.jpg with full-sheet expansion prompt → **FAILED: ZeroGPU runs limit exceeded** (AppError: "You have exceeded your ZeroGPU runs limit") — the Sheet 5 lane's earlier runs consumed this IP's free quota. No authenticated HF token route used (not authorized).
- QWEN Sheet 10 (rewrite_prompt=False, per chain law): **FAILED: "The requested GPU duration (240s) is larger than the maximum allowed"** — anonymous ZeroGPU tier cap, same as Sheet 5 lane recorded.
- HORDE: assessed non-viable for this job per the chain skill's own verdict — img2img holds the input composition and cannot create new turnaround views/panels (would return a restyled quadrant crop, not a sheet). Not burned.
- ROUTE VERDICT: free chain exhausted for sheet composition → built-in media generation (route 3), the route that produced Sheets 1–5 and 6–9, with quad quadrant + wardrobe-format sheets as reference images.
