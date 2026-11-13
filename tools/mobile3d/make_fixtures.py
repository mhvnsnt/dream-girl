# Make round-trip fixtures: NOT Prisma 3D exports. These are Blender-made test
# assets used ONLY to prove the Blender-side import commands work on this build.
# A coloured cube + a UV sphere, distinct materials, parented under an empty,
# plus a 2-bone armature with a keyframed rotation (animation carrier test).
import bpy, os

OUT = "/home/hatch/workspace/_anime-studio-stack-20261112/mobile3d/fixtures"
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    return m

# Parent empty (hierarchy test)
bpy.ops.object.empty_add(location=(0, 0, 0))
root = bpy.context.active_object
root.name = "PrismaTest_Root"

bpy.ops.mesh.primitive_cube_add(size=2, location=(-1.5, 0, 1))
cube = bpy.context.active_object
cube.name = "TestCube"
cube.data.materials.append(mat("Mat_Red", (0.8, 0.1, 0.1)))
cube.parent = root

bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(1.5, 0, 1))
sph = bpy.context.active_object
sph.name = "TestSphere"
sph.data.materials.append(mat("Mat_Blue", (0.1, 0.2, 0.8)))
sph.parent = root

# Armature with one animated bone (rig/animation carrier test)
bpy.ops.object.armature_add(location=(0, 0, 0))
arm = bpy.context.active_object
arm.name = "TestArmature"
arm.parent = root
bone = arm.data.bones[0]
bone.name = "Bone_Root"
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='POSE')
pb = arm.pose.bones["Bone_Root"]
pb.rotation_mode = 'XYZ'
pb.rotation_euler = (0, 0, 0)
pb.keyframe_insert(data_path="rotation_euler", frame=1)
pb.rotation_euler = (0, 0, 0.785398)  # 45 deg
pb.keyframe_insert(data_path="rotation_euler", frame=24)
bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.scene.frame_end = 24

print("FIXTURE_OBJECTS:", [o.name for o in bpy.data.objects])
print("FIXTURE_ACTIONS:", [a.name for a in bpy.data.actions])

bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "roundtrip.glb"), export_format='GLB')
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, "roundtrip.fbx"))
bpy.ops.wm.obj_export(filepath=os.path.join(OUT, "roundtrip.obj"), export_materials=True)
print("FIXTURES_WRITTEN")
for f in sorted(os.listdir(OUT)):
    print("FIXTURE_FILE:", f, os.path.getsize(os.path.join(OUT, f)))
