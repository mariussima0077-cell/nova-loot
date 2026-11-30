"""v0.16.0 – planșele 64-71: Warden MK-1/2/3 (8 cadre), fundal Sector 2 / 3, Plasma Nova 8, Overdrive 8, erou idle 8.
Rulat din src/:  python3 ../tools/art9.py ../art"""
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
for n in ['key','uri','frames','anchor','key_black','cells']: grab(n)
A=json.load(open('art.json'))
def pack(items,hout,mh):
    half=0;an={}
    for n,f,mo in items:
        ax=anchor(f,mo); an[n]=ax; w=f['img'].shape[1]; half=max(half,ax,w-ax)
    half=int(half+4); print(items[0][0],'canvas',2*half,mh)
    for n,f,mo in items:
        im=Image.fromarray(f['img'])
        if im.height>mh: im=im.crop((0,im.height-mh,im.width,im.height))
        c=Image.new('RGBA',(2*half,mh),(0,0,0,0)); c.paste(im,(int(round(half-an[n])),mh-im.height)); A[n]=uri(c,h=hout)
hgt=lambda fr:max(f['img'].shape[0] for f in fr)
def canvas(frs,names,hout,bottom):
    w=max(f.shape[1] for f in frs); h=max(f.shape[0] for f in frs)
    for n,f in zip(names,frs):
        c=Image.new('RGBA',(w,h),(0,0,0,0)); im=Image.fromarray(f); c.paste(im,((w-im.width)//2,(h-im.height) if bottom else (h-im.height)//2)); A[n]=uri(c,h=hout)
S=[]
# 64-66 Warden: canvas = cel mai inalt cadru 0..6 (cadrul 7 "destroyed" se taie sus daca are fum)
for pre,fn in (('b_','boss1.png'),('b2_','boss2.png'),('b3_','boss3.png')):
    fr=frames(D+'/'+fn,8,12); pack([(pre+str(i),f,'head' if i<7 else 'box') for i,f in enumerate(fr)],340,hgt(fr[:7])); S+=[pre+str(i) for i in range(8)]
# 71 erou idle 8 (aceeasi scara ca idle-ul vechi: canvas 426 la inaltimea veche)
old=hgt(frames(D+'/hero2.png',8,3)[:4]); fr=frames(D+'/idle8.png',8,3)
pack([('h_idle%d'%i,f,'feet') for i,f in enumerate(fr)],300,round(426*hgt(fr)/old)); S+=['h_idle%d'%i for i in range(8)]
# 69 / 70 efecte
canvas(cells(key_black(D+'/nova8.png'),4,2,40),['nv%d'%i for i in range(8)],320,False); S+=['nv%d'%i for i in range(8)]
canvas(cells(key_black(D+'/od8.png'),4,2,40),['od%d'%i for i in range(8)],300,True); S+=['od%d'%i for i in range(8)]
# 67 / 68 fundaluri: aceeasi impartire cer / podea ca bg.png (548/768)
for k in (2,3):
    bg=Image.open(D+'/bg%d.png'%k).convert('RGB'); bg=bg.resize((1152,round(bg.height*1152/bg.width)),Image.LANCZOS); y=round(bg.height*548/768)
    A['bg%d_far'%k]=uri(bg.crop((0,0,1152,y)),jpg=True); A['bg%d_near'%k]=uri(bg.crop((0,y,1152,bg.height)),jpg=True); print('bg',k,bg.size,y)
json.dump(A,open('art.json','w'))
sh=Image.new('RGB',(8*170,6*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('/tmp/contact11.png'); print(len(A))
