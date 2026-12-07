import sys,os,time
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
def place(pack, stages):
    r=Rcon(); root=os.environ['S']+'/server/world/datapacks/tla'
    pack.write(root,stages); r('datapack enable "file/tla"'); print(r('reload')[:200]); 
    time.sleep(1.5)
    for s in stages:
        r(f'function tla:build/{s}/load')
        n=len(pack.fn[f'build/{s}/load'])
        time.sleep(4+n*.12)
        for c in pack.fn[f'build/{s}/place']:
            o=r(c)
            t=0
            while 'not loaded' in o and t<30: time.sleep(.5); o=r(c); t+=1
            if not (o.startswith('Generated') or 'Loaded template' in o or 'placed' in o.lower()): print(c,o)
        time.sleep(5); r(f'function tla:build/{s}/unload')
