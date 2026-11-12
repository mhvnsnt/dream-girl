# Part A: wardrobe + accessories on top of the look-dev character.
import bpy, bmesh, math, sys
sys.path.insert(0,'/workspace/cut101v4')
from mathutils import Vector, Matrix
from qlib import *
exec(open('/workspace/cut101v4/lookdev_fns.py').read())
sc=bpy.context.scene
body=bpy.data.objects['Q_body']; rig=bpy.data.objects['Q_rig']
shirt=bpy.data.objects['Q_shirt']; pants=bpy.data.objects['Q_pants']
OUT=bpy.data.materials['Q_outline']; METAL=bpy.data.materials['Q_metal']
LEATHER=flat_mat('Q_leather',(0.03,0.028,0.032),(0.4,0.4,0.55),0.7,steps=((0,0),(0.45,1)))
SOLE=flat_mat('Q_sole',(0.02,0.02,0.022),(0.5,0.5,0.6),0.3)
def ev(ob):
    st=[(m,m.show_viewport) for m in ob.modifiers]
    for m,_ in st: m.show_viewport=(m.type not in ('MASK','SOLIDIFY','SUBSURF'))
    dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg); me=e.to_mesh()
    r=[(v.co.copy(),v.normal.copy()) for v in me.vertices]; e.to_mesh_clear()
    for m,s_ in st: m.show_viewport=s_
    return r
def move_mod_last(ob,name):
    mods=ob.modifiers; i=mods.find(name)
    with bpy.context.temp_override(object=ob): bpy.ops.object.modifier_move_to_index(modifier=name,index=len(mods)-1)
def move_mod_first(ob,name):
    with bpy.context.temp_override(object=ob): bpy.ops.object.modifier_move_to_index(modifier=name,index=0)
# --- shirt: oversized boxy tee with a crew neck (shape key, before armature)
def shirt_shape():
    if not shirt.data.shape_keys: shirt.shape_key_add(name='Basis')
    k=shirt.shape_key_add(name='oversize'); k.value=1
    base=[v.co.copy() for v in shirt.data.vertices]
    # rest-pose evaluated normals approximate with mesh normals
    for i,v in enumerate(shirt.data.vertices):
        c=base[i]; n=v.normal
        r=math.hypot(c.x,c.y+0.01)
        d=Vector()
        if c.z>1.445 and r<0.11:   # crew neck pull-in
            t=min(1,(c.z-1.445)/0.04)
            tr=max(0.072,r*(1-0.35*t)); s=tr/max(r,1e-4)
            d+=Vector((c.x*s-c.x,(c.y+0.01)*s-(c.y+0.01),0.012*t))
        else:
            loose=0.010+0.028*max(0,min(1,(1.30-c.z)/0.30))   # boxier toward the hem
            d+=n*loose
            if abs(c.x)>0.17 and c.z>1.15: d+=n*0.012     # wide short sleeves
        k.data[i].co=c+d
shirt_shape()
# --- pants: baggy cargo, extra volume on thighs/shins
def pants_shape():
    if not pants.data.shape_keys: pants.shape_key_add(name='Basis')
    k=pants.shape_key_add(name='baggy'); k.value=1
    for i,v in enumerate(pants.data.vertices):
        c=v.co.copy(); n=v.normal
        amt=0.012+0.022*max(0,min(1,(0.85-c.z)/0.4))
        if c.z>0.95: amt=0.006
        if c.z<0.46: amt=0.034*max(0,(c.z-0.36)/0.10)   # taper into the boot shaft
        k.data[i].co=c+n*amt
pants_shape()
# --- helper: rigid accessory parented to a bone at rest
def bone_parent(ob,bone):
    ob.parent=rig; ob.parent_type='BONE'; ob.parent_bone=bone
    pb=rig.data.bones[bone]
    M=rig.matrix_world@pb.matrix_local@Matrix.Translation((0,pb.length,0))
    ob.matrix_parent_inverse=M.inverted()
def link(ob,col=None): (col or sc.collection).objects.link(ob)
def ring_mesh(name,center,axis,r,minor,seg=24,flat=1.0,mat=None):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=seg,radius1=r,radius2=r,depth=minor*2*flat)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); link(ob)
    q=Vector((0,0,1)).rotation_difference(axis); ob.matrix_world=Matrix.Translation(center)@q.to_matrix().to_4x4()
    s=ob.modifiers.new('sol','SOLIDIFY'); s.thickness=minor; s.offset=0
    ob.data.materials.append(mat)
    return ob
