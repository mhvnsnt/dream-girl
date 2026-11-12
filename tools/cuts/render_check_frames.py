"""Render named check frames (still JPEGs/PNGs) from a .blend. Disk-cheap."""
import sys
from pathlib import Path
import bpy

def _args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    out = Path(".")
    dest = Path("./check-frames")
    width, height = 1280, 720
    picks = "1:start-f001,72:point-mid-f072,144:point-end-f144,216:breath-f216,288:hold-end-f288,360:stand-mid-f360,432:stand-full-f432,456:tilt-mid-f456,480:end-cu-f480"
    i = 0
    while i < len(argv):
        if argv[i] == "--dest":
            dest = Path(argv[i+1]); i += 2
        elif argv[i] == "--picks":
            picks = argv[i+1]; i += 2
        elif argv[i] == "--width":
            width = int(argv[i+1]); i += 2
        elif argv[i] == "--height":
            height = int(argv[i+1]); i += 2
        else:
            i += 1
    return dest, width, height, picks

dest, width, height, picks = _args()
dest.mkdir(parents=True, exist_ok=True)
scene = bpy.context.scene
scene.render.resolution_x = width
scene.render.resolution_y = height
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.use_file_extension = True
for item in picks.split(","):
    fr, name = item.split(":", 1)
    fr = int(fr)
    path = dest / name
    scene.frame_set(fr)
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    print("CHECK", path, flush=True)
print("DONE checks", dest)
