"""v0.13.0 – planșele 31 (portret erou), 50 (scena portalului), 51 (explozia portalului), 52 (capsula), 53 (lumina de reveal).
Rulat din src/:  python3 ../tools/art7.py ../art"""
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
for n in ['key','uri','key_black','cells','grid']: grab(n)
A=json.load(open('art.json'))
def centered(frs,names,hout):
    w=max(f.shape[1] for f in frs); h=max(f.shape[0] for f in frs)
    for n,f in zip(names,frs):
        c=Image.new('RGBA',(w,h),(0,0,0,0)); im=Image.fromarray(f); c.paste(im,((w-im.width)//2,(h-im.height)//2)); A[n]=uri(c,h=hout)
k=key(D+'/hero_portrait.png'); m=k[...,3]>20; ys=np.nonzero(m.any(axis=1))[0]; xs=np.nonzero(m.any(axis=0))[0]
A['h_port']=uri(k[ys.min():ys.max()+1,xs.min():xs.max()+1],h=520)
A['sm_bg']=uri(Image.open(D+'/summon2.png').convert('RGB'),w=690,jpg=True)
centered(cells(key_black(D+'/portal_burst.png'),4,2,40),['sm_p%d'%i for i in range(8)],300)
grid(D+'/capsule.png',4,2,'sm_c',w=210)
kb=key_black(D+'/reveal.png')
def cut(band,xs,thr=40):  # coloane puse de mana: cadrele mari se ating
    out=[]
    for a,b in zip(xs[:-1],xs[1:]):
        c=band[:,a:b]; m=c[...,3]>thr; ys=np.nonzero(m.any(axis=1))[0]; xx=np.nonzero(m.any(axis=0))[0]
        out.append(c[max(0,ys.min()-3):ys.max()+4,max(0,xx.min()-3):xx.max()+4])
    return out
W=kb.shape[1]; rv=cut(kb[:350],[0,400,790,1330,W])+cut(kb[350:],[0,370,755,1345,W])
centered(rv[:4],['sm_r%d'%i for i in range(4)],230); centered(rv[4:],['sm_g%d'%i for i in range(4)],260)
json.dump(A,open('art.json','w'))
S=['h_port']+['sm_p%d'%i for i in range(8)]+['sm_c%d'%i for i in range(8)]+['sm_r%d'%i for i in range(4)]+['sm_g%d'%i for i in range(4)]
sh=Image.new('RGB',(9*170,3*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%9)*170+5,(i//9)*170+5),t)
sh.save('/tmp/contact9.png'); print(len(A))
