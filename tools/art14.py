"""v0.21.1 – poza 101: iconițele EVENTS și DUNGEONS din bara de jos. Rulat din src/: python3 ../tools/art14.py ../art"""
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
for n in ['key','uri','frames']: grab(n)
A=json.load(open('art.json'))
h=Image.open(io.BytesIO(base64.b64decode(A['n_hero'].split(',')[1]))).height
for n,f in zip(['n_events','n_dungeons'],frames(D+'/navicons2.png',2,3)): A[n]=uri(f['img'],h=h)
json.dump(A,open('art.json','w')); print('h',h)
