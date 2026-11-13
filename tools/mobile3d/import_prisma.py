# Import ONE fixture format into a fresh scene, inventory what survived, render proof.
# Usage: blender -b --factory-startup --python test_import.py -- <fmt> <filepath> <outpng>
# fmt: glb | fbx_legacy | fbx_native | obj
import bpy, sys, os

argv = sys.argv[sys.argv.index("--") + 1:]
fmt, path, outpng = argv[0], argv[1], argv[2]

bpy.ops.wm.read_factory_settings(use_empty=True)

if fmt == "glb":
    r = bpy.ops.import_scene.gltf(filepath=path)
elif fmt == "fbx_legacy":
    r = bpy.ops.import_scene.fbx(filepath=path)
elif fmt == "fbx_native":
    r = bpy.ops.wm.fbx_import(filepath=path)
elif fmt == "obj":
    r = bpy.ops.wm.obj_import(filepath=path)
else:
    raise ValueError("unknown fmt " + fmt)
print("IMPORT_RESULT:", fmt, r)

objs = list(bpy.data.objects)
meshes = [o for o in objs if o.type == 'MESH']
arms = [o for o in objs if o.type == 'ARMATURE']
print("IMPORTED_OBJECTS:", [(o.name, o.type) for o in objs])
print("MESH_COUNT:", len(meshes), "VERTS:", sum(len(m.data.vertices) for m in meshes))
print("MATERIALS:", [m.name for m in bpy.data.materials])
print("ARMATURES:", [a.name for a in arms])
print("ACTIONS:", [a.name for a in bpy.data.actions])
print("TEXTURES:", [i.name for i in bpy.data.images])

# Frame all meshes, add sun + camera, EEVEE render
import math
from mathutils import Vector
if meshes:
    mins = Vector((1e9, 1e9, 1e9)); maxs = Vector((-1e9, -1e9, -1e9))
    for o in meshes:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
    centre = (mins + maxs) / 2
    size = max((maxs - mins).length, 0.1)
else:
    centre = Vector((0, 0, 1)); size = 4

bpy.ops.object.light_add(type='SUN', location=(5, -5, 10))
sun = bpy.context.active_object
sun.data.energy = 3.0
cam_loc = Vector((centre.x + size * 1.2, centre.y - size * 1.6, centre.z + size * 0.8))
bpy.ops.object.camera_add(location=cam_loc)
cam = bpy.context.active_object
# True look-at: point the camera's -Z at the scene centre
direction = centre - cam_loc
cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
bpy.context.scene.camera = cam
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 640
sc.render.resolution_y = 360
sc.render.filepath = outpng
sc.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("RENDERED:", outpng, os.path.getsize(outpng), "bytes")
