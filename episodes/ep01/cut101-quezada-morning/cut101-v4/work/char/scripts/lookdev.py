# CUT101 v4 — Quezada look-dev: toon materials, projected official-sheet face,
# anime-face reshape, outlines, boots/straps/metal. Run on q_char_raw.blend.
import bpy, bmesh, math, sys, os
sys.path.insert(0,'/workspace/cut101v4')
from mathutils import Vector, Matrix
from qlib import *
import builtins
TEX='/workspace/cut101v4/tex'
sc=bpy.context.scene
body=bpy.data.objects['Q_body']; rig=bpy.data.objects['Q_rig']
# ---------- evaluated rest coords (masks off)
def eval_coords(ob):
    mods=[(m,m.show_viewport) for m in ob.modifiers]
    for m,_ in mods: m.show_viewport = (m.type not in ('MASK','ARMATURE'))
    dg=bpy.context.evaluated_depsgraph_get(); me=ob.evaluated_get(dg).to_mesh()
    co=[v.co.copy() for v in me.vertices]; no=[v.normal.copy() for v in me.vertices]
    ob.evaluated_get(dg).to_mesh_clear()
    for m,s in mods: m.show_viewport=s
    return co,no
co,no=eval_coords(body)
VG={g.name:g.index for g in body.vertex_groups}
def members(g,th=0.3):
    gi=VG[g]; return [v.index for v in body.data.vertices if any(x.group==gi and x.weight>th for x in v.groups)]
def cen(idx): return sum((co[i] for i in idx),Vector())/len(idx)
eyeL=cen(members('joint-l-eye')); eyeR=cen(members('joint-r-eye'))
lips=members('lips'); lipz=sum(co[i].z for i in lips)/len(lips)
bodyset=set(members('body',0.01))
# chin: lowest front-center vertex of head above neck
cands=sorted([(co[i].y,co[i].z) for i in bodyset if abs(co[i].x)<0.006 and 1.45<co[i].z<1.60])
# chin = the frontmost (min y) point below the lips
chin=min([c for c in cands if c[1]<lipz-0.01])[1] if False else None
prof=sorted([(round(co[i].z,3),round(co[i].y,3)) for i in bodyset if abs(co[i].x)<0.004 and 1.44<co[i].z<1.66 and co[i].y<-0.03])
print('PROFILE',prof)
ys=[(co[i].y,co[i].z) for i in bodyset if abs(co[i].x)<0.004 and 1.48<co[i].z<lipz-0.01 and co[i].y<-0.03]
chin=1.525
eyez=eyeL.z
print('eye',eyez,'lip',lipz,'chin',chin,'spacing',eyeL.x-eyeR.x)
# ---------- drawing landmarks (head-study crop px, 468x456; texture is x4)
PX=dict(eyeL=290.0,eyeR=173.0,eyey=191.0,mouth=303.0,chin=357.0,cx=233.0,W=468.0,H=456.0)
sx=(PX['eyeL']-PX['eyeR'])/(eyeL.x-eyeR.x)   # px per metre
BL=0.5
tgt_mouth=lipz+BL*((eyez-(PX['mouth']-PX['eyey'])/sx)-lipz)
tgt_chin =chin+BL*((eyez-(PX['chin'] -PX['eyey'])/sx)-chin)
sy=(PX['mouth']-PX['eyey'])/(eyez-tgt_mouth)
print('sx',sx,'sy',sy,'tgt mouth',tgt_mouth,'tgt chin',tgt_chin)
# ---------- anime face reshape as a shape key (vertical remap of the lower face)
def fz(z):
    # piecewise: eye fixed; lip->tgt_mouth; chin->tgt_chin; blend to identity at neck (chin-0.06)
    nb=chin-0.07
    if z>=eyez: return z
    if z>=lipz: t=(z-lipz)/(eyez-lipz); return tgt_mouth+t*(eyez-tgt_mouth)
    if z>=chin: t=(z-chin)/(lipz-chin); return tgt_chin+t*(tgt_mouth-tgt_chin)
    if z>=nb: t=(z-nb)/(chin-nb); return nb+t*(tgt_chin-nb)
    return z
