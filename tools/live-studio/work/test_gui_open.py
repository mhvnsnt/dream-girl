import bpy
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/_tammy-rig-live-20261114/work/tammy_live_copy.blend')
print("STUDIO-TEST: file opened, objects:", len(bpy.data.objects))
