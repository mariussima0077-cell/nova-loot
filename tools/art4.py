import sys,io,base64,json
import numpy as np
from PIL import Image
from scipy import ndimage
D=sys.argv[1]
lines=open('art.py').read().split('\n')
def grab(name):
    i=next(k for k,l in enumerate(lines) if l.startswith('def '+name+'('))
    j=i+1
    while j<len(lines) and (lines[j]=='' or lines[j][0] in ' \t'): j+=1
    exec('\n'.join(lines[i:j]),globals())
for n in ['key','uri','frames','anchor']: grab(n)
A=json.load(open('art.json'))
old=max(f['img'].shape[0] for f in frames(D+'/walk.png',8,3))
fr=frames(D+'/run12.png',12,3); new=max(f['img'].shape[0] for f in fr)
mh=round(426*new/old); print('run heights',old,new,'canvas',mh)
half=0;an=[]
for f in fr:
    ax=anchor(f,'head'); an.append(ax); half=max(half,ax,f['img'].shape[1]-ax)
half=int(half+4)
for i,(f,ax) in enumerate(zip(fr,an)):
    im=Image.fromarray(f['img']); c=Image.new('RGBA',(2*half,mh),(0,0,0,0)); c.paste(im,(int(round(half-ax)),mh-im.height)); A['h_walk%d'%i]=uri(c,h=300)
cells=[]
for fn in ('drone_hover.png','drone_fire.png'):
    k=key(D+'/'+fn); H,W=k.shape[:2]; cw,ch=W//4,H//2
    for r in range(2):
        for c in range(4): cells.append(k[r*ch:(r+1)*ch,c*cw:(c+1)*cw])
u=np.zeros(cells[0].shape[:2],bool)
for c in cells: u|=c[...,3]>20
ys=np.nonzero(u.any(axis=1))[0]; xs=np.nonzero(u.any(axis=0))[0]
for i,c in enumerate(cells): A[('d_%d'%i) if i<8 else ('df_%d'%(i-8))]=uri(c[ys.min():ys.max()+1,xs.min():xs.max()+1],h=150)
print('drone box',xs.max()-xs.min(),ys.max()-ys.min())
json.dump(A,open('art.json','w'))
S=['h_walk%d'%i for i in range(12)]+['d_%d'%i for i in range(8)]+['df_%d'%i for i in range(8)]
sh=Image.new('RGB',(8*170,4*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('contact6.png'); print(len(A))
