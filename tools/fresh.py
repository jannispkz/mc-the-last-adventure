# wipe the test world, build the whole map from scratch on a clean one
import os,sys,time,shutil,subprocess,json,base64
sys.path.insert(0,os.environ['S']+'/tools')
S=os.environ['S']
u=json.loads(base64.b64decode(json.load(open(S+'/hero.json'))['properties'][0]['value']))['textures']['SKIN']['url']
os.environ['TLA_HERO']=base64.b64encode(json.dumps({"textures":{"SKIN":{"url":u}}}).encode()).decode()
from rcon import Rcon
import make
p=make.all_(); st=list(p.vols)
try: Rcon()('stop')
except Exception as e: print('server was off',e)
for _ in range(60):
    if subprocess.run(['pgrep','-f',S+'/mc/server.jar'],capture_output=True).returncode: break
    time.sleep(1)
W=S+'/server/world'; assert W.endswith('/scratchpad/server/world'); shutil.rmtree(W,ignore_errors=True)
p.write(W+'/datapacks/tla')
open(S+'/server/logs/latest.log','w').close()
subprocess.run(['tmux','send-keys','-t','=mcmap-server:',S+'/tools/server.sh','Enter'])
for _ in range(90):
    time.sleep(1)
    try: r=Rcon(); break
    except Exception: pass
log=open(S+'/server/logs/latest.log').read()
for l in log.splitlines():
    if 'ERROR' in l or 'Failed to load function' in l or 'CommandSyntax' in l or 'Whilst parsing' in l: print(l[:400])
for s in st: r(f'function tla:build/{s}/load')
time.sleep(12)
bad=0
for s in st:
    for c in p.fn[f'build/{s}/place']:
        o=r(c); t=0
        while 'not loaded' in o and t<40: time.sleep(.5); o=r(c); t+=1
        if 'Loaded template' not in o: print(c,o); bad+=1
print('placed',sum(len(p.fn[f'build/{s}/place']) for s in st),'bad',bad)
time.sleep(12)
for c in ['function tla:setup','setworldspawn 0 100 25 180 0','time set 1000','weather clear']: print(c,'->',r(c))
time.sleep(5)
for s in st: r(f'function tla:build/{s}/unload')
r('save-all flush'); print('done')
