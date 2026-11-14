import bpy, math, sys
sys.path.insert(0,'/workspace/cut101v4')
from qlib import *
exec(open('/workspace/cut101v4/lookdev_fns.py').read())
exec(open('/workspace/cut101v4/hairmat.py').read())
import dreads as D
sc=bpy.context.scene
body=bpy.data.objects['Q_body']; rig=bpy.data.objects['Q_rig']; shirt=bpy.data.objects['Q_shirt']
for pb in rig.pose.bones: pb.rotation_mode='QUATERNION'
aim(rig,'upperarm01.R',(-0.15,0.0,-1)); aim(rig,'lowerarm01.R',(-0.08,-0.15,-1))
aim(rig,'upperarm01.L',(0.15,0.0,-1)); aim(rig,'lowerarm01.L',(0.08,-0.15,-1))
upd()
m,sock=dread_mat()
nt=m.node_tree; toon_core(nt,sock,(0.5,0.5,0.6),0.35)
nt.nodes['HEADZ'].outputs[0].default_value=(D.head_mat(rig).translation.z)+0.12
roots=D.scalp_roots(body,rig); lens=D.lengths_for(roots,rig)
sim=D.Sim(roots,lens); sim.init_rest(rig)
bv=[D.bvh_of(body),D.bvh_of(shirt)]
for i in range(50): sim.step(rig,bv,settle=True,sub=2)
dr=D.make_curves('Q_dreads',len(roots),D.RAD,m); D.set_curves(dr,sim.P)
ol=D.make_curves('Q_dreads_ol',len(roots),D.RAD+0.0022,backface_outline_mat(),res=2); D.set_curves(ol,sim.P)
slots=D.ring_slots(len(roots)); rg=D.make_rings('Q_dread_rings',len(slots),bpy.data.materials['Q_metal']); D.set_rings(rg,sim.P,slots)
import numpy as np; np.save('/workspace/cut101v4/dread_rest.npy',sim.P)
bpy.ops.wm.save_as_mainfile(filepath='/workspace/cut101v4/q_char_hair.blend')
print('hair ok', len(roots))
