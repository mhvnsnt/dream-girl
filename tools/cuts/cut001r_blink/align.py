import cv2, numpy as np, sys
import os
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
D=os.path.join(REPO,'episodes/ep01/cut001r-proof/comp_frames/comp_%04d.png')  # v3 comp frames (source)
def load(f): return cv2.imread(D%f, cv2.IMREAD_COLOR)
# face region minus eyes, in full-frame coords: use brow/nose/mouth/cross area mask
def face_mask(shape):
    m=np.zeros(shape[:2],np.uint8)
    cv2.rectangle(m,(740,20),(1100,330),255,-1)   # face area
    cv2.rectangle(m,(820,95),(1040,160),0,-1)     # exclude eyes band
    return m
def align(ref, img):
    g1=cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    g2=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    W=np.eye(2,3,dtype=np.float32)
    crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6)
    cc,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,crit,face_mask(ref.shape),5)
    return cc,W  # maps ref coords -> img coords (img(x') where x'=W*x)
if __name__=='__main__':
    ref=load(72)
    for f in [int(a) for a in sys.argv[1:]]:
        cc,W=align(ref,load(f)); print(f,round(cc,4),np.round(W,4).tolist())
