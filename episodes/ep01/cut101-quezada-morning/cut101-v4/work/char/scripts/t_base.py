import bpy, math, sys
from mathutils import Vector
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
bpy.ops.wm.read_factory_settings(use_empty=True)
macro = TargetService.get_default_macro_info_dict()
macro.update(gender=1.0, age=0.5, muscle=0.55, weight=0.38, proportions=0.85, height=0.78)
macro['race']={'asian':0.15,'caucasian':0.6,'african':0.25}
body = HumanService.create_human(macro_detail_dict=macro)
rig = HumanService.add_builtin_rig(body, "default")
print("dims", body.dimensions, rig.name)
# bake shapekeys? keep
sc=bpy.context.scene
cam_data=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cam_data); sc.collection.objects.link(cam); sc.camera=cam
cam.location=(0,-6,1.0); cam.rotation_euler=(math.radians(90),0,0); cam_data.lens=50
sc.render.resolution_x=900; sc.render.resolution_y=1200
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); sc.collection.objects.link(sun); sun.rotation_euler=(math.radians(50),0,math.radians(30))
sc.render.engine='BLENDER_EEVEE'
sc.render.filepath='/workspace/cut101v4/t_base.png'
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath='/workspace/cut101v4/t_base.blend')
