import bpy
b=bpy.data.objects['Human']
print([g.name for g in b.vertex_groups][:200])
print(len(b.data.vertices), [k.name for k in b.data.shape_keys.key_blocks][:10] if b.data.shape_keys else None)
print([m.type for m in b.modifiers])
