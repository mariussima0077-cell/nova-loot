"""v0.22.2 – pozele 102-107: idle 8 cadre pentru pets → pt_<id>_i0..7, la aceeași scară și pe același canvas ca planșa de mers.
Rulat din src/:  python3 ../tools/art15.py ../art"""
import sys,io,base64,json,os
import numpy as np
from PIL import Image
from scipy import ndimage
D=sys.argv[1]
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art.py')
lines=open(T).read().split('\n')
def grab(name):
    i=next(k for k,l in enumerate(lines) if l.startswith('def '+name+'('))
    j=i+1
    while j<len(lines) and (lines[j]=='' or lines[j][0] in ' \t'): j+=1
    exec('\n'.join(lines[i:j]),globals())
for n in ['key','uri']: grab(n)
A=json.load(open('art.json'))
def key_slime(path):
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.float32); bg=np.median(a[:8,:8].reshape(-1,3),axis=0)
    d=np.abs(a-bg).sum(axis=2); al=np.clip((d-22)/50,0,1)
    return np.dstack([a,al*255]).astype(np.uint8)
def cells(k):
    H,W=k.shape[:2]; cw,ch=W//4,H//2
    return [k[r*ch:(r+1)*ch,c*cw:(c+1)*cw] for r in range(2) for c in range(4)]
def box(cs):
    u=np.zeros(cs[0].shape[:2],bool)
    for c in cs: u|=c[...,3]>40
    ys=np.nonzero(u.any(axis=1))[0]; xs=np.nonzero(u.any(axis=0))[0]; return ys.min(),ys.max()+1,xs.min(),xs.max()+1
def hgt(c):
    m=c[...,3]>40; ys=np.nonzero(m.any(axis=1))[0]; return ys.max()-ys.min()
for p in ['pup','cat','owl','drake','slime','turtle']:
    kf=key_slime if p=='slime' else key
    wc=cells(kf(D+'/pet_%s.png'%p)); ic=cells(kf(D+'/pet_%s_idle.png'%p))
    y0,y1,x0,x1=box(wc); Hw,Ww=y1-y0,x1-x0
    # scara: înălțimea corpului din idle = înălțimea cadrului 1 de atac (stă pe loc) din planșa de mers
    ref=np.median([hgt(c) for c in wc[4:5]+wc[7:8]]); s=ref/np.median([hgt(c) for c in ic])
    b0,b1,a0,a1=box(ic)
    for i,c in enumerate(ic):
        im=Image.fromarray(c[b0:b1,a0:a1]); im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
        cv=Image.new('RGBA',(max(Ww,im.width),Hw),(0,0,0,0))
        # jos pe aceeași linie de pământ; centrat ca planșa de mers
        cv.paste(im,((cv.width-im.width)//2,Hw-im.height-(0 if p!='owl' else (Hw-im.height)//2)),im)
        A['pt_%s_i%d'%(p,i)]=uri(cv,h=180)
    print(p,'scale',round(s,3))
json.dump(A,open('art.json','w'))
S=[]
for p in ['pup','cat','owl','drake','slime','turtle']: S+=['pt_%s0'%p,'pt_%s_i0'%p,'pt_%s_i3'%p]
sh=Image.new('RGB',(6*200,3*200),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); sh.paste(t.resize((t.width*190//t.height,190)) if t.width*190//t.height<=200 else t.resize((200,t.height*200//t.width)),((i%6)*200,(i//6)*200),t.resize((t.width*190//t.height,190)) if t.width*190//t.height<=200 else t.resize((200,t.height*200//t.width)))
sh.save('/tmp/contact15.png'); print(len(A))
