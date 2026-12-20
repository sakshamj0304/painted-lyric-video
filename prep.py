import cv2,numpy as np
from PIL import Image
from rembg import new_session,remove
s=new_session('isnet-general-use')
CUT=[1,2,3,5,6,7,8,12,13,15,16,17,18,20,21,22,23]
sh=[]
for n in range(1,25):
    im=Image.open(f'raw/raw_{24-n:02d}.png').convert('RGB'); im.save(f'../images/{n:02d}.png',compress_level=3)
    im=im.resize((2240,1260),Image.LANCZOS); a=np.array(im)
    if n in CUT:
        m=np.array(remove(im,session=s,only_mask=True)).astype(np.float32)/255
        core=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13)));c,l,st,_=cv2.connectedComponentsWithStats(core);core=np.isin(l,[i for i in range(1,c) if st[i,4]>1500]).astype(np.uint8);m=np.where(core>0,1,np.clip((m-.1)/.5,0,1)*(cv2.dilate(core,np.ones((9,9)))>0)).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.8)
        hard=cv2.dilate((m>.05).astype(np.uint8)*255,np.ones((17,17)))
        q=cv2.resize(a,(560,315),interpolation=cv2.INTER_AREA); hq=cv2.resize(hard,(560,315),interpolation=cv2.INTER_NEAREST)
        f=cv2.resize(cv2.inpaint(q,hq,9,cv2.INPAINT_TELEA),(2240,1260),interpolation=cv2.INTER_CUBIC)
        k=cv2.GaussianBlur(hard,(0,0),5)[...,None]/255.
        bg=(a*(1-k)+f*k).astype(np.uint8)
        Image.fromarray(bg).save(f'web/img/{n:02d}b.jpg',quality=94)
        Image.fromarray(np.dstack([a,(m*255).astype(np.uint8)])).save(f'web/img/{n:02d}f.webp',quality=94)
        g=(a*m[...,None]+np.array([255,0,255])*(1-m[...,None])).astype(np.uint8)
        sh.append((n,cv2.resize(g,(384,216)))); print(n,round(float(m.mean()),3))
    im.save(f'web/img/{n:02d}.jpg',quality=94)
S=np.zeros((216*4,384*5,3),np.uint8)
for i,(n,g) in enumerate(sh):
    cv2.putText(g,str(n),(5,20),0,.7,(0,255,255),2); S[i//5*216:i//5*216+216,i%5*384:i%5*384+384]=g
Image.fromarray(S).save('cuts.jpg')
