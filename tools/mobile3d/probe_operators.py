# Probe: list Blender 5.2.4 import operators actually present in this build.
import bpy
print("BLENDER_VERSION:", bpy.app.version_string)
print("IMPORT_SCENE_OPS:", sorted(n for n in dir(bpy.ops.import_scene) if not n.startswith('_')))
print("WM_IMPORT_EXPORT_OPS:", sorted(n for n in dir(bpy.ops.wm) if 'import' in n or 'export' in n))
print("EXPORT_SCENE_OPS:", sorted(n for n in dir(bpy.ops.export_scene) if not n.startswith('_')))
print("HAS_wm_fbx_import:", hasattr(bpy.ops.wm, 'fbx_import'))
print("HAS_import_scene_fbx:", hasattr(bpy.ops.import_scene, 'fbx'))
print("HAS_import_scene_gltf:", hasattr(bpy.ops.import_scene, 'gltf'))
print("HAS_wm_obj_import:", hasattr(bpy.ops.wm, 'obj_import'))
