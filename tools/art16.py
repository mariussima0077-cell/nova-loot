"""v0.23.2 – pozele 108, 109, 110: bannerele DUNGEONS (Crystal Mine, Crate Vault, Ticket Lab).
Se taie banda din mijloc 3:1 (puțin mai sus de centru, unde e intrarea), 900x300 WebP. Rulat din src/: python3 ../tools/art16.py ../art"""
import sys,io,base64,json
from PIL import Image
D=sys.argv[1];A=json.load(open('art.json'))
for k in ['gem','box','tk']:
    im=Image.open(D+'/dg_'+k+'.png').convert('RGB');w,h=im.size;ch=w//3;y=int(h*0.47-ch/2)
    im=im.crop((0,y,w,y+ch)).resize((900,300),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=80);A['dg_'+k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
json.dump(A,open('art.json','w'));print('ok')
