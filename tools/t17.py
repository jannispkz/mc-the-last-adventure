from t1x import *
import subprocess, temple
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
print(st())
for k,(x,y,z) in enumerate([(-27.5,100,4.5),(-20.5,100,-16.5),(-6.5,100,-26.5),(21.5,100,-16.5),(28.5,100,4.5),(7.5,100,-26.5)]):
    r(f'execute in overworld run tp Tester {x} {y} {z}'); time.sleep(4); print(k+1,st())
    if k==1: r('setblock 1 100 1000 stone')
    if k==3:
        r('scoreboard players set #lv g 4'); r('scoreboard players set #tw g 0'); r('execute as @a run function tla:temple/put'); time.sleep(3); snap('b.png'); r('scoreboard players set #lv g 5'); r('scoreboard players set #tw g 0');r('execute as @a run function tla:temple/put'); time.sleep(3); snap('d.png')
    if k==2: time.sleep(1); snap('e.png')
    r('function tla:leave'); time.sleep(1)
r('execute in overworld run tp Tester -20.5 100 -16.5'); time.sleep(4); print('sky reset',r('execute if block 1 100 1000 air'),r('data get block 5 100 999 Items')[:120]); r('function tla:leave')
