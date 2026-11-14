import bpy, math, sys, os
sys.path.insert(0,'/workspace/cut101v4')
from mathutils import Vector
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
A='/workspace/dcc/mpfb-assets'
bpy.ops.wm.read_factory_settings(use_empty=True)
macro = TargetService.get_default_macro_info_dict()
macro.update(gender=1.0, age=0.5, muscle=0.5, weight=0.36, proportions=0.9, height=0.5)
macro['race']={'asian':0.1,'caucasian':0.7,'african':0.2}
body = HumanService.create_human(macro_detail_dict=macro)
body.name='Q_body'
rig = HumanService.add_builtin_rig(body, "default")
rig.name='Q_rig'
for f,n in [(A+'/shirts01/clothes/elvs_crude_t-shirt_male/elvs_crude_t-shirt_male.mhclo','Q_shirt'),
            (A+'/pants01/clothes/cortu_cargo_pants/cortu_cargo_pants.mhclo','Q_pants'),
            (A+'/jewelry01/clothes/ews_septum_ring/ews_septum_ring.mhclo','Q_septum')]:
    o=HumanService.add_mhclo_asset(f, body, asset_type="Clothes", subdiv_levels=0)
    o.name=n
print('dims', body.dimensions)
for o in bpy.data.objects: print(o.name, o.type, o.parent.name if o.parent else None, [m.type for m in o.modifiers] if o.type=='MESH' else '')
bpy.ops.wm.save_as_mainfile(filepath='/workspace/cut101v4/q_char_raw.blend')
