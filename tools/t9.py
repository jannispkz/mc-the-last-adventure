from t1x import *
import subprocess, bean
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
r('function tla:leave'); time.sleep(1); r('execute in overworld run tp Tester 0.5 100 -26.5'); time.sleep(4); print(st()); snap('a.png')
out,cps=bean.plan(); print(len(out))
def cp(): return r('scoreboard players get Tester cp').split(' has ')[-1]
for i,(x,y,z) in enumerate(cps[1:]):
    f=[q for q in out if q[5]==i][5]
    r(f'tp Tester {f[0]} {f[1]+.05} {f[2]}'); time.sleep(.5)
    if i in(1,2,4):
        n=[q for q in out if q[5]==i][6]; r(f'execute as Tester at @s facing {n[0]} {n[1]} {n[2]} run tp @s ~ ~ ~ ~ 12'); time.sleep(.6); snap({1:'b.png',2:'d.png',4:'e.png'}[i])
    if i==2: time.sleep(3); print('after blink',cp(),r('data get entity Tester Pos'))
    if i==1: r('tp Tester ~ ~-30 ~'); time.sleep(1); print('fell',cp(),r('data get entity Tester Pos'))
    r(f'tp Tester {x} {y} {z}'); time.sleep(.7); print(i+1,cp())
time.sleep(1); print(st())
