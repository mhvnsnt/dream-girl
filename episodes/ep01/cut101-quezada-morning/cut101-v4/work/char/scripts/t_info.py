import bpy
from mathutils import Vector
b=bpy.data.objects['Q_body']; rig=bpy.data.objects['Q_rig']
me=b.data
def cen(g):
    gi=b.vertex_groups[g].index
    vs=[v.co for v in me.vertices if any(x.group==gi and x.weight>0.5 for x in v.groups)]
    return sum(vs,Vector())/len(vs) if vs else None
for g in ['joint-l-eye','joint-r-eye','joint-mouth','joint-neck','joint-head','joint-head-2','joint-r-hand','joint-r-elbow','joint-r-shoulder']:
    print(g, cen(g))
print('rig loc', rig.location, 'body loc', b.location, b.matrix_world.translation)
for o in ['Q_shirt','Q_pants']:
    ob=bpy.data.objects[o]; print(o, ob.dimensions, len(ob.data.vertices), [m.name for m in ob.data.materials], ob.data.uv_layers.keys())
print(me.uv_layers.keys(), [m.name for m in me.materials])
zs=[v.co.z for v in me.vertices]; print('z range', min(zs), max(zs))
