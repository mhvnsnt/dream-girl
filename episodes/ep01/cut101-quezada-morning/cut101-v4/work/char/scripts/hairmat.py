import bpy
def dread_mat():
    m=bpy.data.materials.get('Q_dread')
    if m: return m
    m=bpy.data.materials.new('Q_dread'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    tc=N.new('ShaderNodeTexCoord'); sz=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sz.inputs[0])
    hz=N.new('ShaderNodeValue'); hz.name='HEADZ'; hz.outputs[0].default_value=1.70
    sub=N.new('ShaderNodeMath'); sub.operation='SUBTRACT'; L.new(hz.outputs[0],sub.inputs[0]); L.new(sz.outputs[2],sub.inputs[1])
    mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0.20; mr.inputs[2].default_value=0.42; L.new(sub.outputs[0],mr.inputs[0])
    # strand texture: wave bands along length for twisted-lock read
    wv=N.new('ShaderNodeTexWave'); wv.wave_type='BANDS'; wv.bands_direction='Z'; wv.inputs['Scale'].default_value=60; wv.inputs['Distortion'].default_value=6
    L.new(tc.outputs['Object'],wv.inputs[0])
    base=N.new('ShaderNodeMix'); base.data_type='RGBA'; L.new(mr.outputs[0],base.inputs[0])
    base.inputs[6].default_value=(0.035,0.028,0.026,1); base.inputs[7].default_value=(0.30,0.29,0.29,1)
    tw=N.new('ShaderNodeMix'); tw.data_type='RGBA'; tw.blend_type='MULTIPLY'; 
    wr=N.new('ShaderNodeMapRange'); wr.inputs[3].default_value=0.75; wr.inputs[4].default_value=1.15; L.new(wv.outputs['Fac'],wr.inputs[0])
    L.new(wr.outputs[0],tw.inputs[0]); L.new(base.outputs[2],tw.inputs[6]); tw.inputs[7].default_value=(0.6,0.6,0.62,1)
    return m,tw.outputs[2]
def backface_outline_mat():
    m=bpy.data.materials.get('Q_outline_bf')
    if m: return m
    m=bpy.data.materials.new('Q_outline_bf'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    geo=N.new('ShaderNodeNewGeometry'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(0.02,0.018,0.02,1)
    mx=N.new('ShaderNodeMixShader'); L.new(geo.outputs['Backfacing'],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2])
    o=N.new('ShaderNodeOutputMaterial'); L.new(mx.outputs[0],o.inputs[0])
    m.surface_render_method='DITHERED'
    return m
