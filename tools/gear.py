import sys,io,base64,json
import numpy as np
from PIL import Image
from scipy import ndimage
src=open('art.py').read()
ns={}
for name in ['def key(','def uri(','def key_outer(','def cells(']:
    i=src.index(name); j=src.index('\ndef ',i+5); exec(src[i:j],globals())
A=json.load(open('art.json'))
ic=cells(key(sys.argv[1]),4,2,128)
ids=['helmet','armor','boots','core','blaster','gloves','visor','chip']
HUE=[None,100,None,200,27,250]   # PIL hue 0-255: green, (rare=original), purple, gold, red
for sid,f in zip(ids,ic):
    im=Image.fromarray(f); al=im.getchannel('A'); hsv=np.asarray(im.convert('RGB').convert('HSV')).astype(np.float32)
    h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]; blue=(h>110)&(h<190)&(s>60)
    for r in range(6):
        o=hsv.copy()
        if r==0: o[...,1]=np.where(blue,s*0.12,s)
        elif HUE[r] is not None:
            o[...,0]=np.where(blue,HUE[r],h)
            if r==4: o[...,2]=np.where(blue,np.clip(v*1.25+20,0,255),v)
        out=Image.fromarray(o.astype(np.uint8),'HSV').convert('RGB'); out.putalpha(al)
        A['g_%s_%d'%(sid,r)]=uri(out,h=112)
json.dump(A,open('art.json','w'))
sh=Image.new('RGB',(8*120,6*120),(20,28,70))
for x,sid in enumerate(ids):
    for r in range(6):
        t=Image.open(io.BytesIO(base64.b64decode(A['g_%s_%d'%(sid,r)].split(',')[1]))); t.thumbnail((110,110)); sh.paste(t,(x*120+5,r*120+5),t)
sh.save('contact3.png'); print(len(A))
