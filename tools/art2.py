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
for n in ['key','uri','frames','anchor','key_outer','key_black','cells']: grab(n)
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
en=['walk0','walk1','walk2','walk3','atk0','atk1','hurt','down']
for pre,fn in (('s2_','scrap2.png'),('s3_','scrap3.png'),('v2_','crawler2.png'),('v3_','crawler3.png')):
    fr=frames(D+'/'+fn,8,4)
    pack([(pre+n,f,mo) for n,f,mo in zip(en,fr,['head']*4+['feet','feet','feet','box'])],240)
fr=frames(D+'/hero2.png',8,3)
pack([('h_idle%d'%i,f,'feet') for i,f in enumerate(fr[:4])],300,426)
pack([('h_def%d'%i,f,mo) for i,(f,mo) in enumerate(zip(fr[4:],['feet','feet','box','box']))],300,426)
lz=cells(key_black(D+'/lasers.png'),4,2)
for n,f in zip(['lz_c0','lz_c1','lz_ci','lz_co','lz_r0','lz_r1','lz_ri','lz_ro'],lz): A[n]=uri(f,h=min(f.shape[0],140)); print(n,f.shape)
k=key_outer(D+'/rframes.png'); m=k[...,3]>128; lab,n=ndimage.label(m); sl=ndimage.find_objects(lab)
area=ndimage.sum(m,lab,range(1,n+1)); order=sorted(np.argsort(-area)[:6],key=lambda i:(0 if sl[i][0].start<400 else 1,sl[i][1].start))
for r,i in enumerate(order):
    s=sl[i]; f=k[s].copy(); f[...,3]=np.where(lab[s]==i+1,f[...,3],0); A['u_r%d'%r]=uri(f,w=190)
ids=['helmet','armor','boots','core','blaster','gloves','visor','chip']
HUE=[None,100,None,200,27,250]
SRC={0:'gear.png',1:'gear.png',2:'gear2.png',3:'gear2.png',4:'gear3.png',5:'gear3.png'}
cache={}
for r in range(6):
    if SRC[r] not in cache: cache[SRC[r]]=cells(key(D+'/'+SRC[r]),4,2,128)
    for sid,f in zip(ids,cache[SRC[r]]):
        im=Image.fromarray(f); al=im.getchannel('A'); hsv=np.asarray(im.convert('RGB').convert('HSV')).astype(np.float32)
        h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]; blue=(h>110)&(h<190)&(s>50); o=hsv.copy()
        if r==0: o[...,1]=np.where(blue,s*0.12,s)
        elif HUE[r] is not None:
            o[...,0]=np.where(blue,HUE[r],h)
            if r==4: o[...,2]=np.where(blue,np.clip(v*1.25+20,0,255),v)
        out=Image.fromarray(o.astype(np.uint8),'HSV').convert('RGB'); out.putalpha(al); A['g_%s_%d'%(sid,r)]=uri(out,h=112)
json.dump(A,open('art.json','w'))
S=['s2_walk0','s2_atk1','s2_down','s3_walk0','s3_atk1','s3_down','v2_walk0','v2_atk1','v2_down','v3_walk0','v3_atk1','v3_down']+['h_idle%d'%i for i in range(4)]+['h_def%d'%i for i in range(4)]+['lz_c0','lz_c1','lz_ci','lz_co','lz_r1','lz_ri']+['u_r%d'%i for i in range(6)]+['g_%s_%d'%(s,r) for r in (1,3,5) for s in ('helmet','blaster','core','chip')]
sh=Image.new('RGB',(8*170,6*170),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((160,160)); sh.paste(t,((i%8)*170+5,(i//8)*170+5),t)
sh.save('contact4.png'); print(len(A))
