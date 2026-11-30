"""v0.12.0 – planșele 33 (erou tras 8), 43/44 (mers 8 cadre), 45 (ladă 8), 46 (explozie 8), 40-42 (Titan MK-1/2/3).
Rulat din src/:  python3 ../tools/art6.py ../art"""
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
for n in ['key','uri','frames','anchor','key_black','cells','grid']: grab(n)
A=json.load(open('art.json'))
def pack(items,hout,mh=None):
    half=0;m=0;an={}
    for n,f,mo in items:
        ax=anchor(f,mo); an[n]=ax; w=f['img'].shape[1]; half=max(half,ax,w-ax); m=max(m,f['img'].shape[0])
    half=int(half+4); mh=mh or m; print(items[0][0],'canvas',2*half,m,mh)
    for n,f,mo in items:
        im=Image.fromarray(f['img'])
        if im.height>mh: im=im.crop((0,im.height-mh,im.width,im.height))
        c=Image.new('RGBA',(2*half,mh),(0,0,0,0)); c.paste(im,(int(round(half-an[n])),mh-im.height)); A[n]=uri(c,h=hout)
hgt=lambda fr:max(f['img'].shape[0] for f in fr)
# 33 erou tras: aceeasi scara ca vechile cadre (canvas 426 px la inaltimea veche)
old=hgt(frames(D+'/atk.png',8,3)[:4]); fr=frames(D+'/atk8.png',8,3); new=hgt(fr)
pack([('h_atk%d'%i,f,'feet') for i,f in enumerate(fr)],300,round(426*new/old))
# 43/44 mers 8 cadre: canvasul pastreaza proportia planșei vechi (mers + atac + hurt + down)
for pre,fo,fn in (('s_','scrap.png','scrap_walk8.png'),('v_','crawler.png','crawler_walk8.png')):
    o=frames(D+'/'+fo,8,4); fr=frames(D+'/'+fn,8,4)
    pack([('%swalk%d'%(pre,i),f,'head') for i,f in enumerate(fr)],240,round(hgt(o)*hgt(fr)/hgt(o[:4])))
# 45 lada 8 cadre
grid(D+'/crate8.png',4,2,'c_',w=300)
# 46 explozie 8 cadre
ex=cells(key_black(D+'/ex8.png'),4,2,40)
w=max(f.shape[1] for f in ex); h=max(f.shape[0] for f in ex)
for i,f in enumerate(ex):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); im=Image.fromarray(f); c.paste(im,((w-im.width)//2,h-im.height)); A['ex%d'%i]=uri(c,h=260)
# 40-42 Titan MK-1/2/3
for t in (1,2,3):
    fr=frames(D+'/titan%d.png'%t,8,6)
    pack([('mb%d_%d'%(t,i),f,'feet' if i<7 else 'box') for i,f in enumerate(fr)],360)
json.dump(A,open('art.json','w'))
S=['h_atk%d'%i for i in range(8)]+['s_walk%d'%i for i in range(8)]+['v_walk%d'%i for i in range(8)]+['c_%d'%i for i in range(8)]+['ex%d'%i for i in range(8)]+['mb%d_%d'%(t,i) for t in (1,2,3) for i in range(8)]
sh=Image.new('RGB',(8*170,8*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('/tmp/contact8.png'); print(len(A))
