from t1x import *
import subprocess, maze
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
snap('a.png')
r('execute in overworld run tp Tester 7.5 100 -26.5'); time.sleep(5); print(st()); snap('b.png')
P=[maze.centre(q) for q in maze.carve()[1]]; print(P)
pos=lambda: r('data get entity @e[tag=slim,limit=1] Pos').split('data:')[-1]
x,z=P[0]; r(f'tp Tester {x+.5} 80 {z+3.5} 180 10'); time.sleep(1); snap('d.png')
r(f'tp Tester {x+.5} 80 {z+.5}'); time.sleep(1); print('pages',g('#pg'))
while int(g('#mt'))<165: time.sleep(.3)
# stand in the middle, put him in view and out of view
r('execute in overworld run tp Tester 3026.5 80 3.5 180 0') if False else None
m=maze.MID; r(f'tp Tester {m[0]+.5} 80 {m[1]+4.5} 180 0'); r(f'tp @e[tag=slim] {m[0]+.5} 80 {m[1]-3.5} 0 0'); time.sleep(.5); snap('e.png'); a=pos(); time.sleep(1.5); print('looked at',a,pos(),g('#seen'))
r(f'tp Tester {m[0]+.5} 80 {m[1]+4.5} 0 0'); time.sleep(1.2); print('looked away',pos(),g('#seen')); time.sleep(6); print('caught?',st(),'pages',g('#pg'))
for x,z in P: r(f'tp Tester {x+.5} 80 {z+.5}'); time.sleep(.4)
print('pages',g('#pg'),'exit',g('#ex')); r(f'tp Tester {m[0]+.5} 80 {m[1]+.5}'); time.sleep(1.5); print(st())
