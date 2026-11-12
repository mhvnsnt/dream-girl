# Dreadlocks: real strand chains rooted on MPFB's scalp, verlet-simulated
# per frame against the posed body/shirt (BVH collision), gravity + head inertia.
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
NP=14           # points per dread
RAD=0.0056      # dread radius
def head_mat(rig):
    pb=rig.pose.bones['head']; return rig.matrix_world@pb.matrix
def scalp_roots(body,rig,n=150,seed=7):
    st=[(m,m.show_viewport) for m in body.modifiers]
    for m,_ in st: m.show_viewport=(m.type not in ('MASK','SOLIDIFY','SUBSURF'))
    dg=bpy.context.evaluated_depsgraph_get(); e=body.evaluated_get(dg); me=e.to_mesh()
    gi=body.vertex_groups['scalp'].index
    idx=[v.index for v in body.data.vertices if any(g.group==gi and g.weight>0.5 for g in v.groups)]
    P=[(body.matrix_world@me.vertices[i].co, (body.matrix_world.to_3x3()@me.vertices[i].normal).normalized()) for i in idx]
    e.to_mesh_clear()
    for m,s in st: m.show_viewport=s
    # farthest point sampling
    rnd=random.Random(seed); chosen=[rnd.randrange(len(P))]
    d=[ (P[i][0]-P[chosen[0]][0]).length for i in range(len(P))]
    while len(chosen)<n:
        j=max(range(len(P)),key=lambda k:d[k]); chosen.append(j)
        for k in range(len(P)): d[k]=min(d[k],(P[k][0]-P[j][0]).length)
    H=head_mat(rig); Hi=H.inverted()
    roots=[]
    for j in chosen:
        p,nrm=P[j]
        roots.append((Hi@p,(Hi.to_3x3()@nrm).normalized(),p.copy(),nrm.copy()))
    return roots
def lengths_for(roots,rig):
    H=head_mat(rig); L=[]
    rnd=random.Random(3)
    for (pl,nl,pw,nw) in roots:
        front=-(pl.y if False else 0)
        # front of head in world at rest is -Y
        fy=pw.y-(H.translation.y); 
        if fy<-0.06 and pw.z>H.translation.z+0.10: L.append(0.30+0.08*rnd.random())   # front locks: hang beside the face to chest
        else: L.append(0.40+0.08*rnd.random())
    return L
class Sim:
    def __init__(s,roots,lens):
        s.roots=roots; s.lens=lens; s.n=len(roots)
        s.P=np.zeros((s.n,NP,3)); s.Pp=None
    def init_rest(s,rig):
        H=head_mat(rig); Hi=H.inverted()
        hc=H.translation
        s.rootdir=[]
        for (pl,nl,pw,nw) in s.roots:
            v=pw-hc
            sx=math.copysign(1.0,v.x+1e-4)
            if v.y<-0.06 and pw.z>hc.z+0.10 and abs(v.x)<0.025 and False: d=Vector((sx*0.35,-1.0,-0.8))   # (disabled: brow strands blocked the eyes)
            elif v.y<-0.06 and pw.z>hc.z+0.10: d=Vector((sx*1.0,-0.15,-0.35))         # centre part: front locks frame the face
            else: d=Vector((v.x*2.0,v.y*1.4+0.25,-0.9))                         # sides/back fall down and back
            n_=nw.normalized(); d=(d-n_*d.dot(n_)).normalized()
            s.rootdir.append((Hi.to_3x3()@d).normalized())
        for i,(pl,nl,pw,nw) in enumerate(s.roots):
            seg=s.lens[i]/(NP-1); r=H@pl; nn=(H.to_3x3()@nl).normalized()
            dd=(H.to_3x3()@s.rootdir[i]).normalized()
            for k in range(NP):
                p=r+nn*min(k,1)*seg*0.5+dd*min(k,3)*seg+Vector((0,0,-1))*max(0,k-3)*seg
                s.P[i,k]=p
        s.Pp=s.P.copy()
    def step(s,rig,bvhs,dt=1/24,sub=4,settle=False,wind=(0,0,0)):
        H=head_mat(rig); R3=H.to_3x3()
        g=np.array([0,0,-9.81])+np.array(wind)
        h=dt/sub
        for it in range(sub):
            V=(s.P-s.Pp)*(0.90 if not settle else 0.6)
            s.Pp=s.P.copy()
            s.P=s.P+V+g*h*h
            for i,(pl,nl,pw,nw) in enumerate(s.roots):
                seg=s.lens[i]/(NP-1)
                r=np.array(H@pl); nn=np.array(R3@nl); nn/=np.linalg.norm(nn)
                dn=np.array(R3@s.rootdir[i]); dn/=np.linalg.norm(dn)
                s.P[i,0]=r; s.P[i,1]=r+(nn*0.45+dn*0.9)/np.linalg.norm(nn*0.45+dn*0.9)*seg
            for c in range(6):
                for i in range(s.n):
                    seg=s.lens[i]/(NP-1); Q=s.P[i]
                    for k in range(1,NP-1):
                        d=Q[k+1]-Q[k]; L=np.linalg.norm(d)+1e-9
                        corr=d*(1-seg/L)
                        if k==1: Q[k+1]-=corr
                        else: Q[k]+=corr*0.5; Q[k+1]-=corr*0.5
                        # bending stiffness (keep k-1..k+1 fairly straight)
                        if k>=1:
                            d2=Q[k+1]-Q[k-1]; L2=np.linalg.norm(d2)+1e-9; tgt=seg*1.82
                            if L2<tgt:
                                cc=d2*(1-tgt/L2)*0.25
                                if k-1>=2: Q[k-1]+=cc
                                Q[k+1]-=cc
                # collisions
                for b in bvhs:
                    for i in range(s.n):
                        for k in range(2,NP):
                            p=Vector(s.P[i,k]); hit=b.find_nearest(p,0.05)
                            if hit[0] is None: continue
                            loc,nrm=hit[0],hit[1]
                            dd=(p-loc).dot(nrm); m=RAD+0.004
                            if dd<m: s.P[i,k]=np.array(loc+nrm*m)
