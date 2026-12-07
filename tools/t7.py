from t1x import *
import subprocess, temple
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: int(r(f'scoreboard players get {k} g').split(' has ')[1].split(' ')[0])
t0=time.time(); shot=False
while g('#lv')==2 and time.time()-t0<240:
    if g('#sm')==1 and not shot: time.sleep(.3); snap('a.png'); shot=True
    if g('#sm')==2:
        n,rd=g('#len'),g('#rd'); q=[g(f'#q{i}') for i in range(n)]
        if rd==6: q=q[::-1]
        print('round',rd,q,round(time.time()-t0),flush=True)
        for k in q:
            c,x,z,_=temple.PAD[k]; r(f'tp Tester {x+.5} 60 {temple.Z2+z+.5}'); time.sleep(.3); r(f'tp Tester 0.5 60 {temple.Z2+.5}'); time.sleep(.15)
        time.sleep(.5)
    time.sleep(.2)
print('done',round(time.time()-t0),st()); time.sleep(3); snap('b.png')
F=temple.fields(); v=g('#v'); m,num=F[v]; print('field',v)
from collections import deque
safe=[c for c in range(9) if (c,0) not in m]
# walk a safe way
D={}; dq=deque([(c,0) for c in range(9)]); D={(c,0):None for c in range(9)}
while dq:
    x=dq.popleft()
    if x[1]==12: end=x; break
    for a,b in((0,1),(1,0),(-1,0),(0,-1)):
        y=(x[0]+a,x[1]+b)
        if 0<=y[0]<9 and 0<=y[1]<13 and y not in D and y not in m: D[y]=x; dq.append(y)
p=[]; x=end
while x: p.append(x); x=D[x]
p=p[::-1]; print(p)
for c,q in p[:8]: r(f'tp Tester {2*c+1} 60 {temple.Z3+2*q+1} 0 35'); time.sleep(.3)
snap('d.png')
mn=next(x for x in m if x[1]>=4); r(f'tp Tester {2*mn[0]+1} 60 {temple.Z3+2*mn[1]+1} 0 40'); time.sleep(.4); snap('e.png'); time.sleep(1); print('boom',st(),g('#v'),r('scoreboard players get Tester boom'))
v=g('#v'); m,num=F[v]
