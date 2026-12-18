"""DOUGA REDRAW: a new drawing of a character's hair on every frame (Grease-Pencil-style vector redraw).

How each drawing is made (method of record, docs/production/DOUGA-METHOD.md):
  1. Read that frame of the character layer (the locked puppet art; the face is never touched).
  2. Find the hair (blue hue + strand highlights + hair outline; skin excluded).
  3. Trace it into vector shapes: the hair silhouette, eight colour-level regions (fixed palette from
     frame 1, so colours never flicker), and the dark line art, each as smooth closed curves.
  4. Re-pose the curve points on the tween curve for that frame: follow-through sway that grows
     toward the tips and lags the root, plus the breath lift; hair touching the body stays pinned.
  5. Draw the shapes fresh at 4x and scale down: clean solid fills and lines, never a blend of two
     frames, never a warp of the old pixels (tweening, not interpolation).
  6. Put the new hair behind the body and face (the old hair pixels are removed from the base).
No AI touches the drawing. Settings live in the cut's douga.json.

Usage: douga_redraw.py DOUGA_JSON            (writes every frame listed in it)
       douga_redraw.py DOUGA_JSON 1,10,20    (only those frames)"""
import cv2, numpy as np, os, sys, json
SS = 4

def hair_mask(im):
    bgr=im[...,:3]; a=im[...,3]
    hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV_FULL).astype(int)
    H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
    blue=((H>140)&(H<200)&(S>60)&(a>20)).astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(blue); b2=np.zeros_like(blue)
    for i in range(1,n):
        if st[i,4]>150: b2[lab==i]=255
    m=cv2.morphologyEx(b2,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
    skin=(H<30)&(S>70)&(V>60)
    near=cv2.dilate(b2,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))>0
    bgn=cv2.dilate((a<20).astype(np.uint8),np.ones((9,9),np.uint8))>0
    light=(S<110)&(V>140)&near&~skin&(a>0)
    dark=(V<90)&(cv2.dilate(m,np.ones((7,7),np.uint8))>0)&bgn
    keep=(m>0)|light|dark
    keep&=~skin; keep&=(a>8)
    keep=keep.astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(keep); out=np.zeros_like(keep)
    for i in range(1,n):
        if st[i,4]>400: out[lab==i]=255
    return out

def smooth(p,w=3):
    if len(p)<2*w+1: return p
    k=np.ones(2*w+1)/(2*w+1); q=np.concatenate([p[-w:],p,p[:w]])
    return np.stack([np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')],1)

SRC=OUT=None; Y0=330; Y1=None; XC=905; AMP=[10.0,8.0]; PERIOD=38.0
class Redraw:
    """Fixed palette and geometry from the palette frame, so every drawing uses the same colours."""
    def __init__(self, im1):
        global Y1
        m1 = hair_mask(im1); hsv1 = cv2.cvtColor(im1[..., :3], cv2.COLOR_BGR2HSV_FULL)
        fill1 = (m1 > 0) & (hsv1[..., 2] >= 75)
        lab1 = cv2.cvtColor(im1[..., :3], cv2.COLOR_BGR2Lab)[fill1].astype(np.float32)
        cv2.setRNGSeed(1)
        crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.3)
        _, _, self.cent = cv2.kmeans(lab1, LEVELS, None, crit, 4, cv2.KMEANS_PP_CENTERS)
        self.pal = cv2.cvtColor(self.cent[None].astype(np.uint8), cv2.COLOR_Lab2BGR)[0]
        self.line = np.median(im1[..., :3][(m1 > 0) & (hsv1[..., 2] < 75)], axis=0)
        Y1 = int(np.nonzero(m1)[0].max())

    def field(self, im, mask, t, side_phase=(0.0, 1.7)):
        """The tween curve for frame t: follow-through sway (tips lag the root) + breath lift.
        Hair touching the body is pinned, so nothing behind it is ever uncovered."""
        a = im[..., 3]
        body = ((a > 40) & (mask == 0)).astype(np.uint8)
        dist = cv2.distanceTransform((1 - body).astype(np.uint8), cv2.DIST_L2, 5)
        pin = np.clip((dist - 2) / 22.0, 0, 1)
        h, w = mask.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        s = np.clip((yy - Y0) / (Y1 - Y0), 0, 1); left = xx < XC
        ph = np.where(left, side_phase[0], side_phase[1]); T = PERIOD
        sway = np.sin(2 * np.pi * t / T + ph - 0.9 * s) + 0.25 * np.sin(2 * np.pi * t / (T * 0.53) + ph * 1.3 - 1.4 * s)
        dx = np.where(left, AMP[0], AMP[1]) * (s ** 1.6) * pin * sway
        dy = -2.0 * s * pin * np.sin(2 * np.pi * t / 48.0 - 0.6 * s) - 0.25 * np.abs(dx)
        return cv2.GaussianBlur(dx, (0, 0), 6), cv2.GaussianBlur(dy, (0, 0), 6)

    def render_hair(self, im, t):
        m = hair_mask(im); hsv = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV_FULL)
        line = ((hsv[..., 2] < 75) & (m > 0)).astype(np.uint8) * 255
        fm = (m > 0) & (line == 0)
        labf = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2Lab).astype(np.float32)
        lbl = np.argmin(((labf[..., None, :] - self.cent[None, None]) ** 2).sum(-1), -1); lbl[~fm] = -1
        dx, dy = self.field(im, m, t)
        ys, xs = np.nonzero(m)
        x0 = max(xs.min() - 40, 0); y0 = max(ys.min() - 40, 0); x1 = min(xs.max() + 40, im.shape[1]); y1 = min(ys.max() + 40, im.shape[0])
        W = x1 - x0; H = y1 - y0
        can = np.zeros((H * SS, W * SS, 3), np.uint8); al = np.zeros((H * SS, W * SS), np.uint8)
        def tr(p, w):
            q = smooth(p, w)
            xi = np.clip(q[:, 0].astype(int), 0, im.shape[1] - 1); yi = np.clip(q[:, 1].astype(int), 0, im.shape[0] - 1)
            q = q + np.stack([dx[yi, xi], dy[yi, xi]], 1)
            return np.round((q - [x0, y0]) * SS).astype(np.int32)
        col = lambda c: tuple(int(v) for v in c)
        sil = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]
        counts = np.bincount(lbl[lbl >= 0], minlength=len(self.pal)); order = np.argsort(-counts)
        pp = [tr(c[:, 0, :].astype(np.float32), 3) for c in sil if len(c) > 8]
        cv2.fillPoly(can, pp, col(self.pal[order[0]]), cv2.LINE_AA); cv2.fillPoly(al, pp, 255, cv2.LINE_AA)
        for k in order[1:]:
            cs = cv2.findContours((lbl == k).astype(np.uint8) * 255, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]
            pp = [tr(c[:, 0, :].astype(np.float32), 2) for c in cs if len(c) >= 4]
            if pp: cv2.fillPoly(can, pp, col(self.pal[k]), cv2.LINE_AA)
        cs = cv2.findContours(line, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]
        pp = [tr(c[:, 0, :].astype(np.float32), 1) for c in cs if len(c) >= 3]
        if pp: cv2.fillPoly(can, pp, col(self.line), cv2.LINE_AA)
        can = cv2.resize(can, (W, H), interpolation=cv2.INTER_AREA); al = cv2.resize(al, (W, H), interpolation=cv2.INTER_AREA)
        full = np.zeros(im.shape, np.uint8); full[y0:y1, x0:x1, :3] = can; full[y0:y1, x0:x1, 3] = al
        return full, m