def bvh_of(ob):
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg)
    me=e.to_mesh()
    M=e.matrix_world.copy()
    vs=[M@v.co for v in me.vertices]; ps=[tuple(p.vertices) for p in me.polygons]
    e.to_mesh_clear()
    return BVHTree.FromPolygons(vs,ps)
# ---------------- geometry
def make_curves(name,n,radius,mat,res=3):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=radius; cu.bevel_resolution=res; cu.use_fill_caps=True
    cu.resolution_u=3
    for i in range(n):
        sp=cu.splines.new('NURBS'); sp.points.add(NP-1); sp.order_u=3; sp.use_endpoint_u=True
    ob=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(ob)
    cu.materials.append(mat); return ob
def set_curves(ob,P,taper=True):
    for i,sp in enumerate(ob.data.splines):
        for k,pt in enumerate(sp.points):
            pt.co=(P[i,k,0],P[i,k,1],P[i,k,2],1); pt.radius=1.0 if k<NP-1 else 0.75
RING_T=[]
def ring_template(seg=10):
    vs=[];fs=[]
    for a in range(seg):
        t=a/seg*2*math.pi
        for j in range(6):
            u=j/6*2*math.pi; r=1.12+0.22*math.cos(u); z=0.85*math.sin(u)
            vs.append((math.cos(t)*r,math.sin(t)*r,z))
    for a in range(seg):
        b=(a+1)%seg
        for q in range(6):
            q2=(q+1)%6; fs.append((a*6+q,a*6+q2,b*6+q2,b*6+q))
    return vs,fs
def make_rings(name,count,mat):
    vs,fs=ring_template(); me=bpy.data.meshes.new(name)
    V=[];F=[]
    for c in range(count):
        o=len(V); V+=vs; F+=[tuple(x+o for x in f) for f in fs]
    me.from_pydata(V,[],F); me.materials.append(mat)
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob); return ob
def ring_slots(n,seed=11):
    rnd=random.Random(seed); out=[]
    for i in range(n):
        for k in rnd.sample(range(3,NP-1),3 if rnd.random()<0.6 else 2):
            out.append((i,k,rnd.random()))
    return out
def set_rings(ob,P,slots):
    vs,fs=ring_template(); nv=len(vs)
    co=np.zeros((len(slots)*nv,3))
    for s_,(i,k,f) in enumerate(slots):
        a=Vector(P[i,k]); b=Vector(P[i,k+1]); c=a.lerp(b,0.3+0.4*f)
        ax=(b-a).normalized(); q=Vector((0,0,1)).rotation_difference(ax)
        M=Matrix.Translation(c)@q.to_matrix().to_4x4()@Matrix.Diagonal((RAD,RAD,0.0042,1))
        for j,v in enumerate(vs): co[s_*nv+j]=M@Vector(v)
    ob.data.vertices.foreach_set('co',co.ravel()); ob.data.update()
