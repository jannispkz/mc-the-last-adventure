from t1x import *
import subprocess, temple
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: int(r(f'scoreboard players get {k} g').split(' has ')[1].split(' ')[0])
def jump(n):
    r('scoreboard players set #tw g 0'); r(f'scoreboard players set #lv g {n}'); r('function tla:temple/stop'); r('execute as @a run function tla:temple/put')
jump(3); time.sleep(3)
r('tp Tester 9 62 -1201 0 40'); time.sleep(.4); snap('a.png')
jump(4); time.sleep(4); r('tp Tester 4.5 60 -1310.5 180 -8'); time.sleep(1); snap('b.png')
# press dials through power
def press(x,y,z,b): r(f'setblock {x} {y} {z} {b}[face=wall,facing=south,powered=true]'); time.sleep(.2)
for k,d in enumerate((5,4,2,7)):
    for _ in range(d-1): press(-6+k*4,61,-1316,'stone_button')
print([g(f'#d{k}') for k in range(4)])
r('tp Tester 0.5 60 -1310.5 180 -8'); time.sleep(.5); snap('d.png')
press(-6,61,-1316,'stone_button'); press(11,61,-1316,'polished_blackstone_button'); print('wrong',st()); time.sleep(2)
for _ in range(8): press(-6,61,-1316,'stone_button')
press(11,61,-1316,'polished_blackstone_button'); print('locked',st()); time.sleep(14)
press(11,61,-1316,'polished_blackstone_button'); time.sleep(1); print('right',st())
time.sleep(2); r('tp Tester 2 60 -1399.5 -90 0'); time.sleep(1.5); r('execute as Tester at @s run tp @s 6 60 -1399.5 90 -10'); time.sleep(1); snap('e.png'); time.sleep(5); print('crushed?',st(), g('#rl'))