def over(top, bot):
    ta = top[..., 3:4] / 255.; ba = bot[..., 3:4] / 255.; oa = ta + ba * (1 - ta)
    oc = (top[..., :3] * ta + bot[..., :3] * ba * (1 - ta)) / np.maximum(oa, 1e-6)
    return np.dstack([oc, oa * 255]).clip(0, 255).astype(np.uint8)

LEVELS = 12

def main():
    cfgp = sys.argv[1]; C = json.load(open(cfgp)); here = os.path.dirname(os.path.abspath(cfgp))
    global SRC, OUT, Y0, Y1, XC, AMP, PERIOD, LEVELS
    SRC = os.path.join(here, C['source_dir']); OUT = os.path.join(here, C['out_dir']); os.makedirs(OUT, exist_ok=True)
    pat = C.get('pattern', 'char_character_%04d.png')
    def ld(f): return cv2.imread(os.path.join(SRC, pat % f), cv2.IMREAD_UNCHANGED)
    Y0, XC = C['shoulder_y'], C['face_center_x']; AMP = C.get('amp', [10.0, 8.0]); PERIOD = C.get('period', 38.0)
    LEVELS = C.get('levels', 12); KEEP = C.get('keep_above_y'); FE = C.get('keep_feather', 24)
    R = Redraw(ld(C.get('palette_frame', 1)))
    frames = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(C['first'], C['last'] + 1)
    for f in frames:
        im = ld(f); hair, m = R.render_hair(im, f - 1)
        base = im.copy(); base[..., 3] = np.where(m > 0, 0, base[..., 3])
        out = over(base, hair)
        if KEEP is not None:
            # Above the keep line the hair does not move (it is pinned at the head), so the locked painted art
            # is kept exactly there: crown, bangs and the hair beside her face keep every painted strand.
            # The fresh drawing takes over below, through a short soft seam (one frame, not frame to frame).
            yy = np.arange(im.shape[0], dtype=np.float32)[:, None, None]
            w = np.clip((yy - (KEEP - FE)) / (2.0 * FE), 0, 1)
            a0 = im[..., 3:4] / 255.; a1 = out[..., 3:4] / 255.; aa = a0 * (1 - w) + a1 * w
            cc = (im[..., :3] * a0 * (1 - w) + out[..., :3] * a1 * w) / np.maximum(aa, 1e-6)
            out = np.dstack([cc, aa * 255]).clip(0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(OUT, pat % f), out); print('drew', f, flush=True)

if __name__ == '__main__':
    main()
