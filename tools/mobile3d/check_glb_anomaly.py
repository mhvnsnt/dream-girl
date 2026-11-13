# Resolve the GLB "Icosphere" anomaly: per-object vert counts + materials after import.
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/_anime-studio-stack-20261112/mobile3d/fixtures/roundtrip.glb")
for o in bpy.data.objects:
    if o.type == 'MESH':
        print("MESH_DETAIL:", o.name, "verts=", len(o.data.vertices), "polys=", len(o.data.polygons),
              "mats=", [m.name if m else None for m in o.data.materials],
              "loc=", tuple(round(v, 2) for v in o.location),
              "dims=", tuple(round(v, 2) for v in o.dimensions))
    else:
        print("OBJ_DETAIL:", o.name, o.type)
