import bpy
from mathutils import Vector
b=bpy.data.objects['Q_body']
for m in b.modifiers: m.show_viewport = (m.type!='MASK'); m.show_render=m.show_viewport
dg=bpy.context.evaluated_depsgraph_get()
me=b.evaluated_get(dg).to_mesh()
print(len(me.vertices), len(b.data.vertices))
def cen(g):
    gi=b.vertex_groups[g].index
    vs=[me.vertices[v.index].co for v in b.data.vertices if any(x.group==gi and x.weight>0.5 for x in v.groups)]
    return sum(vs,Vector())/len(vs) if vs else None
for g in ['joint-l-eye','joint-r-eye','joint-mouth','joint-neck','joint-head','joint-head-2','joint-r-hand','joint-r-elbow','joint-r-shoulder','joint-ground','joint-r-ankle']:
    print(g, cen(g))
gi=b.vertex_groups['body'].index
zs=[me.vertices[v.index].co.z for v in b.data.vertices if any(x.group==gi for x in v.groups)]; print('body z', min(zs), max(zs))
gi=b.vertex_groups['scalp'].index
print('scalp n', sum(1 for v in b.data.vertices if any(x.group==gi for x in v.groups)))
