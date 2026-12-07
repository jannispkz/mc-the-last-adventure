from t1x import *
import temple, subprocess
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
r('forceload add 0 1000'); time.sleep(2); print('reset ok:',r('execute if block 1 100 1000 air'),r('execute if block 5 100 999 chest')); r('forceload remove 0 1000')
r('execute in overworld run tp Tester 17.5 100 -18.5'); time.sleep(5); print(st())
v=int(r('scoreboard players get #v g').split(' has ')[1].split(' ')[0]); path=temple.paths()[v]; print(v,path)
r('tp Tester -5.5 60 -1007.5 90 0'); time.sleep(1.5); snap('a.png')
# walk the right path
c0=path[0]
for c,q in path: r(f'tp Tester {3*c+1.5} 60 {temple.Z1+3*q+1.5} 0 20'); time.sleep(.35)
print('on path',st()); 
bad=next((c,4) for c in range(7) if (c,4) not in path)
r(f'tp Tester {3*bad[0]+1.5} 60 {temple.Z1+3*4+1.5} 0 60'); time.sleep(.5); snap('b.png'); time.sleep(2.5); print('trap',st(),r('scoreboard players get #v g'))
snap('d.png')
r(f'tp Tester 10 60 {temple.Z1+32}'); time.sleep(3); print('next room',st()); snap('e.png')
