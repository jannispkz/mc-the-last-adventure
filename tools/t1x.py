import sys,os,time
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
r=Rcon()
def st(): return ' '.join(f"{k}={r(f'scoreboard players get {p} {o}').split(' has ')[-1].split(' ')[0]}" for k,p,o in (('st','#st','g'),('lv','#lv','g'),('fin','Tester','fin'),('splat','Tester','splat'),('done','#done','g')))+' '+r('data get entity Tester Pos').split('data:')[-1]+r('data get entity Tester playerGameType')[-2:]
def tpx(pos,d=.25):
    s=r('scoreboard players get #st g').split(' has ')[1].split(' ')[0]
    r('scoreboard players set Tester st 9'); r('scoreboard players set #st g 9'); r(f'tp Tester {pos}'); time.sleep(d)
    r(f'scoreboard players set Tester st {s}'); r(f'scoreboard players set #st g {s}')
