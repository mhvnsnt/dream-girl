#!/usr/bin/env python3
"""Write PIECE-MANIFEST.json from the cut report + lane annotations."""
import os, json, hashlib
W = os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d')
rep = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))
# rename gir entries
for old, new in [('janae-wig-gir-front-v1.png','janae-hat-gir-front-v1.png'),
                 ('janae-wig-gir-back-v1.png','janae-hat-gir-back-v1.png')]:
    if old in rep:
        rep[new] = rep.pop(old)
        rep[new]['file'] = rep[new]['file'].replace(old, new)
        rep[new]['note'] = 'GIR HAT headwear piece (Invader-Zim-style green hat), NOT a wig — the gir sheet Panel 02 is a hat panel; includes fishnet top at the bottom, rigger crops to head'
json.dump(rep, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)

DRAW = {  # name fragment -> (draw_order, peg, pivot)
 'head-base-front-v1': (20,'head','neck'), 'head-base-front-clothed': (20,'head','neck'),
 'head-base-tq': (20,'head','neck'),
 'eye-': (23,'head','neck'), 'brow-': (24,'head','neck'), 'nose-': (22,'head','neck'),
 'mouth-': (25,'head','neck'), 'ear-': (21,'head','neck'),
 'wig-': (30,'head','neck'), 'hat-gir': (30,'head','neck'),
 'torso-': (10,'spine','pelvis'), 'pelvis-': (11,'pelvis','pelvis'),
 'upper-arm': (12,'shoulder','shoulder'), 'forearm': (12,'forearm','elbow'),
 'hand': (13,'hand','wrist'), 'thigh': (14,'thigh','hip'), 'shin': (14,'shin','knee'),
 'foot': (15,'foot','ankle'), 'tattoo-sleeve': (12,'forearm','elbow'),
 'thighs-shins-pair': (14,'thigh','hip'), 'hands-stiletto-pair': (13,'hand','wrist'),
 'hoop': (26,'head','neck'),
 'ziptop': (26,'spine','pelvis'), 'pants': (16,'pelvis','pelvis'),
 'boots-pair': (17,'foot','ankle'), 'boot-L': (17,'foot','ankle'), 'boot-R': (17,'foot','ankle'),
 'star-belt': (27,'pelvis','pelvis'), 'sleeve-upper-arm': (12,'shoulder','shoulder'),
 'tattoo-forearm': (12,'forearm','elbow'),
}
def draw_for(name):
    for frag, val in DRAW.items():
        if frag in name:
            return val
    return (10,'spine','pelvis')

