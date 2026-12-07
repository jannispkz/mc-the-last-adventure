import numpy as np, temple as t
from kit import PAL
v=t.room5(); o=v.o
passable=lambda p: p is None or p.split('[')[0] in('air','light','lava','wall_torch')
SOL=np.array([not passable(p) for p in PAL])[v.a]; LAV=np.array([p=='lava' for p in PAL])[v.a]
def hit(x,y,z):
    h=np.zeros(len(x),bool)
    for a in(-.2999,.2999):
        for b in(-.2999,.2999):
            for c in(0.001,.9,1.7999):
                i=np.clip(np.floor(x+a).astype(int)-o[0],0,v.s[0]-1); j=np.clip(np.floor(y+c).astype(int)-o[1],0,v.s[1]-1); k=np.clip(np.floor(z+b).astype(int)-o[2],0,v.s[2]-1)
                h|=SOL[i,j,k]
    return h
# state x y z vx vy vz ground
def run(noise=0,cap=3000,seed=0,delay=0):
    r=np.random.default_rng(seed)
    s=np.array([[1.5,t.Y,t.Z5+.5,.15,0,0,1.]]); hist=[]
    for tick in range(700):
        acts=[]
        for dz in(-.8,-.35,0,.35,.8):
            L=np.hypot(1,dz)
            for j in(0,1):
                n=s.copy(); g=n[:,6]>0
                if j:
                    n=n[g]; g=g[g]
                    if len(n)==0: continue
                d=np.array([1/L,dz/L])
                acc=np.where(g,.1274,.0255)
                n[:,3]+=d[0]*acc; n[:,5]+=d[1]*acc
                if j: n[:,4]=.42; n[:,3]+=.2*d[0]; n[:,5]+=.2*d[1]
                # move y, x, z
                y=n[:,1]+n[:,4]; h=hit(n[:,0],y,n[:,2]); land=h&(n[:,4]<=0)
                n[:,1]=np.where(h,np.where(n[:,4]<=0,np.floor(n[:,1]+1e-4)if False else np.ceil(y-1e-9),n[:,1]),y); n[:,4]=np.where(h,0,n[:,4])
                x=n[:,0]+n[:,3]; h=hit(x,n[:,1],n[:,2]); n[:,3]=np.where(h,0,n[:,3]); n[:,0]=np.where(h,n[:,0],x)
                z=n[:,2]+n[:,5]; h=hit(n[:,0],n[:,1],z); n[:,5]=np.where(h,0,n[:,5]); n[:,2]=np.where(h,n[:,2],z)
                f=np.where(g,.546,.91); n[:,3]*=f; n[:,5]*=f; n[:,4]=(n[:,4]-.08)*.98
                n[:,6]=land; acts.append(n)
        s=np.concatenate(acts); s=s[s[:,1]>t.Y-1]
        if len(s)==0: return None,hist
        if s[:,0].max()>=t.L5: return tick+1,hist
        key=np.round(np.c_[s[:,0]*4,s[:,1]*4,s[:,2]*2.5,s[:,3]*12,s[:,5]*6,s[:,4]*8]).astype(int)
        _,ix=np.unique(key,axis=0,return_index=True); s=s[ix]
        if len(s)>cap: s=s[np.argsort(-(s[:,0]+s[:,3]*3))[:cap]]
        hist.append(s[:,0].max())
    return None,hist
T,h=run(); print('fastest ticks',T, 'stuck near',h[-1] if h else None)
for sp in (28,30,32): print(sp,'boulder front reaches end at tick',round((t.L5+16-3)*100/sp))
# tightest moment against the boulder
for sp in (26,28,30):
    print(sp,'min lead',round(min(x-(-16+sp/100*i+3) for i,x in enumerate(h)),1))