headcen=Vector((0,-0.02,eyez))
sk=body.shape_key_add(name='anime_face',from_mix=False)
for i in bodyset:
    c=co[i]
    if c.z<chin-0.08: continue
    # only the head/face region (front half gets full remap, back of skull partial)
    w=1.0 if c.y<0.0 else max(0.0,1.0+c.y/0.06)
    nz=fz(c.z)
    d=Vector((0,0,(nz-c.z)*w))
    # slight narrowing of the jaw for the anime read
    if c.z<lipz+0.01 and c.z>chin-0.05: d.x=-c.x*0.06*w
    base=body.data.shape_keys.key_blocks['Basis'].data[i].co
    sk.data[i].co=base+d
sk.value=1.0
co,no=eval_coords(body)
# ---------- projection UVs + weights
def add_uv(ob,name):
    if name not in ob.data.uv_layers: ob.data.uv_layers.new(name=name)
    return ob.data.uv_layers[name]
def add_col(ob,name):
    if name in ob.data.color_attributes: return ob.data.color_attributes[name]
    return ob.data.color_attributes.new(name,'FLOAT_COLOR','POINT')
uvf=add_uv(body,'faceproj'); uva=add_uv(body,'armproj')
fw=[0.0]*len(co); aw=[0.0]*len(co); nw=[0.0]*len(co)
fuv=[(0,0)]*len(co); auv=[(0.001,0.001)]*len(co)
neck_lo=chin-0.11
for i in range(len(co)):
    c=co[i]; n=no[i]
    px=PX['cx']+(c.x)*sx; py=PX['eyey']-(c.z-eyez)*sy
    fuv[i]=(px/PX['W'],1-py/PX['H'])
    if i in bodyset and c.z>neck_lo:
        front=max(0.0,min(1.0,(-n.y-0.15)/0.45))
        fw[i]=front
        nw[i]=(1.0 if ((chin-0.075)<c.z<chin-0.005 and math.hypot(c.x,c.y+0.02)<0.075) else 0.0)
# forearm cylindrical projection (R raised arm strip, L hanging arm strip)
def forearm(side):
    idx=set(members('lowerarm01.'+side,0.2))|set(members('lowerarm02.'+side,0.2))
    el=cen(members('joint-%s-elbow'%('r' if side=='R' else 'l'))); wr=cen(members('joint-%s-hand'%('r' if side=='R' else 'l')))
    ax=(wr-el); L=ax.length; ax.normalize()
    outward=Vector((-1 if side=='R' else 1,0,0)); up=(outward-ax*outward.dot(ax)).normalized()
    fwd=ax.cross(up)
    for i in idx:
        if i not in bodyset: continue
        d=co[i]-el; t=d.dot(ax)/L
        r=d-ax*d.dot(ax); ang=math.atan2(r.dot(fwd),r.dot(up))
        u=0.5+ang/(math.radians(140)); v=1-max(0,min(1,(t-0.05)/0.85))
        wgt=max(0,1-abs(ang)/math.radians(70))*(1 if 0.05<t<0.92 else 0)
        auv[i]=(u*0.5+(0 if side=='R' else 0.5),v); aw[i]=max(aw[i],wgt)
forearm('R'); forearm('L')
for p in body.data.polygons:
    for li in p.loop_indices:
        vi=body.data.loops[li].vertex_index
        uvf.data[li].uv=fuv[vi]; uva.data[li].uv=auv[vi]
for nm_,arr in (('w_face',fw),('w_arm',aw),('w_neck',nw)):
    at_=body.data.attributes.get(nm_) or body.data.attributes.new(nm_,'FLOAT','POINT')
    at_.data.foreach_set('value',arr)
