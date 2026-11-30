"""v0.11.0 – planșele 36 (iconițe skill + tichete), 37 (efecte skill noi), 38 (banner Summon).
Rulat din src/:  python3 ../tools/art5.py ../art   (are nevoie de ../tools/art.py pentru funcții)"""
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
for n in ['uri','key_outer','key_black','cells']: grab(n)
A=json.load(open('art.json'))
kb=key_black(D+'/skillfx2.png'); fx=cells(kb[:440],4,1)+cells(kb[440:],4,1)  # randul 2 incepe mai sus (fasciculele orbitale)
for n,f,hh in zip(['rk','rx','sh0','sh1','rp0','rp1','ob0','ob1'],fx,[90,260,300,300,260,260,420,420]): A[n]=uri(f,h=min(hh,f.shape[0]))
ic=cells(key_outer(D+'/icons2.png'),3,2,128)
for n,f in zip(['sk_rocket','sk_shield','sk_repair','sk_orbital','i_ticket','i_ticket10'],ic): A[n]=uri(f,h=132)
A['summon_bn']=uri(Image.open(D+'/summon.png').convert('RGB'),w=660,jpg=True)
json.dump(A,open('art.json','w'))
S=['rk','rx','sh0','sh1','rp0','rp1','ob0','ob1','sk_rocket','sk_shield','sk_repair','sk_orbital','i_ticket','i_ticket10']
sh=Image.new('RGB',(7*210,2*210),(60,50,100))
for i,n in enumerate(S):
    t=Image.open(io.BytesIO(base64.b64decode(A[n].split(',')[1]))).convert('RGBA'); print(n,t.size); t.thumbnail((200,200)); sh.paste(t,((i%7)*210+5,(i//7)*210+5),t)
sh.save('/tmp/contact7.png'); print(len(A))
