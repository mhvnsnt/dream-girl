"""Render ONE frame range from the SAVED animated copy (never modifies it).
Usage:
  xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup tammy_proof_clip.blend \
    --python scripts/render_range.py -- --start 1 --end 24 --out-dir frames --taa 4 [--shadows]
Reads render settings already stored in the blend by build_clip.py; only the
frame range, output dir, TAA samples and shadow flag are overridden here.
Writes frames/f%04d.png. Exits non-zero if any frame file is missing/empty.
"""
import bpy, sys, argparse, os

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--start", type=int, required=True)
ap.add_argument("--end", type=int, required=True)
ap.add_argument("--out-dir", default="frames")
ap.add_argument("--taa", type=int, default=4)
ap.add_argument("--shadows", action="store_true")
args = ap.parse_args(argv)

sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = 960
sc.render.resolution_y = 540
sc.render.resolution_percentage = 100
sc.render.fps = 48
sc.frame_start = args.start
sc.frame_end = args.end
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.eevee.taa_render_samples = args.taa
sc.eevee.use_shadows = args.shadows
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = os.path.join(args.out_dir, "f")
print(f"RENDER-RANGE {args.start}-{args.end} taa={args.taa} shadows={args.shadows}", flush=True)
for f in range(args.start, args.end + 1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join(args.out_dir, f"f{f:04d}")
    bpy.ops.render.render(write_still=True)
    p = os.path.join(args.out_dir, f"f{f:04d}.png")
    ok = os.path.exists(p) and os.path.getsize(p) > 0
    print(f"FRAME {f}: {'OK' if ok else 'MISSING/EMPTY'} {p}", flush=True)
    if not ok:
        raise SystemExit(f"frame {f} failed to render")
print(f"RANGE {args.start}-{args.end} DONE", flush=True)
