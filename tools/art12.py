"""v0.20.0 – pozele 86 (iconițe skill dronă), 87 Ion, 88 EMP, 89 Mines, 90 Nano, 91 Guardian, 92 Link.
Rulat din src/:  python3 ../tools/art12.py ../art"""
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
for n in ['key','uri','frames','key_black']: grab(n)
A=json.load(open('art.json'))
def gcut(k,cols,rows):
    H,W=k.shape[:2]; cw,ch=W//cols,H//rows
    return [k[r*ch:(r+1)*ch,c*cw:(c+1)*cw] for r in range(rows) for c in range(cols)]
def union(cs,pre,h,thr=12):
    u=np.zeros(cs[0].shape[:2],bool)
    for c in cs: u|=c[...,3]>thr
    ys=np.nonzero(u.any(axis=1))[0]; xs=np.nonzero(u.any(axis=0))[0]
    for i,c in enumerate(cs): A['%s%d'%(pre,i)]=uri(c[ys.min():ys.max()+1,xs.min():xs.max()+1],h=h)
    print(pre,xs.max()-xs.min(),ys.max()-ys.min())
# 86 iconițe
for nm,f in zip(['ion','emp','mines','nano','guard','link'],frames(D+'/dskill_icons.png',6,3)):
    A['sk_'+nm]=uri(f['img'],h=160)
cs=gcut(key_black(D+'/fx_ion.png'),4,2); union(cs[:4],'io_b',60); union(cs[4:],'io_s',150)
union(gcut(key_black(D+'/fx_emp.png'),4,2),'em',260)
cs=gcut(key_black(D+'/fx_mines.png'),4,2); union(cs[:4],'mn_b',90); union(cs[4:],'mn_x',200)
union(gcut(key_black(D+'/fx_nano.png'),4,2),'nr',280)
union(gcut(key_black(D+'/fx_guard.png'),4,2),'gf',280)
union(gcut(key_black(D+'/fx_link.png'),4,2),'lk',280)
json.dump(A,open('art.json','w'))
S=['sk_'+n for n in ['ion','emp','mines','nano','guard','link']]+['io_b0','io_b2','io_s0','io_s2']+['em%d'%i for i in (0,2,4,6)]+['mn_b0','mn_x0','mn_x2']+['nr%d'%i for i in (0,3,5,7)]+['gf%d'%i for i in (0,3,5,7)]+['lk%d'%i for i in (0,3,5,7)]
sh=Image.new('RGB',(8*170,4*170),(30,25,50))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('/tmp/contact12.png'); print(len(A))
