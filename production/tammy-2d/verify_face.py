import json, numpy as np
from PIL import Image
man=json.load(open('pieces/MANIFEST-pieces-v1.json'))
by={m['name']:m for m in man}
src=np.array(Image.open('/home/hatch/workspace/dream-girl/designs/tammy-basebody-sheet-v1.jpg').convert('RGB'))
# --- Face assembly: clean base + 6 features at sheet offsets ---
canvas=np.full((295,230,3), (221,207,206), np.uint8)
def paste(canvas, name, ox, oy):
    m=by[name]; img=np.array(Image.open(m['file']))
    x0,y0= m['sheet_box'][0]-ox, m['sheet_box'][1]-oy
    a=img[:,:,3:4]/255.0
    canvas[y0:y0+img.shape[0], x0:x0+img.shape[1]] = (canvas[y0:y0+img.shape[0], x0:x0+img.shape[1]]*(1-a)+img[:,:,:3]*a).astype(np.uint8)
paste(canvas,'tammy2d_head_base_front_clean_v1',267,804)
for f in ['tammy2d_feat_brow_R_front_v1','tammy2d_feat_brow_L_front_v1','tammy2d_feat_eye_R_front_v1','tammy2d_feat_eye_L_front_v1','tammy2d_feat_nose_front_v1','tammy2d_feat_mouth_front_v1']:
    paste(canvas,f,267,804)
orig=np.full((295,230,3),(221,207,206),np.uint8); orig[:,:214]=src[804:1099,267:481]
# difference in face region (exclude bg)
diff=np.abs(canvas.astype(int)-orig.astype(int)).sum(axis=2)
mask=(np.abs(orig.astype(int)-np.array([221,207,206])).sum(axis=2)>40)
print("face assembly mean abs diff (face px):", round(float(diff[mask].mean()),2), " max:", int(diff[mask].max()), " px>60:", int((diff[mask]>60).sum()))
side=np.concatenate([orig, np.full((295,10,3),255,np.uint8), canvas],axis=1)
Image.fromarray(side).save('/tmp/face_check.jpg',quality=92)
# --- clean base alone ---
base=np.full((295,230,3),(221,207,206),np.uint8)
paste(base,'tammy2d_head_base_front_clean_v1',267,804)
Image.fromarray(base).save('/tmp/base_clean.jpg',quality=92)
# --- Body assembly: paste 8 body pieces at sheet offsets, crop panel A ---
W,H=2048,1143
bc=np.full((H,W,3),(221,207,206),np.uint8)
for n in ['tammy2d_base_torso_front_v1','tammy2d_base_upperarm_R_front_v1','tammy2d_base_forearm_hand_R_front_v1','tammy2d_base_upperarm_L_front_v1','tammy2d_base_forearm_hand_L_front_v1','tammy2d_base_pelvis_bikini_front_v1','tammy2d_base_thigh_R_front_v1','tammy2d_base_thigh_shin_L_front_v1']:
    m=by[n]; img=np.array(Image.open(m['file']))
    x0,y0=m['sheet_box'][0],m['sheet_box'][1]
    a=img[:,:,3:4]/255.0
    bc[y0:y0+img.shape[0],x0:x0+img.shape[1]]=(bc[y0:y0+img.shape[0],x0:x0+img.shape[1]]*(1-a)+img[:,:,:3]*a).astype(np.uint8)
d=np.abs(bc.astype(int)-src.astype(int)).sum(axis=2)
reg=np.zeros((H,W),bool); reg[150:730,280:760]=True
print("body assembly mean abs diff (panel A region):", round(float(d[reg].mean()),2), " px>60:", int((d[reg]>60).sum()))
panel=np.concatenate([src[150:730,280:760], np.full((580,10,3),255,np.uint8), bc[150:730,280:760]],axis=1)
Image.fromarray(panel).save('/tmp/body_check.jpg',quality=92)
print("wrote /tmp/face_check.jpg /tmp/base_clean.jpg /tmp/body_check.jpg")