def torus(name,center,axis,R,r,mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=36,minor_segments=10)
    ob=bpy.context.active_object; ob.name=name
    q=Vector((0,0,1)).rotation_difference(axis); ob.matrix_world=Matrix.Translation(center)@q.to_matrix().to_4x4()
    ob.data.materials.clear(); ob.data.materials.append(mat); return ob
def box(name,center,size,mat,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1); ob=bpy.context.active_object; ob.name=name
    ob.scale=size; ob.location=center
    if rot: ob.rotation_euler=rot
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
    ob.data.materials.clear(); ob.data.materials.append(mat); return ob
def outline(ob,th):
    ob.data.materials.append(OUT); s=ob.modifiers.new('outline','SOLIDIFY'); s.thickness=th; s.offset=1; s.use_flip_normals=True; s.use_rim=False; s.material_offset=len(ob.data.materials)-1
# radius of a mesh around a vertical axis at height z (rest, evaluated)
BODYIDX=None
def leg_ring(ob,z,side_sign,band=0.012):
    global BODYIDX
    E=ev(ob)
    if ob==body:
        if BODYIDX is None:
            gi=body.vertex_groups['body'].index
            BODYIDX=set(v.index for v in body.data.vertices if any(g.group==gi for g in v.groups))
        E=[E[i] for i in BODYIDX]
    pts=[c for c,n in E if abs(c.z-z)<band and c.x*side_sign>0.008]
    if not pts: return Vector((0.1*side_sign,0,z)),0.06
    cx=(min(p.x for p in pts)+max(p.x for p in pts))/2; cy=(min(p.y for p in pts)+max(p.y for p in pts))/2
    R=max(math.hypot(p.x-cx,p.y-cy) for p in pts)
    return Vector((cx,cy,z)),R
# --- boots (built from the body's own feet/shins, inflated + platform sole)
PLAT=0.075
def boots():
    co=ev(body); vg={g.name:g.index for g in body.vertex_groups}
    keep=set()
    for v in body.data.vertices:
        if co[v.index][0].z<0.44 and any(g.group==vg['body'] for g in v.groups): keep.add(v.index)
    me=body.data.copy(); ob=bpy.data.objects.new('Q_boots',me); link(ob)
    ob.parent=rig
    bm=bmesh.new(); bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in keep],context='VERTS')
    bm.to_mesh(me); bm.free()
    # materials / modifiers: smooth away toes, inflate, then armature
    for m in list(ob.modifiers): ob.modifiers.remove(m)
    sm=ob.modifiers.new('smooth','SMOOTH'); sm.factor=1.0; sm.iterations=25
    dp=ob.modifiers.new('inflate','DISPLACE'); dp.strength=0.042; dp.mid_level=0
    am=ob.modifiers.new('arm','ARMATURE'); am.object=rig
    me.materials.clear(); me.materials.append(LEATHER)
    sub=ob.modifiers.new('subd','SUBSURF'); sub.levels=1; sub.render_levels=1
    outline(ob,0.004)
    # platform soles + straps per side
    for side,sx in (('L',1),('R',-1)):
        ank=Vector((0.1*sx,-0.06,0)); 
        fv=[c for (c,n) in co if c.z<0.05 and c.x*sx>0.03 and c.x*sx<0.2]
        xs=[c.x for c in fv]; ys=[c.y for c in fv]
        cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
        sole=box('Q_sole_'+side,(cx,cy-0.01,-PLAT/2+0.004),((max(xs)-min(xs))+0.07,(max(ys)-min(ys))+0.07,PLAT),SOLE)
        bv=sole.modifiers.new('bev','BEVEL'); bv.width=0.018; bv.segments=4
        outline(sole,0.004); bone_parent(sole,'foot.'+side)
        for j,z in enumerate((0.13,0.235,0.34)):
            C,R=leg_ring(body,z,sx); R+=0.033
            st=ring_mesh(f'Q_bstrap_{side}{j}',C,Vector((0,0,1)),R+0.004,0.004,mat=LEATHER); st.scale.z=2.4
            outline(st,0.003); bone_parent(st,'lowerleg02.'+side)
            bk=box(f'Q_bbuckle_{side}{j}',C+Vector((sx*R,0,0)),(0.007,0.024,0.02),METAL)
            outline(bk,0.002); bone_parent(bk,'lowerleg02.'+side)
    return ob
