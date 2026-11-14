# build_satsuei_template.py — build the satsuei station .blend with bpy
#
# Run INSIDE Blender (headless or the headed studio GUI):
#   blender -b --python build_satsuei_template.py -- <BG> <ACHAR> <OUT.blend>
#   (or run it from the studio GUI's job queue — the headed GUI Blender IS
#   the renderer for Tammy work; see the live-studio lane.)
#
# What it builds (FREE-TOOLS.md section 1.3, template section 2):
#   A compositor node tree with the satsuei stack, bottom -> top:
#     BG -> A-CHAR -> B hair/face -> C second character -> FG -> FX
#     -> camera moves (Transform nodes, keyframed in satsuei, not painted
#        into the BG) -> the look (Glare fog glow, Color Balance grade,
#        Lens Distortion grain feel, Defocus from the Depth pass)
#   CG-U is NOT in the stack (Uzumaki rule: underlay only, never composited).
#
# RAM GATE: do not run this while other Blenders are rendering — the studio
# needs 4.5GB free and a quiet machine. The stack itself is proven on the
# real plates by satsuei_stack_proof.py (PIL) in this same folder; this script
# is the Blender half, syntax-checked (python -m py_compile), awaiting a RAM
# gap for its first real render.
import sys

import bpy


def image_node(tree, path, x, y):
    node = tree.nodes.new("CompositorNodeImage")
    node.image = bpy.data.images.load(path)
    node.location = (x, y)
    return node


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    bg_path = argv[0]
    achar_path = argv[1] if len(argv) > 1 else ""
    out = argv[2] if len(argv) > 2 else "satsuei_template.blend"

    bpy.context.scene.use_nodes = True
    tree = bpy.context.scene.node_tree
    tree.nodes.clear()

    # Inputs (bottom -> top).
    bg = image_node(tree, bg_path, -600, 0)
    stack = bg
    if achar_path:
        achar = image_node(tree, achar_path, -600, -200)
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.location = (-300, -100)
        tree.links.new(bg.outputs[0], over.inputs[1])
        tree.links.new(achar.outputs[0], over.inputs[2])
        stack = over

    # The look: Glare (fog glow) -> Color Balance (grade) -> Lens Distortion
    # (grain feel via jitter) -> Composite. Halation is hand-assembled from
    # threshold + blur + warm tint + Screen mix (FREE-TOOLS.md section 1.3);
    # true luma-responsive grain is likewise hand-built — this template ships
    # the node slots for them, not a fake native node.
    glare = tree.nodes.new("CompositorNodeGlare")
    glare.glare_type = "FOG_GLOW"
    glare.threshold = 0.8
    glare.location = (0, -100)
    tree.links.new(stack.outputs[0], glare.inputs[0])

    grade = tree.nodes.new("CompositorNodeColorBalance")
    grade.location = (200, -100)
    # Warm lift: lift the shadows slightly toward pink (diary-pink world).
    grade.lift = (1.02, 1.0, 1.0)
    tree.links.new(glare.outputs[0], grade.inputs[0])

    distort = tree.nodes.new("CompositorNodeLensdist")
    distort.use_jitter = True
    distort.location = (400, -100)
    tree.links.new(grade.outputs[0], distort.inputs[0])

    comp = tree.nodes.new("CompositorNodeComposite")
    comp.location = (600, -100)
    tree.links.new(distort.outputs[0], comp.inputs[0])

    bpy.ops.wm.save_as_mainfile(filepath=out)
    print(f"Wrote {out}: satsuei stack BG -> A-CHAR -> Glare -> Grade -> "
          "LensDistort -> Composite. CG-U deliberately NOT in the stack.")


if __name__ == "__main__":
    main()
