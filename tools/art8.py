"""v0.13.1 – planșele 54, 55, 56: mers 8 cadre Scrap Bot Lv 2 / Lv 3 și Void Crawler Lv 2.
Rulat din src/:  python3 ../tools/art8.py ../art   (când vine 57: adaugă ('v3_','crawler3.png','crawler3_walk8.png'))"""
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
def pack(items,hout,mh):
    half=0;an={}
    for n,f,mo in items:
        ax=anchor(f,mo); an[n]=ax; w=f['img'].shape[1]; half=max(half,ax,w-ax)
    half=int(half+4); print(items[0][0],'canvas',2*half,mh)
    for n,f,mo in items:
        im=Image.fromarray(f['img'])
        if im.height>mh: im=im.crop((0,im.height-mh,im.width,im.height))
        c=Image.new('RGBA',(2*half,mh),(0,0,0,0)); c.paste(im,(int(round(half-an[n])),mh-im.height)); A[n]=uri(c,h=240)
hgt=lambda fr:max(f['img'].shape[0] for f in fr)
SETS=[('s2_','scrap2.png','scrap2_walk8.png'),('s3_','scrap3.png','scrap3_walk8.png'),('v2_','crawler2.png','crawler2_walk8.png')]
S=[]
for pre,fo,fn in SETS:
    o=frames(D+'/'+fo,8,4); fr=frames(D+'/'+fn,8,4)
    pack([('%swalk%d'%(pre,i),f,'head') for i,f in enumerate(fr)],240,round(hgt(o)*hgt(fr)/hgt(o[:4]))); S+=['%swalk%d'%(pre,i) for i in range(8)]
json.dump(A,open('art.json','w'))
sh=Image.new('RGB',(8*170,len(SETS)*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('/tmp/contact10.png'); print(len(A))
