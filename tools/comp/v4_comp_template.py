#!/usr/bin/env python3
"""Dream Girl V4 compositing template — Blender compositor node tree.

PRIMARY compositing owner (PRODUCTION-LINE-V4 §4.1). Run INSIDE Blender:
  blender -b --python v4_comp_template.py -- --bg PLATE.png \
      --body-seq DIR --secondary-seq DIR --fx-seq DIR [--fg PLATE.png] \
      [--book-seq DIR] --tod morning|dusk|night \
      --start 1 --end 144 --out-dir DIR [--fps 24]

Layer stack (bottom → top):
  BG plate → TOD grade → multiplane push-in → BODY card sequence
  → SECONDARY layer (own timed layer, baked transforms) → FX layer
  → light wrap / glow (Glare) → FG plate → BOOK overlays → final
  TOD grade → manga grade (--manga: B&W + contrast, universe-language
  dips) → FOURTH-WALL-BREAK layer (--over-frame-seq: character over the
  frame, composited AFTER the manga grade so it stays in full colour
  while the page world is B&W; the BOOK overlay is the page/frame-edge
  matte it breaks out of) → vignette → output (PNG sequence,
  1920x1080, 24fps).

Inputs are per-frame PNG sequences staged by comp_cut.py (one PNG per
output frame, 1920x1080 RGBA, alpha already baked). Single-image plates
(BG/FG) are scaled to frame size inside the tree. TOD presets are the
line's grade (morning = warm window light; dusk = amber low; night =
blue low-key). No interpolation anywhere: every layer is held stills.

Provenance: Blender 5.2.4 LTS, headless under `xvfb-run -a env -u
PYTHONPATH`. Natron 2.5.0 is the co-owner attempt (see NATRON-ATTEMPT.md
in the test-cut folder); this template is the owner either way.
"""
import argparse, json, os, sys

# TOD grade presets: ColorBalance lift/gamma/gain (RGB triples).
TOD = {
    "morning": {"lift": (0.98, 0.97, 0.95), "gamma": (1.00, 0.99, 0.97),
                "gain": (1.04, 1.02, 0.98), "note": "warm window light"},
    "dusk":    {"lift": (0.99, 0.96, 0.94), "gamma": (1.01, 0.98, 0.96),
                "gain": (1.06, 1.00, 0.94), "note": "amber low sun"},
    "night":   {"lift": (0.98, 0.98, 1.00), "gamma": (0.99, 0.99, 1.02),
                "gain": (0.97, 0.98, 1.05), "note": "blue low-key"},
}


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--bg", required=True)
    p.add_argument("--body-seq", required=True)
    p.add_argument("--secondary-seq", default="")
    p.add_argument("--fx-seq", default="")
    p.add_argument("--fg", default="")
    p.add_argument("--book-seq", default="")
    p.add_argument("--over-frame-seq", default="",
                   help="FOURTH-WALL-BREAK layer (§0.6): character-over-frame "
                        "sequence composited AFTER the manga grade (stays in "
                        "full colour while the page world is B&W) and BEFORE "
                        "the vignette. The BOOK overlay is the page/frame-edge "
                        "matte it breaks out of.")
    p.add_argument("--tod", default="morning", choices=list(TOD))
    p.add_argument("--start", type=int, default=1)
    p.add_argument("--end", type=int, default=144)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--push-in", type=float, default=1.035,
                   help="BG multiplane push-in scale at end frame")
    p.add_argument("--push-start", type=int, default=None,
                   help="Scene frame at which the push-in is 1.0 "
                        "(default: --start). Chunked renders pass the FULL "
                        "beat's range here so the push-in curve matches a "
                        "single full-run invocation exactly; without it a "
                        "chunk would re-time the push-in over the chunk "
                        "(wrong output). Added 2026-11-14 after L3 was OOM-"
                        "killed 3x on the shared machine — chunking is the "
                        "resilience route, same template, same frames.")
    p.add_argument("--push-end", type=int, default=None,
                   help="Scene frame at which the push-in reaches "
                        "--push-in (default: --end). See --push-start.")
    p.add_argument("--manga", action="store_true",
                   help="Universe-language manga treatment: desaturate to "
                        "B&W + contrast lift (for deliberate V1-V3 dips)")
    p.add_argument("--no-glare", action="store_true",
                   help="Skip the fog-glow node (render-time escape hatch; "
                        "record in the comp report when used)")
    p.add_argument("--no-vignette", action="store_true",
                   help="Skip the vignette (render-time escape hatch; the "
                        "120px blur is the suspected slow node — record when used)")
    p.add_argument("--vignette-mask", default="",
                   help="Pre-rendered vignette mask PNG (white ellipse, "
                        "blurred). When given, the EllipseMask+Blur nodes are "
                        "skipped and this image drives the vignette Factor "
                        "directly — same 0.18 strength, computed once in PIL "
                        "instead of per frame. Record in the comp report.")
    return p.parse_args(argv)


