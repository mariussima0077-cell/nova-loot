"""Construieste jocul: python3 src/build.py 0.9.1  (din radacina repository-ului)
template.html + art.json -> index.html + version.json"""
import json,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V=sys.argv[1]
A=json.load(open(os.path.join(R,'src','art.json')))
t=open(os.path.join(R,'src','template.html')).read().replace('/*ASSETS*/{}',json.dumps(A)).replace('__VER__',V)
open(os.path.join(R,'index.html'),'w').write(t)
json.dump({'v':V,'size':len(t.encode())},open(os.path.join(R,'version.json'),'w'))
print(len(A),'images',round(len(t)/1024),'KB',V)
