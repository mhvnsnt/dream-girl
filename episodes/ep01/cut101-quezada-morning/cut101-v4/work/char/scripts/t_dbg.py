import bpy
b=bpy.data.objects['Q_body']
print([ (m.name,m.type, getattr(m,'vertex_group',None), m.show_render) for m in b.modifiers])
print([m.name for m in b.data.materials])
import collections
print(collections.Counter(p.material_index for p in b.data.polygons))
ca=b.data.color_attributes['skinw']; print(ca.domain, ca.data_type, len(ca.data))
print(b.data.color_attributes.active_color_name, b.data.color_attributes.render_color_index)
