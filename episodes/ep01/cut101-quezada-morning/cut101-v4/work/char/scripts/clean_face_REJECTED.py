# Remove the drawn locks that cross the face in the official head study (those locks are now real 3D dreads);
# inpaints only narrow corridors along each lock. Originals kept in tex_orig/.
import cv2, numpy as np, sys
S=[[(690,340),(695,600),(700,800),(706,960)],
   [(820,340),(815,600),(820,905)],
   [(1080,390),(1085,650),(1090,800),(1086,940)],
   [(1226,340),(1230,700),(1240,1115)]]
for st in ('open','half','closed'):
    im=cv2.imread(f'/workspace/cut101v4/tex_orig/face_{st}.png',cv2.IMREAD_UNCHANGED)
    rgb=im[:,:,:3].copy()
    m=np.zeros(rgb.shape[:2],np.uint8)
    for pl in S: cv2.polylines(m,[np.array(pl,np.int32)],False,255,thickness=58)
    cv2.circle(m,(806,585),44,255,-1)
    # only take the dark pixels inside the corridor (+ grow) so the skin/eye whites around are kept
    g=cv2.cvtColor(rgb,cv2.COLOR_BGR2GRAY)
    dark=((g<150)&(m>0)).astype(np.uint8)*255
    dark=cv2.dilate(dark,np.ones((9,9),np.uint8))
    dark&=m
    out=cv2.inpaint(rgb,dark,9,cv2.INPAINT_NS)
    if im.shape[2]==4: out=np.dstack([out,im[:,:,3]])
    cv2.imwrite(f'/workspace/cut101v4/tex/face_{st}.png',out)
    print(st, (dark>0).sum())
