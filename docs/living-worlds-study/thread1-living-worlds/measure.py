import cv2, numpy as np, json
path="/home/hatch/workspace/_crazy-rari-study-20261113/fb-crazy-rari-h264.mp4"
cap=cv2.VideoCapture(path)
fps=cap.get(cv2.CAP_PROP_FPS); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print("fps",fps,"frames",n)
W,H=160,90
prev=None; rows=[]
fi=0
while True:
    ok,fr=cap.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(fr,(W,H)),cv2.COLOR_BGR2GRAY).astype(np.float32)
    if prev is not None:
        d=np.abs(g-prev)
        # edge = outer 10% band, center = middle 50%x50%
        edge=np.concatenate([d[:9,:].ravel(),d[-9:,:].ravel(),d[:,:16].ravel(),d[:,-16:].ravel()])
        cen=d[22:68,40:120]
        top=d[:27,:]   # ceiling/window band
        bot=d[63:,:]   # floor band
        rows.append([fi, float(d.mean()), float(edge.mean()), float(cen.mean()), float(top.mean()), float(bot.mean()), float((d>5).mean()*100)])
    prev=g; fi+=1
cap.release()
a=np.array(rows)
np.save("frames/diffs_edge_center.npy", a)
# per-second aggregation (24 fps)
out=[]
for s in range(0,98):
    sel=a[(a[:,0]>=s*24)&(a[:,0]<(s+1)*24)]
    if len(sel)==0: continue
    out.append(dict(sec=s, n=int(len(sel)), mean=float(sel[:,1].mean()), edge=float(sel[:,2].mean()), center=float(sel[:,3].mean()), top=float(sel[:,4].mean()), bot=float(sel[:,5].mean()), pct=float(sel[:,6].mean())))
with open("per_second.json","w") as f: json.dump(out,f,indent=1)
# summary stats
edge=np.array([o["edge"] for o in out]); cen=np.array([o["center"] for o in out]); mean=np.array([o["mean"] for o in out])
print("seconds edge>3:", int((edge>3).sum()), "/", len(edge))
print("seconds edge>1:", int((edge>1).sum()))
print("seconds center<1 (char ~still):", int((cen<1).sum()), [o["sec"] for o in out if o["center"]<1])
print("ambient-only seconds (center<1 AND edge>1):", int(((cen<1)&(edge>1)).sum()), [o["sec"] for o in out if o["center"]<1 and o["edge"]>1])
print("ambient-only strict (center<1 AND edge>3):", [o["sec"] for o in out if o["center"]<1 and o["edge"]>3])
print("truly frozen seconds (mean<0.6):", [o["sec"] for o in out if o["mean"]<0.6])
print("seconds center<2 AND edge>2:", [o["sec"] for o in out if o["center"]<2 and o["edge"]>2])
for o in out: print(o["sec"], f"mean={o['mean']:.2f} edge={o['edge']:.2f} cen={o['center']:.2f} top={o['top']:.2f} bot={o['bot']:.2f} pct={o['pct']:.1f}")
