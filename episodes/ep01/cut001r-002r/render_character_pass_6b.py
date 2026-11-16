# CUT 001R proof — character-only + FX-only layer passes (Studio Orange layering).
# 6B variant: identical to the home-disk original
#   ~/workspace/_dg-production-line-v4-20261114/cut001r-proof/render_character_pass.py
# except output paths redirect to /var/tmp/cut001r/ (home disk quota-exceeded).
# Opens the FIXED COPY .blend (blinkfix, TRUE closed art). BG planes hidden,
# film transparent, .blend compositor OFF (clean layers; the v4 template does
# the grade/vignette at satsuei). CAM + animation untouched (drift is baked in
# the character layer; template push-in 1.04 adds the truck-in).
# Usage: blender -b <fixed copy> --python render_character_pass_6b.py
#   [-- --pass character|fx]   (default: character)
import bpy, sys

PASS = "character"
if "--" in sys.argv:
    a = sys.argv[sys.argv.index("--") + 1:]
    for i, x in enumerate(a):
        if x == "--pass" and i + 1 < len(a):
            PASS = a[i + 1]

CHAR = ["BODY", "HAIR_BACK.001", "HAIR_FRONT.001", "HEAD_OPEN", "HEAD_HALF", "HEAD_CLOSED"]
FX = ["PETAL1", "PETAL2", "PETAL3", "SPARKLE"]
BG = ["BG1_FAR", "BG2_NEAR"]

sc = bpy.context.scene
sc.render.film_transparent = True
sc.compositing_node_group = None  # clean layer; template grades (use_nodes is deprecated in 5.2)
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"

for name in BG + (FX if PASS == "character" else CHAR):
    ob = bpy.data.objects.get(name)
    if ob:
        ob.hide_render = True
for name in (CHAR if PASS == "character" else FX):
    ob = bpy.data.objects.get(name)
    if ob:
        ob.hide_render = False
# SPARKLE's stored state is hidden; the FX pass unhides it above. Its keys
# (scale 0->1 f85) still drive it; hide_render=False lets the keys show it.

out = "/var/tmp/cut001r/character/char_character_" if PASS == "character" else "/var/tmp/cut001r/fx/fx_"
sc.render.filepath = out  # frame number appended by Blender? No — use per-frame loop below.

for f in range(1, 97):
    sc.frame_set(f)
    sc.render.filepath = out + f"{f:04d}.png"
    bpy.ops.render.render(write_still=True)
    if f % 12 == 0 or f == 1:
        print(f"PASS {PASS}: rendered f{f}/96")
print(f"PASS {PASS} DONE 96/96")
