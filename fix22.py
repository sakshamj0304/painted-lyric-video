import cv2,numpy as np
from PIL import Image
a=np.array(Image.open('web/img/22.jpg').convert('RGB')); b=np.array(Image.open('web/img/22b.jpg').convert('RGB')); f=np.array(Image.open('web/img/22f.webp'))
H,W=a.shape[:2]
x0,x1,y0,y1=int(.445*W),int(.655*W),int(.06*H),int(.97*H)
w=x1-x0; src=a[y0:y1,int(.2*W):int(.2*W)+w][:,::-1].copy()
m=np.zeros(src.shape[:2],np.uint8); m[6:-6,6:-6]=255
bg=cv2.seamlessClone(src,b,m,((x0+x1)//2,(y0+y1)//2),cv2.NORMAL_CLONE)
Image.fromarray(bg).save('web/img/22b.jpg',quality=94)
al=f[...,3].astype(np.float32); sp=int(.665*W); al[:,:sp]=0
r=np.zeros((H,W),np.float32); r[y0+25:y1-25,x0+25:x1-25]=255; r=cv2.GaussianBlur(r,(0,0),14); r[:,sp:]=0
Image.fromarray(np.dstack([a,np.maximum(al,r).astype(np.uint8)])).save('web/img/22f.webp',quality=94)
