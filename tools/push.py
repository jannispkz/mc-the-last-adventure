import os,sys,json,base64,time
S=os.environ['S']; sys.path.insert(0,S+'/tools')
u=json.loads(base64.b64decode(json.load(open(S+'/hero.json'))['properties'][0]['value']))['textures']['SKIN']['url']
os.environ['TLA_HERO']=base64.b64encode(json.dumps({"textures":{"SKIN":{"url":u}}}).encode()).decode()
from rcon import Rcon
import make
n=os.path.getsize(S+'/server/logs/latest.log')
p=make.all_(); p.write(S+'/server/world/datapacks/tla',['sky'])
r=Rcon(); print(r('reload')); time.sleep(2)
f=open(S+'/server/logs/latest.log'); f.seek(n)
for l in f:
    if 'Caused by' in l or 'ERROR' in l: print(l.strip()[:400])
for c in sys.argv[1:]: print(c,'->',r(c))
