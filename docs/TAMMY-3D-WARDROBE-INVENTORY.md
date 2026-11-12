# Tammy 3D — wardrobe / hair / look inventory (build queue for the v2 swap system)

Started 2026-11-11 (owner order t27u). **Not built yet**: the base model is perfected first;
then each look below becomes a swappable layer on the SAME `TAMMY_rig` (one shared armature).
How a layer plugs in: `rig/tammy-3d/README.md` → "Modular layers / swap system".
Look IDs L1–L13 follow `episodes/ep01/cut001r-tammy-puppet/TAMMY-LOOKS-INVENTORY.md`
(the photo sweep). Short descriptions come from that sweep and the sheet titles; the ones
marked (viewed) I opened myself this pass.

| # | Status in 3D | Sheet(s) of record | Look (short) | Hair layer |
|---|---|---|---|---|
| 01 | **BUILT (v2 default, `dg_outfit = 1`)** | `designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp` (viewed) | L9: black cable-knit off-shoulder short sweater dress, long sleeves, ribbed collar/cuffs/hem; spiked choker; bat-wing heart pendant on a chain; chest + cheek crosses; ear piercings | cobalt sleek long (built, `dg_hair = 1`) |
| — | **BUILT (base)** | `designs/tammy-basebody-OWNER-20261111.jpg` (viewed), `designs/tammy-basebody-sheet-v1.jpg` | bare base body of record (adult, 31); modular cobalt hair layer plates | — |
| 02 | queued | `designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg` (viewed), `designs/tammy-outfit2-pieces-settei-OWNER-20261111.jpg`, `designs/tammy-sheet5-outfit2gothic-rigsheet-v1.jpg` | L5: long-sleeve black gothic bodycon dress with white/silver filigree, spiked choker, plush bear crossbody bag, combat boots | cobalt sleek |
| 03 | queued | `designs/tammy-wardrobe1-blackhair-horrorbikini-OWNER-20261111.jpg` | L2: skull/heart-print bikini, black knee socks, spiked choker | long black |
| 04 | queued | `designs/tammy-wardrobe2-platinum-pinkbikini-OWNER-20261111.jpg` | L3: pastel pink halter bikini | platinum long |
| 05 | queued | `designs/tammy-wardrobe3-pinkhair-bunnyhat-OWNER-20261111.jpg` | L4: plush bunny hat with long ear flaps, pink halter top, heart-lock choker | bubblegum pink |
| 06 | queued | `designs/tammy-wardrobe4-blondefro-croptee-OWNER-20261111.jpg` | W4: crop tee | blonde fro |
| 07 | queued (sheet not approved yet) | `designs/tammy-wardrobe6-witch-mesh-v1.png` | L11: witch / rhinestone mesh | — |
| 08 | queued (sheet not approved yet) | `designs/tammy-wardrobe7-fishnet-cap-v1.png` | L12: fishnet + "GET SMOKED" cap | — |
| 09 | queued | `designs/tammy-wardrobe8-velma-v1.png`, `designs/tammy-sheet12-velma-rigsheet-v1.jpg` | L13: Velma cosplay | — |
| 10 | queued (sheet not approved yet) | `designs/tammy-wardrobe9-redhair-hearttop-v1..v3.png`, `designs/tammy-wardrobe9-v3-shoulder-zoom.png` | L1: black heart-shaped strappy top, off-shoulder cardigan worn low | crimson long + straight fringe |
| 11 | queued | `designs/tammy-sheet10-greentee-fishnet-rigsheet-v1.jpg` | green tee + fishnet | — |
| 12 | queued | `designs/tammy-sheet11-pinkcatear-rigsheet-v1.jpg` | L8 family: pink cat-ear jacket, black plunge top, heart choker | long pink |
| 13 | queued | `designs/tammy-sheet13-pinkminidress-rigsheet-v1.jpg` | pink mini dress | — |
| 14 | queued | `designs/tammy-sheet14-gothfishnet-rigsheet-v1.jpg`, `-v2.jpg` | L7: goth fishnet sleeve/glove, black top, black lipstick | black + straight bangs |
| 15 | queued | `designs/tammy-sheet15-sukunafishnet-rigsheet-v1.jpg` | L10: Sukuna tee + fishnet sleeves | pastel pink |
| — | reference | `designs/tammy-variants-quadsheet-OWNER-20261111.jpg`, `designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg` | variant quad sheet; base heads + hair kit plates (hair layer source) | several |
| — | reference (superseded sheets) | `designs/media-generation-tammy-character-sheet-v1..v6*.webp` | earlier sheet passes; V4 is the sheet of record | — |

Per-layer recipe (applies to every row): pieces modelled on the v2 rest pose; weights transferred
from `TAMMY_body`; `Armature` + `DG_fit_outside_body` shrinkwrap corrective (target
`TAMMY_collider_body`); its own collection `TAMMY_WARDROBE_<nn>__<name>` (or `TAMMY_HAIR_<nn>__<name>`
with Wiggle 2 chains); visibility driven by `dg_outfit == <nn>` / `dg_hair == <nn>`; materials
from `production/materials` presets; a V4-style detail checklist with side-by-side crops.
