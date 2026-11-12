import bpy
TEX='/workspace/cut101v4/tex'
def nodes_mat(name):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; nt.nodes.clear(); return m,nt
def toon_core(nt,base_socket,shadow_mul=(0.55,0.42,0.5),rim=0.25,steps=((0.0,0.0),(0.42,1.0)),spec=None):
    N=nt.nodes; Lk=nt.links
    d=N.new('ShaderNodeBsdfDiffuse'); s2r=N.new('ShaderNodeShaderToRGB'); Lk.new(d.outputs[0],s2r.inputs[0])
    bw=N.new('ShaderNodeRGBToBW'); Lk.new(s2r.outputs[0],bw.inputs[0])
    ramp=N.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation='CONSTANT'
    el=ramp.color_ramp.elements; el[0].position=steps[0][0]; el[0].color=(0,0,0,1); el[1].position=steps[1][0]; el[1].color=(1,1,1,1)
    Lk.new(bw.outputs[0],ramp.inputs[0])
    shadow=N.new('ShaderNodeMix'); shadow.data_type='RGBA'; shadow.blend_type='MULTIPLY'
    shadow.inputs[0].default_value=1.0; Lk.new(base_socket,shadow.inputs[6]); shadow.inputs[7].default_value=(*shadow_mul,1)
    mix=N.new('ShaderNodeMix'); mix.data_type='RGBA'; Lk.new(ramp.outputs[0],mix.inputs[0]); Lk.new(shadow.outputs[2],mix.inputs[6]); Lk.new(base_socket,mix.inputs[7])
    out_sock=mix.outputs[2]
    if rim:
        lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=0.25
        rr=N.new('ShaderNodeValToRGB'); rr.color_ramp.interpolation='CONSTANT'; rr.color_ramp.elements[1].position=0.62
        Lk.new(lw.outputs[1],rr.inputs[0])
        rm=N.new('ShaderNodeMath'); rm.operation='MULTIPLY'; Lk.new(rr.outputs[0],rm.inputs[0]); Lk.new(ramp.outputs[0],rm.inputs[1])
        rm2=N.new('ShaderNodeMath'); rm2.operation='MULTIPLY'; Lk.new(rm.outputs[0],rm2.inputs[0]); rm2.inputs[1].default_value=rim
        add=N.new('ShaderNodeMix'); add.data_type='RGBA'; add.blend_type='ADD'; Lk.new(rm2.outputs[0],add.inputs[0]); Lk.new(out_sock,add.inputs[6]); add.inputs[7].default_value=(1,0.93,0.85,1)
        out_sock=add.outputs[2]
    em=N.new('ShaderNodeEmission'); Lk.new(out_sock,em.inputs[0])
    o=N.new('ShaderNodeOutputMaterial'); Lk.new(em.outputs[0],o.inputs[0])
    return em
def img(path,cs='sRGB'):
    i=bpy.data.images.load(path,check_existing=True); i.colorspace_settings.name=cs; return i
def flat_mat(name,col,shadow=(0.5,0.45,0.6),rim=0.15,steps=((0,0),(0.42,1))):
    m,nt=nodes_mat(name); rgb=nt.nodes.new('ShaderNodeRGB'); rgb.outputs[0].default_value=(*col,1)
    toon_core(nt,rgb.outputs[0],shadow,rim,steps); return m
# skin with face / forearm / neck ink layers
def outline_mat(col=(0.03,0.025,0.03)):
    m=bpy.data.materials.get('Q_outline')
    if m: return m
    m,nt=nodes_mat('Q_outline'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1)
    o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0],o.inputs[0]); m.use_backface_culling=True
    return m
def add_outline(ob,th):
    om=outline_mat(); ob.data.materials.append(om)
    s=ob.modifiers.new('outline','SOLIDIFY'); s.thickness=th; s.offset=1.0; s.use_flip_normals=True; s.use_rim=False
    s.material_offset=len(ob.data.materials)-1; s.use_quality_normals=True
def metal_mat(name='Q_metal',tint=(0.82,0.84,0.9)):
    m,nt=nodes_mat(name); N=nt.nodes; Lk=nt.links
    g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.12; g.inputs['Color'].default_value=(*tint,1)
    s2r=N.new('ShaderNodeShaderToRGB'); Lk.new(g.outputs[0],s2r.inputs[0])
    bw=N.new('ShaderNodeRGBToBW'); Lk.new(s2r.outputs[0],bw.inputs[0])
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=0.5
    add=N.new('ShaderNodeMath'); add.operation='ADD'; Lk.new(bw.outputs[0],add.inputs[0])
    fm=N.new('ShaderNodeMath'); fm.operation='MULTIPLY'; Lk.new(lw.outputs[1],fm.inputs[0]); fm.inputs[1].default_value=0.6; Lk.new(fm.outputs[0],add.inputs[1])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; el=r.color_ramp.elements
    el[0].position=0.0; el[0].color=(0.05,0.055,0.07,1); el[1].position=0.25; el[1].color=(0.35,0.37,0.42,1)
    e3=el.new(0.55); e3.color=(0.72,0.75,0.82,1); e4=el.new(0.85); e4.color=(1.6,1.6,1.7,1)
    Lk.new(add.outputs[0],r.inputs[0])
    em=N.new('ShaderNodeEmission'); Lk.new(r.outputs[0],em.inputs[0]); o=N.new('ShaderNodeOutputMaterial'); Lk.new(em.outputs[0],o.inputs[0])
    return m
