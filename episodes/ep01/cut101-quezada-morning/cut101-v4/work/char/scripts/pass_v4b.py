# CUT101 v4b pass: manga-ink skin palette + hatched shadows, rebuilt finer centre-part dreads w/ rounded cuffs
import bpy, math, sys
sys.path.insert(0,'/workspace/cut101v4')
from qlib import *
exec(open('/workspace/cut101v4/lookdev_fns.py').read())
exec(open('/workspace/cut101v4/hairmat.py').read())
import dreads2 as D
sc=bpy.context.scene
body=bpy.data.objects['Q_body']; rig=bpy.data.objects['Q_rig']; shirt=bpy.data.objects['Q_shirt']
for n in ('Q_dreads','Q_dreads_ol','Q_dread_rings'):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)
def hatch(nt,scale=110,ang=0.6,dark=0.68):
    N=nt.nodes;L=nt.links
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,ang)
    L.new(tc.outputs['Window'],mp.inputs[0])
    w=N.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='X'; w.inputs['Scale'].default_value=scale; w.inputs['Distortion'].default_value=0.0
    L.new(mp.outputs[0],w.inputs[0])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
    e[0].position=0; e[0].color=(dark,dark,dark+0.04,1); e[1].position=0.28; e[1].color=(1,1,1,1)
    L.new(w.outputs['Fac'],r.inputs[0]); return r.outputs[0]
def shadow_node(nt):
    for n in nt.nodes:
        if n.type=='MIX' and n.blend_type=='MULTIPLY' and not n.inputs[7].is_linked and abs(n.inputs[0].default_value-1)<1e-6: return n
sk=bpy.data.materials['Q_skin'].node_tree
for n in sk.nodes:
    if n.type=='RGB': n.outputs[0].default_value=(0.96,0.93,0.90,1)
sn=shadow_node(sk); 
m=sk.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1
m.inputs[6].default_value=(0.74,0.73,0.78,1); sk.links.new(hatch(sk),m.inputs[7]); sk.links.new(m.outputs[2],sn.inputs[7])
print('skin repaletted')
# hair
for pb in rig.pose.bones: pb.rotation_mode='QUATERNION'
aim(rig,'upperarm01.R',(-0.15,0.0,-1)); aim(rig,'lowerarm01.R',(-0.08,-0.15,-1))
aim(rig,'upperarm01.L',(0.15,0.0,-1)); aim(rig,'lowerarm01.L',(0.08,-0.15,-1))
upd()
mat=bpy.data.materials['Q_dread']
nt=mat.node_tree
mat.node_tree.nodes['HEADZ'].outputs[0].default_value=(D.head_mat(rig).translation.z)+0.12
roots=D.scalp_roots(body,rig); lens=D.lengths_for(roots,rig)
sim=D.Sim(roots,lens); sim.init_rest(rig)
bv=[D.bvh_of(body),D.bvh_of(shirt)]
for i in range(50): sim.step(rig,bv,settle=True,sub=2)
dr=D.make_curves('Q_dreads',len(roots),D.RAD,mat); D.set_curves(dr,sim.P)
ol=D.make_curves('Q_dreads_ol',len(roots),D.RAD+0.0016,backface_outline_mat(),res=2); D.set_curves(ol,sim.P)
slots=D.ring_slots(len(roots)); rg=D.make_rings('Q_dread_rings',len(slots),bpy.data.materials['Q_metal']); D.set_rings(rg,sim.P,slots)
import numpy as np; np.save('/workspace/cut101v4/dread_rest_v4b.npy',sim.P)
for o in (dr,ol,rg): o.visible_shadow=False
bpy.ops.wm.save_as_mainfile(filepath='/workspace/cut101v4/q_char_v4b.blend')
print('v4b ok',len(roots),len(slots))
