"""Render ONE item of the Demo C scene (one invocation per render — the VM
OOMs on EEVEE sequences; one frame per Blender process works).
Usage: blender -b demo/out/demo_c_stand_layering.blend --python render_c.py -- <item> [frame]
  item: L1 | L2 | pulse
  L1  -> stand_layer_L1_base.png (3D base + pink world, FX hidden)
  L2  -> stand_layer_L2_fx.png   (2D effects only, transparent film)
  pulse <frame> -> stand_seq/frame_NNNN.png (full scene at that frame)
"""
import bpy, os, sys

argv = sys.argv[sys.argv.index("--") + 1:]
item = argv[0]
frame = int(argv[1]) if len(argv) > 1 else 1
OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"

colls = {c.name: c for c in bpy.data.collections}
def set_visible(*names):
    for c in (colls["L0_background"], colls["L1_3d_base"], colls["L2_2d_effects"]):
        c.hide_render = c.name not in names

sc = bpy.context.scene
sc.render.image_settings.file_format = 'PNG'

if item == "L1":
    set_visible("L0_background", "L1_3d_base")
    sc.render.filepath = os.path.join(OUT, "stand_layer_L1_base.png")
    sc.frame_set(1)
    bpy.ops.render.render(write_still=True)
elif item == "L2":
    sc.render.film_transparent = True
    set_visible("L2_2d_effects")
    sc.render.filepath = os.path.join(OUT, "stand_layer_L2_fx.png")
    sc.frame_set(1)
    bpy.ops.render.render(write_still=True)
elif item == "pulse":
    set_visible("L0_background", "L1_3d_base", "L2_2d_effects")
    seq = os.path.join(OUT, "stand_seq")
    os.makedirs(seq, exist_ok=True)
    sc.frame_set(frame)
    sc.render.filepath = os.path.join(seq, f"frame_{frame:04d}.png")
    bpy.ops.render.render(write_still=True)
print(f"RENDER C DONE {item} {frame}")
sys.stdout.flush()
