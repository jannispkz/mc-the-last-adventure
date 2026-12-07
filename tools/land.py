import os,sys,time
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
r=Rcon()
for i in range(6):
    r('scoreboard players set Tester s 9'); r(f'scoreboard players set Tester lv {i+1}')
    r(f'tp Tester 1000.5 14 {i*80}.5'); time.sleep(.25); r('scoreboard players set Tester s 1'); time.sleep(1.6)
    print(i+1, r('scoreboard players get Tester lv'), r('scoreboard players get Tester splat'), r('scoreboard players get Tester s'))
print(r('data get entity Tester Inventory')[:600]); print(r('data get entity Tester Pos'))
