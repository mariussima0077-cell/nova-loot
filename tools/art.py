import sys,io,base64,json
import numpy as np
from PIL import Image
from scipy import ndimage
D=sys.argv[1]
def key(path):
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]
    d=g-np.maximum(r,b)
    dbg=float(np.median(d[:8,:8]))
    al=1-np.clip(d/(dbg*0.92),0,1)
    al[al<0.07]=0
    s=np.clip(al,0.15,1)
    part=(al<0.98)
    r2=np.where(part,np.clip(r/s,0,255),r); b2=np.where(part,np.clip(b/s,0,255),b)
    g2=np.where(d>6,np.maximum(r2,b2),g)
    out=np.dstack([r2,g2,b2,al*255]).astype(np.uint8)
    return out
def uri(arr_or_im,h=None,w=None,jpg=False):
    im=arr_or_im if isinstance(arr_or_im,Image.Image) else Image.fromarray(arr_or_im)
    if h: im=im.resize((max(1,round(im.width*h/im.height)),h),Image.LANCZOS)
    if w: im=im.resize((w,max(1,round(im.height*w/im.width))),Image.LANCZOS)
    b=io.BytesIO()
    if jpg: im.convert('RGB').save(b,'JPEG',quality=84); mt='jpeg'
    else: im.save(b,'WEBP',quality=88,method=6); mt='webp'
    return 'data:image/%s;base64,'%mt+base64.b64encode(b.getvalue()).decode()
def frames(path,nf=8,dil=3):
    k=key(path); m=k[...,3]>128
    lab,n=ndimage.label(m)
    sl=ndimage.find_objects(lab); area=ndimage.sum(m,lab,range(1,n+1))
    order=np.argsort(-area)[:nf]
    lum=k[...,:3].mean(axis=2)
    res=[]
    for i in order:
        s=sl[i]; y0,y1,x0,x1=s[0].start,s[0].stop,s[1].start,s[1].stop
        keep=(lab==i+1)
        for j in range(n):
            if j==i or area[j]<40 or j in order: continue
            t=sl[j]; cy=(t[0].start+t[0].stop)/2; cx=(t[1].start+t[1].stop)/2
            if y0<cy<y1 and x0<cx<x1 and ndimage.mean(lum,lab,j+1)>75: keep|=(lab==j+1)
        soft=ndimage.binary_dilation(keep,iterations=dil)
        f=k.copy(); f[...,3]=np.where(soft,f[...,3],0)
        res.append(dict(img=f[y0:y1,x0:x1],x0=x0,y0=y0,x1=x1,y1=y1,mask=keep[y0:y1,x0:x1]))
    H=k.shape[0]
    res.sort(key=lambda r:(0 if (r['y0']+r['y1'])/2<H/2 else 1,r['x0']))
    return res
def anchor(fr,mode):
    m=fr['mask']; h=m.shape[0]
    if mode=='head': rows=m[:int(h*0.45)]
    elif mode=='feet': rows=m[int(h*0.88):]
    else: return m.shape[1]/2
    xs=np.nonzero(rows.any(axis=0))[0]
    return (xs.min()+xs.max())/2 if mode=='feet' else np.nonzero(rows)[1].mean()
A={}
walk=frames(D+'/walk.png'); atk=frames(D+'/atk.png')
items=[('h_walk%d'%i,f,'head') for i,f in enumerate(walk)]
names=['h_atk0','h_atk1','h_atk2','h_atk3','h_idle','h_hurt','h_fall','h_down']
modes=['feet']*5+['feet','box','box']
items+=[(n,f,mo) for n,f,mo in zip(names,atk,modes)]
def pack(items,hout):
    half=0;mh=0;an={}
    for n,f,mo in items:
        ax=anchor(f,mo); an[n]=ax; w=f['img'].shape[1]; half=max(half,ax,w-ax); mh=max(mh,f['img'].shape[0])
    half=int(half+4); print(items[0][0],'canvas',2*half,mh)
    for n,f,mo in items:
        c=Image.new('RGBA',(2*half,mh),(0,0,0,0)); im=Image.fromarray(f['img'])
        c.paste(im,(int(round(half-an[n])),mh-im.height)); A[n]=uri(c,h=hout)
pack(items,300)
en=['walk0','walk1','walk2','walk3','atk0','atk1','hurt','down']
for pre,fn in (('s_','scrap.png'),('v_','crawler.png')):
    fr=frames(D+'/'+fn,8,4)
    pack([(pre+n,f,mo) for n,f,mo in zip(en,fr,['head']*4+['feet','feet','feet','box'])],240)
fr=frames(D+'/boss.png',6,12)
pack([('b_%d'%i,f,'head') for i,f in enumerate(fr)],340)
def grid(path,cols,rows,pre,h=None,w=None):
    k=key(path); H,W=k.shape[:2]; cw,ch=W//cols,H//rows; cells=[]
    for r in range(rows):
        for c in range(cols): cells.append(k[r*ch:(r+1)*ch,c*cw:(c+1)*cw])
    u=np.zeros((ch,cw),bool)
    for c in cells: u|=c[...,3]>20
    ys=np.nonzero(u.any(axis=1))[0]; xs=np.nonzero(u.any(axis=0))[0]
    for i,c in enumerate(cells): A['%s%d'%(pre,i)]=uri(c[ys.min():ys.max()+1,xs.min():xs.max()+1],h=h,w=w)
    print(pre,xs.max()-xs.min(),ys.max()-ys.min())
