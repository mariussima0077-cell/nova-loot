"""v0.17.1 – planșele 72/73/74: Titan MK-1/2/3 mers 8 cadre → mb1_w0..7, mb2_w*, mb3_w*.
Cadrele de mers sunt scalate la înălțimea corpului din idle și puse pe un canvas de aceeași înălțime ca mb*_0,
ca să se deseneze cu aceeași mărime (205*U). Rulat din src/:  python3 ../tools/art10.py ../art"""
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
for n in ['key','uri','frames','anchor']: grab(n)
A=json.load(open('art.json'))
hgt=lambda fr:max(f['img'].shape[0] for f in fr)
for t in (1,2,3):
    idle=frames(D+'/titan%d.png'%t,8,6); m_idle=hgt(idle); body=hgt(idle[:4])
    wk=frames(D+'/titan%d_walk8.png'%t,8,3); r=body/hgt(wk)
    ims=[];half=0
    for f in wk:
        im=Image.fromarray(f['img']); im=im.resize((max(1,round(im.width*r)),max(1,round(im.height*r))),Image.LANCZOS)
        ax=anchor(f,'feet')*r; ims.append((im,ax)); half=max(half,ax,im.width-ax)
    half=int(half+4)
    for i,(im,ax) in enumerate(ims):
        c=Image.new('RGBA',(2*half,m_idle),(0,0,0,0)); c.paste(im,(int(round(half-ax)),m_idle-im.height)); A['mb%d_w%d'%(t,i)]=uri(c,h=360)
    print('titan',t,'scale',round(r,3),'canvas',2*half,m_idle)
json.dump(A,open('art.json','w'))
S=['mb%d_%s'%(t,k) for t in (1,2,3) for k in ['0']+['w%d'%i for i in range(8)]]
sh=Image.new('RGB',(9*170,3*170),(60,50,100))
for i,n in enumerate(S):
    tt=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); tt.thumbnail((160,160)); sh.paste(tt,((i%9)*170+5,(i//9)*170+5),tt)
sh.save('/tmp/contact10.png'); print(len(A))
