import cv2,numpy as np
def label_poly(img_rgb, rect):
    x0,y0,x1,y1=rect; sub=img_rgb[y0:y1,x0:x1]; hsv=cv2.cvtColor(sub,cv2.COLOR_RGB2HSV)
    cream=((hsv[...,0]>8)&(hsv[...,0]<35)&(hsv[...,1]<140)&(hsv[...,2]>170)).astype(np.uint8)*255
    cream=cv2.morphologyEx(cream,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(cream); i=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
    comp=(lab==i).astype(np.uint8)*255
    cnts,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    hull=cv2.convexHull(max(cnts,key=cv2.contourArea)).reshape(-1,2)+[x0,y0]
    # grow a few px to include the gold/red rim
    c=hull.mean(0); hull=c+(hull-c)*1.04
    return np.int32(hull)