B=boots()
rig.location.z+=PLAT
# --- thigh straps + buckles on the pants, hanging straps, hip chain
def pant_straps():
    for side,sx in (('L',1),('R',-1)):
        for j,z in enumerate((0.80,0.62)):
            C,R=leg_ring(body,z,sx); R+=0.045
            cx,cy=C.x,C.y
            st=ring_mesh(f'Q_pstrap_{side}{j}',C,Vector((0,0,1)),R,0.004,mat=LEATHER); st.scale.z=2.6
            outline(st,0.003); bone_parent(st,'upperleg02.'+side if z>0.6 else 'upperleg02.'+side)
            bk=box(f'Q_pbuckle_{side}{j}',Vector((cx+0.02*sx,cy-R,z)),(0.026,0.006,0.02),METAL); outline(bk,0.002); bone_parent(bk,'upperleg02.'+side)
        # hanging strap (front of thigh)
        hs=box(f'Q_hang_{side}',Vector((0.07*sx,-0.115,0.62)),(0.022,0.004,0.2),LEATHER); outline(hs,0.003); bone_parent(hs,'upperleg02.'+side)
        hb=box(f'Q_hangbk_{side}',Vector((0.07*sx,-0.12,0.52)),(0.026,0.006,0.016),METAL); bone_parent(hb,'upperleg02.'+side)
    # hip chain: catenary of links from front-left belt loop to the back
    links=[]; n=26
    p0=Vector((0.11,-0.11,0.98)); p1=Vector((0.17,0.05,0.96))
    for i in range(n):
        t=i/(n-1); p=p0.lerp(p1,t); p.z-=0.11*math.sin(math.pi*t); p.y-=0.03*math.sin(math.pi*t)
        ax=(p1-p0).normalized()
        o=torus(f'Q_chainlink{i}',p,Vector((0,0,1)).cross(ax).normalized() if i%2 else Vector((0,0,1)),0.0075,0.0018,METAL)
        o.scale=(1.6,1,1); links.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in links: o.select_set(True)
    bpy.context.view_layer.objects.active=links[0]; bpy.ops.object.join(); ch=bpy.context.active_object; ch.name='Q_chain'
    bone_parent(ch,'pelvis.L')
pant_straps()
# --- wrist: silver bead bracelet (R), studded leather cuff (L)
def wrists():
    for side in ('R','L'):
        pb=rig.data.bones['lowerarm02.'+side]
        head=rig.matrix_world@pb.head_local; tail=rig.matrix_world@pb.tail_local
        ax=(tail-head).normalized(); c=tail-ax*0.03
        if side=='R':
            beads=[]
            q=Vector((0,0,1)).rotation_difference(ax)
            for i in range(16):
                a=i/16*2*math.pi; p=c+q@Vector((math.cos(a)*0.034,math.sin(a)*0.028,0))
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0055,segments=12,ring_count=8,location=p); beads.append(bpy.context.active_object)
            bpy.ops.object.select_all(action='DESELECT')
            for o in beads: o.select_set(True)
            bpy.context.view_layer.objects.active=beads[0]; bpy.ops.object.join(); br=bpy.context.active_object; br.name='Q_bracelet'
            br.data.materials.clear(); br.data.materials.append(METAL); outline(br,0.0015)
        else:
            br=ring_mesh('Q_cuff',c,ax,0.037,0.011,mat=LEATHER); br.scale=(1,0.85,1); outline(br,0.003)
            for i in range(10):
                q=Vector((0,0,1)).rotation_difference(ax); a=i/10*2*math.pi
                p=c+q@Vector((math.cos(a)*0.042,math.sin(a)*0.036,0))
                bpy.ops.mesh.primitive_cone_add(radius1=0.004,radius2=0.0005,depth=0.007,vertices=8,location=p)
                s=bpy.context.active_object; s.rotation_euler=(q@Vector((math.cos(a),math.sin(a),0))).to_track_quat('Z','Y').to_euler(); s.data.materials.append(METAL); bone_parent(s,'lowerarm02.'+side)
        bone_parent(br,'lowerarm02.'+side)
wrists()
# --- eyeballs filling the eye openings, textured with the same sheet projection
bpy.data.objects['Q_septum'].hide_render=True
print('extras ok')
bpy.ops.wm.save_as_mainfile(filepath='/workspace/cut101v4/q_char_full.blend')
