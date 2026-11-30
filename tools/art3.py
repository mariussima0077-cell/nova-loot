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
for n in ['uri','key_outer']: grab(n)
A=json.load(open('art.json'))
def comps(fn,n,rowsplit):
    k=key_outer(D+'/'+fn); m=k[...,3]>128; lab,c=ndimage.label(m); sl=ndimage.find_objects(lab)
    area=ndimage.sum(m,lab,range(1,c+1)); idx=np.argsort(-area)[:n]
    idx=sorted(idx,key=lambda i:rowsplit(sl[i]))
    out=[]
    for i in idx:
        s=sl[i]; f=k[s].copy(); keep=ndimage.binary_dilation(lab[s]==i+1,iterations=2); f[...,3]=np.where(keep,f[...,3],0); out.append(f)
    return out
def put(names,frs,ws):
    for n,f,w in zip(names,frs,ws): A[n]=uri(f,w=w); print(n,f.shape[1],f.shape[0])
put(['w_win'],comps('window.png',1,lambda s:0),[620])
put(['w_x','w_gold','w_green','w_grey','w_row','w_card'],comps('parts.png',6,lambda s:(0 if s[0].start<450 else 1,s[1].start)),[120,330,330,330,420,240])
put(['w_nav','w_xpf','w_xp','w_hp','w_ehp'],comps('bars.png',5,lambda s:s[0].start),[900,760,700,400,400])
put(['n_hero','n_summon','n_battle','n_skills','n_drones','n_sel'],comps('navicons.png',6,lambda s:(0 if s[0].start<480 else 1,s[1].start)),[150]*6)
put(['w_upd'],comps('update.png',1,lambda s:0),[720])
sp=Image.open(D+'/splash.png').convert('RGB').resize((720,1080),Image.LANCZOS)
b=io.BytesIO(); sp.save(b,'JPEG',quality=86); A['splash']='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
json.dump(A,open('art.json','w'))
ic=Image.open(D+'/appicon.png').convert('RGB')
import os; os.makedirs('icons',exist_ok=True)
for s in (192,512,1024): ic.resize((s,s),Image.LANCZOS).save('icons/icon-%d.png'%s)
S=['w_win','w_x','w_gold','w_green','w_grey','w_row','w_card','w_nav','w_xpf','w_xp','w_hp','w_ehp','n_hero','n_summon','n_battle','n_skills','n_drones','n_sel','w_upd']
sh=Image.new('RGB',(5*230,4*230),(90,60,110))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); t.thumbnail((220,220)); sh.paste(t,((i%5)*230+5,(i//5)*230+5),t)
sh.save('contact5.png'); print(len(A))
