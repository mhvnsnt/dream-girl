import bpy
for n in ['Q_shirt','Q_pants','Q_pstrap_L0','Q_bstrap_L0']:
    o=bpy.data.objects[n]; zs=[v.co.z for v in o.data.vertices]
    print(n, o.dimensions, o.matrix_world.translation, min(zs), max(zs), o.data.shape_keys.key_blocks.keys() if o.data.shape_keys else None, o.parent_type, o.parent_bone)
