import sys,os,time
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
r=Rcon()
def st(): return ' '.join(f"{k}={r(f'scoreboard players get {p} {o}').split(' has ')[-1].split(' ')[0]}" for k,p,o in (('st','#st','g'),('lv','#lv','g'),('fin','Tester','fin'),('splat','Tester','splat'),('done','#done','g')))+' '+r('data get entity Tester Pos').split('data:')[-1]+r('data get entity Tester playerGameType')[-2:]
r('scoreboard players reset #run g'); r('scoreboard players set #st g 0'); time.sleep(1); print('hub',st())
r('execute in overworld run tp Tester -26.5 100 4.5'); time.sleep(1); print('dropper',st())
import drop2; D=drop2.D
r('tp Tester 1000.5 120 0.5'); time.sleep(4); print('after a fall',st())
for i in range(8):
    H=D.NAMES[i][2]; v=None
    r(f'tp Tester ~ ~ ~')
    import numpy as np
    # find the pool
    for x in range(-12,13,3):
        hit=False
        for z in range(-12,13,3):
            o=r(f'execute if block {D.CX+x} -1 {i*80+z} water')
            if 'passed' in o: r(f'tp Tester {D.CX+x+.5} 3 {i*80+z+.5}'); hit=True; break
        if hit: break
    time.sleep(1.2); print(i,st())