grid(D+'/drone.png',4,2,'d_',h=150)
grid(D+'/crate.png',4,1,'c_',w=280)
k=key(D+'/hero.png'); m=k[...,3]>20; ys=np.nonzero(m.any(axis=1))[0]; xs=np.nonzero(m.any(axis=0))[0]
A['h_port']=uri(k[ys.min():ys.max()+1,xs.min():xs.max()+1],h=360)
bg=Image.open(D+'/bg.png').convert('RGB').resize((1152,768),Image.LANCZOS)
A['bg_far']=uri(bg.crop((0,0,1152,548)),jpg=True); A['bg_near']=uri(bg.crop((0,548,1152,768)),jpg=True)

def key_outer(path):
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]; d=g-np.maximum(r,b); dbg=float(np.median(d[:8,:8]))
    cand=d>dbg*0.35; lab,n=ndimage.label(cand)
    edge=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])); edge=edge[edge>0]
    bgm=np.isin(lab,edge); soft=ndimage.binary_dilation(bgm,iterations=2)
    al=np.where(soft,1-np.clip(d/(dbg*0.92),0,1),1.0); al[al<0.07]=0
    s=np.clip(al,0.15,1); part=soft&(al<0.98)
    r2=np.where(part,np.clip(r/s,0,255),r); b2=np.where(part,np.clip(b/s,0,255),b)
    g2=np.where(soft&(d>6),np.maximum(r2,b2),g)
    return np.dstack([r2,g2,b2,al*255]).astype(np.uint8)
def key_black(path):
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    mx=a.max(axis=2); al=np.clip(mx/170,0,1); al[mx<12]=0
    c=np.clip(a/np.clip(al,0.05,1)[...,None],0,255)
    return np.dstack([c,al[...,None]*255]).astype(np.uint8)
def cells(k,cols,rows,thr=25):
    H,W=k.shape[:2]; out=[]
    for r in range(rows):
        band=k[r*H//rows:(r+1)*H//rows]; m=band[...,3]>thr; col=m.sum(axis=0); xs=[0]
        for c in range(1,cols):
            x=c*W//cols; lo,hi=x-75,x+75; seg=col[lo:hi]; mn=seg.min()
            idx=np.nonzero(seg<=mn)[0]; xs.append(lo+int(idx[np.argmin(np.abs(idx-75))]))
        xs.append(W)
        for c in range(cols):
            cell=band[:,xs[c]:xs[c+1]]; mm=cell[...,3]>thr
            ys=np.nonzero(mm.any(axis=1))[0]; xx=np.nonzero(mm.any(axis=0))[0]
            out.append(cell[max(0,ys.min()-3):ys.max()+4,max(0,xx.min()-3):xx.max()+4])
    return out
def canvas(frs,names,hout,bottom):
    w=max(f.shape[1] for f in frs); h=max(f.shape[0] for f in frs)
    for n,f in zip(names,frs):
        c=Image.new('RGBA',(w,h),(0,0,0,0)); im=Image.fromarray(f)
        c.paste(im,((w-im.width)//2,(h-im.height) if bottom else (h-im.height)//2)); A[n]=uri(c,h=hout)
fx=cells(key_black(D+'/fx.png'),4,2)
for n,f,hh in zip(['fx_bolt','fx_muz','fx_hit0','fx_hit1'],fx[:4],[64,130,120,150]): A[n]=uri(f,h=hh)
canvas(fx[4:],['ex0','ex1','ex2','ex3'],280,True)
sk=cells(key_black(D+'/skillfx.png'),4,2)
canvas(sk[:4],['nv0','nv1','nv2','nv3'],320,False)
canvas(sk[4:],['od0','od1','od2','od3'],300,True)
ic=cells(key_outer(D+'/icons.png'),4,2,128)
for n,f in zip(['i_gold','i_gem','i_key','i_pow','i_nova','i_od','i_auto','i_xp'],ic): A[n]=uri(f,h=112)
k=key_outer(D+'/uikit.png'); m=k[...,3]>128; lab,n=ndimage.label(m); sl=ndimage.find_objects(lab)
area=ndimage.sum(m,lab,range(1,n+1)); order=sorted(np.argsort(-area)[:6],key=lambda i:(0 if sl[i][0].start<450 else 1,sl[i][1].start))
for nm,i,wd in zip(['u_slot','u_btn','u_round','u_pill','u_badge','u_panel'],order,[180,320,180,280,140,640]):
    s=sl[i]; f=k[s].copy(); f[...,3]=np.where(lab[s]==i+1,f[...,3],0); A[nm]=uri(f,w=wd); print(nm,f.shape)
json.dump(A,open('art.json','w'))
print(len(A),round(sum(len(v) for v in A.values())/1024),'KB')
# contact
S=['fx_bolt','fx_muz','fx_hit0','fx_hit1','ex0','ex1','ex2','ex3','nv0','nv1','nv2','nv3','od0','od1','od2','od3','i_gold','i_gem','i_key','i_pow','i_nova','i_od','i_auto','i_xp','u_slot','u_btn','u_round','u_pill','u_badge','u_panel']
sh=Image.new('RGB',(6*230,5*230),(70,60,110))
for i,n in enumerate(S):
    im=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))); im.thumbnail((220,220))
    sh.paste(im,((i%6)*230+5,(i//6)*230+5),im)
sh.save('contact2.png')
