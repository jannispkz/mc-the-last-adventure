from t1x import *
import subprocess
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
r('scoreboard players set #done g 5'); r('execute in overworld run tp Tester 0.5 100 1.5 180 0'); time.sleep(8); print(st())
time.sleep(6); snap('a.png'); time.sleep(6)
print('fight',g('#bs'),g('#max'),r('data get entity @e[tag=giant,limit=1] Health'),r('data get entity @e[tag=giant,limit=1] Pos'))
r('effect give Tester resistance 600 4 true')
lead=time.time()
for i in range(14):
    r('execute as Tester at @s facing entity @e[tag=giant,limit=1] eyes run tp @s ~ ~ ~ ~ ~'); time.sleep(.15)
    p=r('data get entity @e[tag=giant,limit=1] Pos').split('data:')[-1]; print(round(time.time()-lead,1),g('#bt'),p,r('data get entity Tester Pos').split('data:')[-1],r('execute if entity @e[tag=ring]'),flush=True)
    if i in(5,7,9): snap({5:'b.png',7:'d.png',9:'e.png'}[i])
    time.sleep(1)
