import cv2, numpy as np
from align import load, align
_cache={}
def to_ref(f, ref=None):
    """warp frame f into frame-72 space"""
    if f in _cache: return _cache[f]
    ref=load(72) if ref is None else ref
    img=load(f)
    if f==72: _cache[f]=(img,np.eye(2,3,dtype=np.float32)); return _cache[f]
    cc,W=align(ref,img)
    w=cv2.warpAffine(img,W,(ref.shape[1],ref.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP)
    _cache[f]=(w,W); return _cache[f]
