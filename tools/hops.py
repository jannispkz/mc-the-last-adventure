# real player physics (sprint, jump, collisions) for each hop of the parkour
import numpy as np, bedroom as m
from kit import PAL
v,P,G=m.build()
solid=np.array([not(p is None or p.split('[')[0] in('air','light','lava')) for p in PAL])[v.a]
o=v.o
def hit(x,y,z):
    for i in range(int(np.floor(x-.2999)),int(np.floor(x+.2999))+1):
        for j in range(int(np.floor(y+1e-6)),int(np.floor(y+1.7999))+1):
            for k in range(int(np.floor(z-.2999)),int(np.floor(z+.2999))+1):
                a,b,c=i-o[0],j-o[1],k-o[2]
                if not(0<=a<v.s[0] and 0<=b<v.s[1] and 0<=c<v.s[2]) or solid[a,b,c]: return True
    return False
def move(p,vel):
    g=False
    for ax in(1,0,2):
        d=vel[ax]; n=max(1,int(abs(d)/.05)+1)
        for _ in range(n):
            q=p.copy(); q[ax]+=d/n
            if hit(*q):
                if ax==1 and d<0: g=True; p[1]=np.floor(p[1]+1e-6) if p[1]-np.floor(p[1])<.06 else p[1]
                vel[ax]=0; break
            p=q
    return p,vel,g
def attempt(start,top,tgt,run,stop):
    p=np.array(start,float); vel=np.zeros(3); g=True; jumped=False
    for t in range(60):
        d=np.array([tgt[0]-p[0],tgt[2]-p[2]]); L=np.hypot(*d)
        dirv=d/max(L,1e-6)
        fwd=0 if (L<stop and jumped) else .98
        if g:
            acc=.1*1.3*.98/.98; slip=.546
            vel[0]+=dirv[0]*acc*fwd; vel[2]+=dirv[1]*acc*fwd
            if t>=run and not jumped:
                vel[1]=.42; vel[0]+=dirv[0]*.2; vel[2]+=dirv[1]*.2; jumped=True
        else:
            slip=.91; vel[0]+=dirv[0]*.026*fwd; vel[2]+=dirv[1]*.026*fwd
        p,vel,ng=move(p,vel)
        vel[1]=(vel[1]-.08)*.98; vel[0]*=slip; vel[2]*=slip
        g=ng
        if jumped and g:
            return abs(p[1]-top)<.1 and inside(p)
        if p[1]<m.Y0+1: return False
    return False
tot=0
for a,b in zip(P,P[1:]):
    ax,ay,az,aw,ad=a; bx,by,bz,bw,bd=b
    X,Y,Z=m.X0,m.Y0,m.Z0
    # closest point on target platform
    def clampc(c,lo,n): return min(max(c,lo+.35),lo+n-.35)
    sc=(X+ax+aw/2,Z+az+ad/2)
    T=(clampc(sc[0],X+bx,bw),0,clampc(sc[1],Z+bz,bd))
    E=(clampc(T[0],X+ax,aw),clampc(T[2],Z+az,ad))
    def inside(p): return X+bx-.3<p[0]<X+bx+bw+.3 and Z+bz-.3<p[2]<Z+bz+bd+.3
    ok=0;n=0
    d=np.array([T[0]-E[0],T[2]-E[1]]); d/=max(np.hypot(*d),1e-6)
    for back in (0,.3,.6):
        s=(min(max(E[0]-d[0]*back,X+ax-.25),X+ax+aw+.25),Y+ay+1,min(max(E[1]-d[1]*back,Z+az-.25),Z+az+ad+.25))
        if hit(*s): continue
        for run in range(0,7):
            for stop in (.2,.6,1.2):
                n+=1; ok+=attempt(s,Y+by+1,T,run,stop)
    flag='' if ok/max(n,1)>.2 else '  <-- HARD' if ok else '  <-- IMPOSSIBLE'
    print(a[:3],'->',b[:3],f'{ok}/{n}',flag); tot+=ok==0
print('impossible:',tot)