# ---------- materials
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
def skin_mat():
    m,nt=nodes_mat('Q_skin'); N=nt.nodes; Lk=nt.links
    skin=N.new('ShaderNodeRGB'); skin.outputs[0].default_value=(0.86,0.66,0.55,1)
    class _S: pass
    sep=_S(); sep.outputs=[]
    for nm_ in ('w_face','w_arm','w_neck'):
        a_=N.new('ShaderNodeAttribute'); a_.attribute_name=nm_; sep.outputs.append(a_.outputs['Fac'])
    uvf=N.new('ShaderNodeUVMap'); uvf.uv_map='faceproj'
    faces=[]
    for st in ('open','half','closed'):
        t=N.new('ShaderNodeTexImage'); t.image=img(f'{TEX}/face_{st}.png'); t.extension='CLIP'; t.interpolation='Cubic'; Lk.new(uvf.outputs[0],t.inputs[0]); t.name='face_'+st; faces.append(t)
    # eye state switch: value 0=open 1=half 2=closed
    ev=N.new('ShaderNodeValue'); ev.name='EYESTATE'; ev.label='EYESTATE'; ev.outputs[0].default_value=0.0
    g1=N.new('ShaderNodeMath'); g1.operation='GREATER_THAN'; Lk.new(ev.outputs[0],g1.inputs[0]); g1.inputs[1].default_value=0.5
    g2=N.new('ShaderNodeMath'); g2.operation='GREATER_THAN'; Lk.new(ev.outputs[0],g2.inputs[0]); g2.inputs[1].default_value=1.5
    m1=N.new('ShaderNodeMix'); m1.data_type='RGBA'; Lk.new(g1.outputs[0],m1.inputs[0]); Lk.new(faces[0].outputs[0],m1.inputs[6]); Lk.new(faces[1].outputs[0],m1.inputs[7])
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; Lk.new(g2.outputs[0],m2.inputs[0]); Lk.new(m1.outputs[2],m2.inputs[6]); Lk.new(faces[2].outputs[0],m2.inputs[7])
    mask=N.new('ShaderNodeTexImage'); mask.image=img(TEX+'/face_mask.png','Non-Color'); mask.extension='CLIP'; Lk.new(uvf.outputs[0],mask.inputs[0])
    fwm=N.new('ShaderNodeMath'); fwm.operation='MULTIPLY'; Lk.new(sep.outputs[0],fwm.inputs[0]); Lk.new(mask.outputs[0],fwm.inputs[1])
    # face ink: luminance of drawing -> multiply skin (keep the drawing's own tones)
    inkmix=N.new('ShaderNodeMix'); inkmix.data_type='RGBA'; Lk.new(fwm.outputs[0],inkmix.inputs[0]); inkmix.inputs[6].default_value=(1,1,1,1); Lk.new(m2.outputs[2],inkmix.inputs[7])
    # forearm ink
    uva=N.new('ShaderNodeUVMap'); uva.uv_map='armproj'
    at=N.new('ShaderNodeTexImage'); at.image=img(TEX+'/forearm_atlas.png'); at.extension='CLIP'; Lk.new(uva.outputs[0],at.inputs[0])
    am=N.new('ShaderNodeMix'); am.data_type='RGBA'; Lk.new(sep.outputs[1],am.inputs[0]); am.inputs[6].default_value=(1,1,1,1); Lk.new(at.outputs[0],am.inputs[7])
    # neck wrap: tile the neck band around (box mapping via object coords)
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); Lk.new(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(9,9,9)
    nbt=N.new('ShaderNodeTexImage'); nbt.image=img(TEX+'/neck_band.png'); nbt.projection='BOX'; nbt.projection_blend=0.3; Lk.new(mp.outputs[0],nbt.inputs[0])
    nwm=N.new('ShaderNodeMath'); nwm.operation='MULTIPLY'; Lk.new(sep.outputs[2],nwm.inputs[0])
    inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1.0; Lk.new(fwm.outputs[0],inv.inputs[1]); Lk.new(inv.outputs[0],nwm.inputs[1])
    nm=N.new('ShaderNodeMix'); nm.data_type='RGBA'; Lk.new(nwm.outputs[0],nm.inputs[0]); nm.inputs[6].default_value=(1,1,1,1); Lk.new(nbt.outputs[0],nm.inputs[7])
    mul1=N.new('ShaderNodeMix'); mul1.data_type='RGBA'; mul1.blend_type='MULTIPLY'; mul1.inputs[0].default_value=1; Lk.new(inkmix.outputs[2],mul1.inputs[6]); Lk.new(am.outputs[2],mul1.inputs[7])
    mul2=N.new('ShaderNodeMix'); mul2.data_type='RGBA'; mul2.blend_type='MULTIPLY'; mul2.inputs[0].default_value=1; Lk.new(mul1.outputs[2],mul2.inputs[6]); Lk.new(nm.outputs[2],mul2.inputs[7])
    mul3=N.new('ShaderNodeMix'); mul3.data_type='RGBA'; mul3.blend_type='MULTIPLY'; mul3.inputs[0].default_value=1; Lk.new(skin.outputs[0],mul3.inputs[6]); Lk.new(mul2.outputs[2],mul3.inputs[7])
    toon_core(nt,mul3.outputs[2],(0.78,0.6,0.62),0.18)
    return m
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
INK=skin_mat()
body.data.materials.clear(); body.data.materials.append(INK)
# ---- bake the projected ink (face/neck/forearm) into ONE texture on MPFB's UVMap (Cycles)
def bake_ink():
    nt=INK.node_tree; N=nt.nodes
    em=[n for n in N if n.type=='EMISSION'][0]
    nt.links.new(N['Mix.006'].outputs[2],em.inputs[0])
    sc.render.engine='CYCLES'; sc.cycles.samples=1; sc.cycles.device='CPU'
    sc.render.bake.margin=16
    for m in body.modifiers:
        if m.type=='SOLIDIFY': m.show_render=False; m.show_viewport=False
    body.data.uv_layers.active=body.data.uv_layers['UVMap']
    bpy.context.view_layer.objects.active=body; body.select_set(True)
    out={}
    for k,st in enumerate(('open','half','closed')):
        N['EYESTATE'].outputs[0].default_value=float(k)
        im=bpy.data.images.new('ink_'+st,4096,4096,alpha=False); im.generated_color=(1,1,1,1)
        tn=N.new('ShaderNodeTexImage'); tn.image=im; N.active=tn; tn.select=True
        bpy.ops.object.bake(type='EMIT',uv_layer='UVMap',use_clear=True)
        im.filepath_raw=f'{TEX}/ink_{st}.png'; im.file_format='PNG'; im.save()
        N.remove(tn); out[st]=im
        print('baked',st)
    for m in body.modifiers:
        if m.type=='SOLIDIFY': m.show_render=True; m.show_viewport=True
    sc.render.engine='BLENDER_EEVEE'
    return out
INKS=bake_ink()
def skin_final():
    m,nt=nodes_mat('Q_skin'); N=nt.nodes; Lk=nt.links
    skin=N.new('ShaderNodeRGB'); skin.outputs[0].default_value=(0.86,0.66,0.55,1)
    uv=N.new('ShaderNodeUVMap'); uv.uv_map='UVMap'
    ts=[]
    for st in ('open','half','closed'):
        t=N.new('ShaderNodeTexImage'); t.image=img(f'{TEX}/ink_{st}.png'); t.interpolation='Cubic'; Lk.new(uv.outputs[0],t.inputs[0]); ts.append(t)
    ev=N.new('ShaderNodeValue'); ev.name='EYESTATE'; ev.label='EYESTATE'
    g1=N.new('ShaderNodeMath'); g1.operation='GREATER_THAN'; Lk.new(ev.outputs[0],g1.inputs[0]); g1.inputs[1].default_value=0.5
    g2=N.new('ShaderNodeMath'); g2.operation='GREATER_THAN'; Lk.new(ev.outputs[0],g2.inputs[0]); g2.inputs[1].default_value=1.5
    m1=N.new('ShaderNodeMix'); m1.data_type='RGBA'; Lk.new(g1.outputs[0],m1.inputs[0]); Lk.new(ts[0].outputs[0],m1.inputs[6]); Lk.new(ts[1].outputs[0],m1.inputs[7])
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; Lk.new(g2.outputs[0],m2.inputs[0]); Lk.new(m1.outputs[2],m2.inputs[6]); Lk.new(ts[2].outputs[0],m2.inputs[7])
    mul=N.new('ShaderNodeMix'); mul.data_type='RGBA'; mul.blend_type='MULTIPLY'; mul.inputs[0].default_value=1; Lk.new(skin.outputs[0],mul.inputs[6]); Lk.new(m2.outputs[2],mul.inputs[7])
    toon_core(nt,mul.outputs[2],(0.78,0.6,0.62),0.18)
    return m
SKIN=skin_final()
body.data.materials.clear(); body.data.materials.append(SKIN)
# shirt: black + official graphic projected on the chest (front planar)
def shirt_mat(sh):
    sco,sno=eval_coords(sh)
    uv=add_uv(sh,'graphic'); col=add_col(sh,'gw')
    # graphic box on chest (metres): centre x=0, top under collar
    gw_=0.30; gh_=gw_*280/205; top=1.43
    for p in sh.data.polygons:
        for li in p.loop_indices:
            vi=sh.data.loops[li].vertex_index; c=sco[vi]
            uv.data[li].uv=((c.x+gw_/2)/gw_,(c.z-(top-gh_))/gh_)
    for i,c in enumerate(sco):
        f=max(0.0,min(1.0,(-sno[i].y-0.2)/0.4)); col.data[i].color=(f,f,f,1)
    m,nt=nodes_mat('Q_shirt'); N=nt.nodes; Lk=nt.links
    base=N.new('ShaderNodeRGB'); base.outputs[0].default_value=(0.028,0.026,0.032,1)
    uvn=N.new('ShaderNodeUVMap'); uvn.uv_map='graphic'
    t=N.new('ShaderNodeTexImage'); t.image=img(TEX+'/shirt_graphic.png'); t.extension='CLIP'; t.interpolation='Cubic'; Lk.new(uvn.outputs[0],t.inputs[0])
    at=N.new('ShaderNodeAttribute'); at.attribute_name='gw'
    mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; Lk.new(t.outputs[1],mm.inputs[0]); Lk.new(at.outputs[2],mm.inputs[1])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; Lk.new(mm.outputs[0],mx.inputs[0]); Lk.new(base.outputs[0],mx.inputs[6]); Lk.new(t.outputs[0],mx.inputs[7])
    toon_core(nt,mx.outputs[2],(0.45,0.45,0.6),0.6,steps=((0,0),(0.4,1)))
    sh.data.materials.clear(); sh.data.materials.append(m)
shirt=bpy.data.objects['Q_shirt']; pants=bpy.data.objects['Q_pants']; sep_=bpy.data.objects['Q_septum']
shirt_mat(shirt)
pants.data.materials.clear(); pants.data.materials.append(flat_mat('Q_pants',(0.035,0.033,0.04),(0.45,0.45,0.6),0.5))
METAL=metal_mat()
sep_.data.materials.clear(); sep_.data.materials.append(METAL)
for ob in (shirt,pants):
    s=ob.modifiers.new('subd','SUBSURF'); s.levels=1; s.render_levels=2
    # move armature after subd? keep armature first
add_outline(body,0.0025); add_outline(shirt,0.004); add_outline(pants,0.004)
print('done materials')
bpy.ops.wm.save_as_mainfile(filepath='/workspace/cut101v4/q_char_look.blend')
