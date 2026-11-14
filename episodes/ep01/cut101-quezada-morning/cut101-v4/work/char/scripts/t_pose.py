import bpy, math, sys
sys.path.insert(0,'/workspace/cut101v4')
from qlib import *
rig=bpy.data.objects['Human.rig']
for pb in rig.pose.bones: pb.rotation_mode='QUATERNION'
print([b.name for b in rig.pose.bones if 'R' in b.name and ('arm' in b.name or 'should' in b.name or 'clav' in b.name or 'wrist' in b.name)])
# which side is +X? check
print('upperarm01.R head', rig.matrix_world @ rig.pose.bones['upperarm01.R'].head)
