#!/bin/bash
# CUT 001R proof — composite driver (run AFTER the character + FX passes).
# Run from the workdir. Requires: no other Blender running, MemAvailable >= ~3GB.
# Steps:
#   1. Character pass (96f, ~30-60 min alone):
#      xvfb-run -a env -u PYTHONPATH ~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender \
#        -b ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/cut001r_v2_blinkfix.blend \
#        --python ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/render_character_pass.py -- --pass character
#   2. FX pass (96f, petals + sparkle, faster — mostly empty frames):
#      ... same, but -- --pass fx
#   3. Merge stars into FX frames (PIL, fast):
#      python3 ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/merge_fx_stars.py
#   4. Template composite (96f, ~10 min):
#      xvfb-run -a env -u PYTHONPATH ~/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender \
#        -b --python ~/workspace/_dg-production-line-v4-20261114/worktree/tools/comp/v4_comp_template.py -- \
#        --bg ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/bg_001r_1920.png \
#        --body-seq ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/character \
#        --fx-seq ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/fx_merged \
#        --book-seq ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/book \
#        --tod morning --start 1 --end 96 \
#        --out-dir ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/comp_frames \
#        --push-in 1.04 --vignette-mask ~/workspace/_dg-production-line-v4-20261114/reel/_plates/vignette-mask.png \
#        --no-glare
#   5. Encode 24fps + TEMP BED (sfx/mix.wav), label TEMP:
#      ffmpeg -framerate 24 -i cut001r-proof/comp_frames/comp_%04d.png \
#        -i ~/workspace/dream-girl/episodes/ep01/cut001r-tammy-puppet/cut001r-v2/sfx/mix.wav \
#        -c:v libx264 -pix_fmt yuv420p -shortest \
#        ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/dreamgirl_ep01_cut001r_proof_TEMP.mp4
#   6. Gates: own-eyes f61 (gaze arrival) / f80 (CLOSED) / f96 (end pose);
#      check_flash.py PASS on the encode; timing checker; delivery_gate;
#      stage episodes/ep01/cut001r-proof/, NO MERGE.
# Layer truth (recorded in CHECKPOINT.md): character = 48 puppet exposures on
# twos (12 unique/s body) + baked CAM drift; FX = transform-driven petals /
# sparkle + static stars light layer (1 state, NOT drawings); hair sway is
# baked into the puppet planes (no separate drawn secondary); BOOK/near garland
# is static in the template (no parallax motion on it); template has push-in
# but NO lateral drift parameter. 48-dps verdict: 24fps proof, 48 unique/s
# needs 144 more unique drawings + a 48fps master decision + a douga lane.
echo "CUT 001R composite driver — read the header; run steps 1-6 in order."