def add_image_seq(tree, path, name, is_sequence):
    import bpy
    node = tree.nodes.new("CompositorNodeImage")
    node.name = name
    node.label = name
    if is_sequence:
        # First PNG in the dir defines the sequence; Blender picks up
        # frame_XXXX.png numbering from the file name.
        files = sorted(f for f in os.listdir(path) if f.endswith(".png"))
        first = os.path.join(path, files[0])
        img = bpy.data.images.load(first, check_existing=True)
        img.source = "SEQUENCE"
        # BUG FIX (2026-11-14, successor lane): Blender 5.2 does NOT
        # auto-fill frame_duration when a sequence is set via Python
        # (the UI does it on file-pick; the API leaves it at 1). With
        # frame_duration=1 every sequence node shows only its first
        # frame forever — all L1/L5 comp frames rendered pixel-identical
        # to frame 1 (probe-verified). Set the node duration to the
        # staged file count. (Image.frame_duration is read-only in 5.2;
        # the node attribute is the writable one.)
        node.frame_duration = len(files)
        node.frame_start = 1
        node.frame_offset = 0
        node.image = img
    else:
        node.image = bpy.data.images.load(path, check_existing=True)
    return node


def grade(tree, src, preset, name):
    import bpy
    node = tree.nodes.new("CompositorNodeColorBalance")
    node.name = name
    node.label = name
    # Blender 5.2: lift/gamma/gain are sockets, not attributes; colour
    # sockets take 4-item RGBA sequences.
    node.inputs["Type"].default_value = "Lift/Gamma/Gain"
    node.inputs["Color Lift"].default_value = (*preset["lift"], 1.0)
    node.inputs["Color Gamma"].default_value = (*preset["gamma"], 1.0)
    node.inputs["Color Gain"].default_value = (*preset["gain"], 1.0)
    tree.links.new(src.outputs[0], node.inputs[0])
    return node


