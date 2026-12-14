import cv2,sys
def grid(im,x0,y0,x1,y1,S,out,step=5):
    t=cv2.resize(im[y0:y1,x0:x1],None,fx=S,fy=S,interpolation=cv2.INTER_NEAREST)
    for y in range(y0- y0%step,y1,step):
        if y<y0: continue
        c=(0,0,255) if y%10==0 else (0,160,0)
        cv2.line(t,(0,(y-y0)*S),(t.shape[1],(y-y0)*S),c,1)
        if y%10==0: cv2.putText(t,str(y),(2,(y-y0)*S+12),0,0.4,(0,255,255),1)
    for x in range(x0- x0%step,x1,step):
        if x<x0: continue
        c=(0,0,255) if x%10==0 else (0,160,0)
        cv2.line(t,((x-x0)*S,0),((x-x0)*S,t.shape[0]),c,1)
        if x%10==0: cv2.putText(t,str(x),((x-x0)*S+2,t.shape[0]-4),0,0.4,(0,255,255),1)
    cv2.imwrite(out,t)
if __name__=='__main__':
    im=cv2.imread(sys.argv[1]); x0,y0,x1,y1,S=map(int,sys.argv[2:7]); grid(im,x0,y0,x1,y1,S,sys.argv[7])
