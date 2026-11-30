"""v0.21.0 – pets: pozele 94-99 (8 cadre 4x2: 1-4 mers/zbor, 5-8 atac) + iconițe făcute din rama pozei 100 cu pet-ul din cadrul 1.
Rulat din src/:  python3 ../tools/art13.py ../art"""
import sys,io,base64,json,os
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage
D=sys.argv[1]
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art.py')
lines=open(T).read().split('\n')
def grab(name):
    i=next(k for k,l in enumerate(lines) if l.startswith('def '+name+'('))
    j=i+1
    while j<len(lines) and (lines[j]=='' or lines[j][0] in ' \t'): j+=1
    exec('\n'.join(lines[i:j]),globals())
for n in ['key','uri','frames']: grab(n)
A=json.load(open('art.json'))
def key_slime(path):
    # slime-ul e verde: cheie după distanța de culoarea fundalului, fără scoaterea verdelui
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.float32); bg=np.median(a[:8,:8].reshape(-1,3),axis=0)
    d=np.abs(a-bg).sum(axis=2); al=np.clip((d-22)/50,0,1)
    return np.dstack([a,al*255]).astype(np.uint8)
def sheet(k):
    H,W=k.shape[:2]; cw,ch=W//4,H//2
    cs=[k[r*ch:(r+1)*ch,c*cw:(c+1)*cw] for r in range(2) for c in range(4)]
    u=np.zeros(cs[0].shape[:2],bool)
    for c in cs: u|=c[...,3]>40
    lab,n=ndimage.label(ndimage.binary_dilation(u,iterations=6)); 
    if n>1:  # păstrează zona principală (scapă de puncte rătăcite)
        sz=ndimage.sum(u,lab,range(1,n+1)); u=u&(lab==1+int(np.argmax(sz)))|u&(sz.max()<0)
    ys=np.nonzero(u.any(axis=1))[0]; xs=np.nonzero(u.any(axis=0))[0]
    return [Image.fromarray(c[ys.min():ys.max()+1,xs.min():xs.max()+1]) for c in cs]
PETS=['pup','cat','owl','drake','slime','turtle']
first={}
for p in PETS:
    k=key_slime(D+'/pet_%s.png'%p) if p=='slime' else key(D+'/pet_%s.png'%p)
    fr=sheet(k); first[p]=fr[0]
    for i,f in enumerate(fr): A['pt_%s%d'%(p,i)]=uri(f,h=180)
    print(p,fr[0].size)
# iconițe: rama din poza 100, interior nou cu pet-ul
rings=frames(D+'/pet_icons.png',6,3)
COL={'pup':(40,120,220),'cat':(150,60,220),'owl':(70,160,230),'drake':(230,120,40),'slime':(90,200,70),'turtle':(60,140,210)}
for p,rf in zip(PETS,rings):
    im=Image.fromarray(rf['img']).convert('RGBA'); w,h=im.size; R=min(w,h)/2; cx,cy=w/2,h/2; ri=R*0.80
    bgc=Image.new('RGBA',(w,h),(0,0,0,0)); g=Image.new('RGBA',(w,h)); dr=ImageDraw.Draw(g)
    c=COL[p]
    for k in range(40,0,-1):
        t=k/40; rr=ri*t; col=tuple(int(10+(c[j]*0.55-10)*(1-t)) for j in range(3))+(255,)
        dr.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=col)
    pet=first[p]; s=min(ri*1.9/pet.width,ri*1.75/pet.height); pet=pet.resize((round(pet.width*s),round(pet.height*s)),Image.LANCZOS)
    g.alpha_composite(pet,(int(cx-pet.width/2),int(cy-pet.height/2+ri*0.05)))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).ellipse((cx-ri,cy-ri,cx+ri,cy+ri),fill=255)
    inner=Image.new('RGBA',(w,h),(0,0,0,0)); inner.paste(g,(0,0),m)
    # rama veche peste, dar fără interiorul ei
    ring=np.array(im); yy,xx=np.mgrid[0:h,0:w]; ring[((xx-cx)**2+(yy-cy)**2)<(ri-2)**2,3]=0
    inner.alpha_composite(Image.fromarray(ring)); A['pi_'+p]=uri(inner,h=160)
json.dump(A,open('art.json','w'))
S=['pi_'+p for p in PETS]+['pt_%s%d'%(p,i) for p in PETS for i in (0,2,5,6)]
sh=Image.new('RGB',(8*170,4*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('/tmp/contact13.png'); print(len(A))