def main():
    import bpy
    args = parse_args()
    preset = TOD[args.tod]
    sc = bpy.context.scene
    sc.render.resolution_x = 1920
    sc.render.resolution_y = 1080
    sc.render.resolution_percentage = 100
    sc.render.fps = args.fps
    sc.frame_start = args.start
    sc.frame_end = args.end
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.render.image_settings.color_depth = "8"
    sc.render.filepath = os.path.join(args.out_dir, "comp_")
    sc.use_nodes = True
    # Blender 5.2: the compositor tree is scene.compositing_node_group
    # (scene.node_tree was removed). Create a fresh one per run.
    tree = bpy.data.node_groups.new("V4Comp", "CompositorNodeTree")
    sc.compositing_node_group = tree
    for n in list(tree.nodes):
        tree.nodes.remove(n)

    # --- BG plate: scale to frame (skipped if already 1920x1080),
    # push-in, TOD grade ------------------------------------------------
    bg = add_image_seq(tree, args.bg, "BG_plate", False)
    bg_img = bg.image
    if bg_img.size[0] == 1920 and bg_img.size[1] == 1080:
        bg_scale = bg  # already frame size — no resample per frame
    else:
        bg_scale = tree.nodes.new("CompositorNodeScale")
        # Blender 5.2: Scale node uses a Type menu socket, not .space
        bg_scale.inputs["Type"].default_value = "Absolute"
        bg_scale.inputs["X"].default_value = 1920
        bg_scale.inputs["Y"].default_value = 1080
        tree.links.new(bg.outputs[0], bg_scale.inputs[0])
    bg_move = tree.nodes.new("CompositorNodeTransform")
    bg_move.name = "BG_multiplane_pushin"
    # Push-in keyframes sit on the FULL beat's range (--push-start /
    # --push-end, defaulting to the rendered range) so a chunked render
    # evaluates the same curve as one full-run invocation.
    push_start = args.push_start if args.push_start is not None else args.start
    push_end = args.push_end if args.push_end is not None else args.end
    bg_move.inputs["Scale"].default_value = 1.0
    bg_move.inputs["Scale"].keyframe_insert(
        data_path="default_value", frame=push_start)
    bg_move.inputs["Scale"].default_value = args.push_in
    bg_move.inputs["Scale"].keyframe_insert(
        data_path="default_value", frame=push_end)
    tree.links.new(bg_scale.outputs[0], bg_move.inputs[0])
    bg_grade = grade(tree, bg_move, preset, "BG_TOD_grade")
    cur = bg_grade

    # --- BODY layer --------------------------------------------------
    body = add_image_seq(tree, args.body_seq, "BODY_cards", True)
    over = tree.nodes.new("CompositorNodeAlphaOver")
    over.name = "OVER_body"
    tree.links.new(cur.outputs[0], over.inputs[0])
    tree.links.new(body.outputs[0], over.inputs[1])
    cur = over

    # --- SECONDARY layer (own timed layer, transforms baked) --------
    if args.secondary_seq:
        sec = add_image_seq(tree, args.secondary_seq, "SECONDARY", True)
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_secondary"
        tree.links.new(cur.outputs[0], over.inputs[0])
        tree.links.new(sec.outputs[0], over.inputs[1])
        cur = over

    # --- FX layer ----------------------------------------------------
    if args.fx_seq:
        fx = add_image_seq(tree, args.fx_seq, "FX_light", True)
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_fx"
        tree.links.new(cur.outputs[0], over.inputs[0])
        tree.links.new(fx.outputs[0], over.inputs[1])
        cur = over

    # --- Light wrap / glow -------------------------------------------
    if not args.no_glare:
        # Blender 5.2: Glare is socket-driven; no Mix node exists, so the
        # 0.35 mix is an AlphaOver (glare over the plate at 35%).
        glare = tree.nodes.new("CompositorNodeGlare")
        glare.inputs["Type"].default_value = "Fog Glow"
        glare.inputs["Quality"].default_value = "Medium"
        glare.inputs["Threshold"].default_value = 0.8
        glare.inputs["Size"].default_value = 0.6
        tree.links.new(cur.outputs[0], glare.inputs[0])
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_glare_mix035"
        over.inputs["Factor"].default_value = 0.35
        tree.links.new(cur.outputs[0], over.inputs[0])
        tree.links.new(glare.outputs[0], over.inputs[1])
        cur = over

    # --- FG plate ------------------------------------------------------
    if args.fg:
        fg = add_image_seq(tree, args.fg, "FG_plate", False)
        fg_scale = tree.nodes.new("CompositorNodeScale")
        fg_scale.inputs["Type"].default_value = "Absolute"
        fg_scale.inputs["X"].default_value = 1920
        fg_scale.inputs["Y"].default_value = 1080
        tree.links.new(fg.outputs[0], fg_scale.inputs[0])
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_fg"
        tree.links.new(cur.outputs[0], over.inputs[0])
        tree.links.new(fg_scale.outputs[0], over.inputs[1])
        cur = over

    # --- BOOK overlays -------------------------------------------------
    if args.book_seq:
        book = add_image_seq(tree, args.book_seq, "BOOK_overlays", True)
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_book"
        tree.links.new(cur.outputs[0], over.inputs[0])
        tree.links.new(book.outputs[0], over.inputs[1])
        cur = over

    # --- Final TOD grade + vignette ------------------------------------
    final_grade = grade(tree, cur, preset, "FINAL_TOD_grade")
    cur = final_grade
    if args.manga:
        # Universe-language dip: B&W manga pages. Desaturate fully, then
        # lift contrast so the line work holds.
        hsv = tree.nodes.new("CompositorNodeHueSat")
        hsv.inputs["Saturation"].default_value = 0.0
        tree.links.new(cur.outputs[0], hsv.inputs[0])
        cur = hsv
        cur = grade(tree, cur,
                    {"lift": (0.95, 0.95, 0.95), "gamma": (0.98, 0.98, 0.98),
                     "gain": (1.12, 1.12, 1.12)}, "MANGA_contrast")
    # --- FOURTH-WALL BREAK layer (§0.6) --------------------------------
    # Composited AFTER the manga grade, so the breaking character stays in
    # full colour while the page world behind it is B&W manga. The BOOK
    # overlay (above) is the page/frame-edge matte it breaks out of.
    if args.over_frame_seq:
        over_frame = add_image_seq(tree, args.over_frame_seq,
                                   "OVER_FRAME_break", True)
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_fourth_wall_break"
        tree.links.new(cur.outputs[0], over.inputs[0])
        tree.links.new(over_frame.outputs[0], over.inputs[1])
        cur = over
    if args.no_vignette:
        print("V4 COMP TEMPLATE: vignette SKIPPED (--no-vignette)")
    else:
        # Vignette (0.18): darkened copy as background, original as
        # foreground, blurred ellipse mask as the Factor — centre keeps the
        # original, edges show the 18%-darker copy. With --vignette-mask the
        # mask is a pre-rendered image (ellipse 1.15, blur 120, computed
        # once in PIL) instead of per-frame EllipseMask+Blur nodes.
        if args.vignette_mask:
            blur = add_image_seq(tree, args.vignette_mask,
                                 "Vignette_mask_img", False)
        else:
            mask = tree.nodes.new("CompositorNodeEllipseMask")
            mask.name = "Vignette_mask"
            mask.width = 1.15
            mask.height = 1.15
            blur = tree.nodes.new("CompositorNodeBlur")
            blur.inputs["Size"].default_value = (120, 120)
            tree.links.new(mask.outputs[0], blur.inputs[0])
        dark = tree.nodes.new("CompositorNodeBrightContrast")
        dark.name = "Vignette_dark"
        dark.inputs["Bright"].default_value = -0.18
        dark.inputs["Contrast"].default_value = 0.0
        tree.links.new(cur.outputs[0], dark.inputs[0])
        over = tree.nodes.new("CompositorNodeAlphaOver")
        over.name = "OVER_vignette"
        tree.links.new(dark.outputs[0], over.inputs[0])
        tree.links.new(cur.outputs[0], over.inputs[1])
        tree.links.new(blur.outputs[0], over.inputs[2])
        cur = over

    # Blender 5.2: no Composite node — the render result is the node
    # group's OUTPUT socket, driven by a NodeGroupOutput node.
    tree.interface.new_socket(name="Image", in_out="OUTPUT",
                              socket_type="NodeSocketColor")
    out = tree.nodes.new("NodeGroupOutput")
    tree.links.new(cur.outputs[0], out.inputs[0])

    os.makedirs(args.out_dir, exist_ok=True)
    print(f"V4 COMP TEMPLATE: tod={args.tod} ({preset['note']}) "
          f"frames {args.start}..{args.end} push-in 1.00->{args.push_in} "
          f"layers: bg + body + "
          f"{'secondary + ' if args.secondary_seq else ''}"
          f"{'fx + ' if args.fx_seq else ''}"
          f"{'fg + ' if args.fg else ''}"
          f"{'book + ' if args.book_seq else ''}"
          f"{'manga + ' if args.manga else ''}"
          f"{'OVER-FRAME(break) + ' if args.over_frame_seq else ''}"
          f"grade + glow + vignette")
    bpy.ops.render.render(animation=True)
    print("V4 COMP TEMPLATE: render done -> " + args.out_dir)


if __name__ == "__main__":
    main()
