import bpy, math, sys
sys.path.insert(0,'/workspace/cut101v4')
from qlib import *
sc=bpy.context.scene
sc.render.engine='BLENDER_EEVEE'
sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.05,0.06,0.09,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.0
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); sc.collection.objects.link(sun); sun.rotation_euler=(math.radians(55),0,math.radians(-35)); sun.data.energy=3.5
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
rig=bpy.data.objects['Q_rig']
mode=sys.argv[-1]
exec(open("/workspace/cut101v4/t_dbg2.py").read())
# pose: arms down relaxed
aim(rig,'upperarm01.R',(-0.15,0.0,-1)); aim(rig,'lowerarm01.R',(-0.08,-0.15,-1))
aim(rig,'upperarm01.L',(0.15,0.0,-1)); aim(rig,'lowerarm01.L',(0.08,-0.15,-1))
if mode=='face':
    cam.location=(0,-0.8,1.68); cam.rotation_euler=(math.radians(90),0,0); cam.data.lens=85
    sc.render.resolution_x=700; sc.render.resolution_y=700
elif mode=='back':
    cam.location=(2.6,3.6,1.3); cam.rotation_euler=(math.radians(85),0,math.radians(145)); cam.data.lens=50
    sc.render.resolution_x=800; sc.render.resolution_y=1200
elif mode=='feet':
    cam.location=(0.8,-1.6,0.45); cam.rotation_euler=(math.radians(80),0,math.radians(27)); cam.data.lens=50
    sc.render.resolution_x=900; sc.render.resolution_y=900
else:
    cam.location=(0,-5.2,0.95); cam.rotation_euler=(math.radians(90),0,0); cam.data.lens=50
    sc.render.resolution_x=800; sc.render.resolution_y=1200
sc.render.filepath=f'/workspace/cut101v4/look/t_{mode}_{sys.argv[-2]}.png'
bpy.ops.render.render(write_still=True)