pieces = []
for name, info in sorted(rep.items()):
    if name.startswith('_') or 'debug' in name:
        continue
    # unused determinations
    unused = None
    if name in ('janae-piece-ear-L-front-v1.png','janae-piece-ear-R-front-v1.png'):
        unused = '14px slivers from Panel 01; do not survive scaling to figure size; head_base carries the ear silhouette under the hair'
    if name == 'janae-piece-nose-tq-v1.png':
        unused = '0% opaque at threshold 55 — the 3/4 nose is soft shading with no hard keyable lines'
    if name == 'janae-piece-brow-L-tq-v1.png':
        unused = '5% opaque — the far 3/4 brow is too faint to key; effectively empty'
    if name == 'janae-piece-head-base-tq-v1.png':
        unused = 'NEEDS REWORK — paint-out ellipses misaligned on the turned 3/4 face (visible flat patches); front head_base is the base of record'
    do, peg, piv = draw_for(name)
    entry = {"name": name.replace('janae-piece-','').replace('janae-wig-','').replace('janae-clothing-','').replace('janae-hat-','').replace('janae-prop-','').replace('-v1.png','').replace('-v1.jpg','').upper(),
             "file": info['file'].replace(os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d/'),''),
             "size_px": info['size'], "bytes": info['bytes'], "sha256": info['sha256'][:12],
             "opaque_frac": info['opaque_frac'], "draw_order": do, "peg": peg, "pivot": piv}
    if 'note' in info: entry['note'] = info['note']
    if unused: entry['status'] = 'UNUSED'; entry['problem'] = unused
    else: entry['status'] = 'READY'
    pieces.append(entry)

manifest = {
 "character": "JANAE VANENBURG II (Dream Girl #2)",
 "method": "Harmony Cutout Method (Toon Boom) — docs/production/HARMONY-CUTOUT-METHOD.md; Grease Pencil overlay FIRST, pieces filled into the overlay, pegs + hierarchy, pivots at joints, draw order explicit, assembly check vs model sheet",
 "model_sheet": "designs/janae-basebody-full-sheet-v1.jpg (bare turnaround of record, FRONT/3/4/SIDE/BACK — completed via AI Horde img2img from the owner's sanitized undergarments sheet; see BASEBODY-JANAE-FULL-CHECKPOINT.md). Everyday outfit of record: designs/janae-sheet-blackzip-v1.jpg",
 "base_pose": "FRONT view of the full sheet is the clean neutral pose (arms at sides, facing forward). NOTE: no true T-pose (arms out) exists for Janae — the turnaround front view is arms-down neutral; pieces are cut from and placed on it. The Harmony T-pose ideal is recorded as a deviation, not faked.",
 "likeness_lock": "Deep warm brown skin, never lightened. Thick/curvaceous — large bust, full soft midsection (never cinched), very wide hips, very thick soft thighs, full thick upper arms. Very long stiletto nails (identity anchor). Tattoo sleeve on ONE arm — side is INCONSISTENT across sheets (front blackzip = her LEFT arm; back blackzip = her RIGHT arm; 3/4 basebody = her RIGHT arm); lane adopts HER LEFT ARM per the locked front view and flags the inconsistency for the owner. Hair is WIGS, interchangeable. Base head ears BARE — hoops are a separate accessory piece, never baked onto the base head (owner correction 2026-11-11 10:06 CT).",
 "skin_tone_lock": "Face skin median (161,105,83) bare / (159,105,79) clothed — deep warm brown held in every piece; verified own-eyes in the v8 assembly compare.",
 "pieces": pieces,
 "unused_pieces": [p for p in pieces if p.get('status') == 'UNUSED'],
 "assembly_check": {
   "compared_against": "designs/janae-basebody-full-sheet-v1.jpg FRONT view (bare) + designs/janae-sheet-blackzip-v1.jpg FRONT view (clothed)",
   "bare_front": "PASS (v8) — torso/pelvis/arms/legs/feet align with the model; face = Panel 01 features (open-eyed, per the face of record) mounted on the painted head base; no double mouth/eyes; hair back drape behind head/shoulders.",
   "clothed_blackzip_front": "PASS (v8) — zip top, sleeves, tattoo forearm, tapered figure pants, split boots all fit the base body; no label text; no bare strips.",
   "front_render": "assembly/janae-assembly-bare-front-v8.png",
   "clothed_render": "assembly/janae-assembly-clothed-blackzip-front-v8.png",
   "compare_render": "assembly/janae-assembly-compare-front-v8.png",
   "defects_found": [
     "Faint skin-tone paint-out marks at the ears of both head bases (hoop removal) — visible on close zoom, negligible at puppet scale.",
     "Bare assembly face is open-eyed (Panel 01) vs the turnaround's half-closed eyes — CORRECT per the face of record; the turnaround's sleepy eyes are a redraw artifact.",
     "Clothed: tiny toe tips peek at the outer boot edges (~5px); faint neck seam where the clothed head meets the torso; zip hem step at the waist.",
     "Panel-02 wigs from outfit sheets (ginger/gir/puffcon/blue/profile) include the outfit's top at the bottom of the FRONT pieces — rigger crops to the head. Straight/wavy black wigs from the basebody/blackzip Panel 02s are clean.",
     "TQ head_base paint-out misaligned (marked UNUSED/NEEDS REWORK); TQ limbs not cut in v1 (FRONT is the base)."
   ],
   "result": "PASS (front bare + front clothed, with listed residuals)"
 },
 "gaps_owed": [
   "RELAXED / HOME WEAR — no source art exists in designs/; needs a sheet (generation attempt pending — see CHECKPOINT).",
   "LESS CLOTHES — no source art exists; needs a sheet (generation attempt pending).",
   "SWIMWEAR (beach) — no Janae swimwear art exists in designs/ (only Tammy has owner bikini sheets); needs a sheet (generation attempt pending).",
   "TQ / SIDE / BACK limb piece sets — FRONT is the v1 base; TQ head + features cut, limbs not.",
   "True T-pose base — no T-pose exists; front-view neutral is the base (deviation recorded above)."
 ],
 "generation_bar": "Built-in generator REFUSED Janae base-body generation 2026-11-11 (integrity_check_failed) with a runtime bar — that exact request was NOT re-attempted, reworded, or bypassed in this lane. The bare turnaround of record came from the owner's own sheet via AI Horde img2img (prior lane). New outfit sheets must use genuinely different routes only."
}
json.dump(manifest, open(os.path.join(W,'PIECE-MANIFEST.json'),'w'), indent=1)
ready = sum(1 for p in pieces if p['status']=='READY')
print(f"manifest written: {len(pieces)} pieces, {ready} READY, {len(pieces)-ready} UNUSED")
