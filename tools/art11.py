"""v0.18.0 – pozele 75 (iconița Drone Core), 77-84 (HORNET/RAPTOR/PHANTOM/SENTINEL plutire + tras), 85 (efect EVOLVE).
Rulat din src/:  python3 ../tools/art11.py ../art"""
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
for n in ['key','uri','key_black','cells']: grab(n)
A=json.load(open('art.json'))
def sheet(fn):
    k=key(D+'/'+fn); H,W=k.shape[:2]; cw,ch=W//4,H//2
    cs=[k[r*ch:(r+1)*ch,c*cw:(c+1)*cw] for r in range(2) for c in range(4)]
    u=np.zeros(cs[0].shape[:2],bool)
    for c in cs: u|=c[...,3]>20
    ys=np.nonzero(u.any(axis=1))[0]; xs=np.nonzero(u.any(axis=0))[0]
    return [Image.fromarray(c[ys.min():ys.max()+1,xs.min():xs.max()+1]) for c in cs]
for i,nm in enumerate(['hornet','raptor','phantom','sentinel'],1):
    hv=sheet(nm+'_hover.png'); fi=sheet(nm+'_fire.png')
    # tras: aceeași scară ca plutirea (după lățimea din spate până la ochi ~ înălțimea casetei)
    s=hv[0].height/fi[0].height
    if abs(s-1)<0.06: s=1
    fi=[f.resize((round(f.width*s),round(f.height*s)),Image.LANCZOS) for f in fi]
    Wc=max(f.width for f in hv+fi); Hc=max(f.height for f in hv+fi)
    for pre,fs in (('d%d_'%i,hv),('df%d_'%i,fi)):
        for j,f in enumerate(fs):
            c=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); c.paste(f,(0,Hc-f.height) if False else (0,0)); A[pre+str(j)]=uri(c,h=170)
    print(nm,'scale',round(s,3),'canvas',Wc,Hc)
# 85 efect evolve
ex=cells(key_black(D+'/drone_evolve.png'),4,2,30)
w=max(f.shape[1] for f in ex); h=max(f.shape[0] for f in ex); w=h=max(w,h)
for j,f in enumerate(ex):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); im=Image.fromarray(f); c.paste(im,((w-im.width)//2,(h-im.height)//2)); A['ev%d'%j]=uri(c,h=300)
# 75 iconița Drone Core
k=key(D+'/core_icon.png'); m=k[...,3]>20; ys=np.nonzero(m.any(axis=1))[0]; xs=np.nonzero(m.any(axis=0))[0]
A['i_core']=uri(k[ys.min():ys.max()+1,xs.min():xs.max()+1],h=128)
json.dump(A,open('art.json','w'))
S=['d%d_%d'%(i,j) for i in range(1,5) for j in (0,4)]+['df%d_%d'%(i,j) for i in range(1,5) for j in (3,4)]+['ev%d'%j for j in range(8)]+['i_core']
sh=Image.new('RGB',(8*170,4*170),(60,50,100))
for n_,nm in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[nm].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((n_%8)*170+5,(n_//8)*170+5),t)
sh.save('/tmp/contact11.png'); print(len(A))
