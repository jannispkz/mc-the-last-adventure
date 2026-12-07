import sys, numpy as np
from concurrent.futures import ProcessPoolExecutor as P
import dropper as D
from kit import PAL
DIR=np.array([(0,0)]+[(np.cos(k),np.sin(k)) for k in np.arange(8)*np.pi/4])
def success(v,n=160,sig=.6,hor=26,every=8,seed=3):
    R=D.R; r=np.random.default_rng(seed)
    soft=("air","light","water","short_grass","poppy","dandelion","azure_bluet","snow")
    S=np.array([not(p is None or p.split("[")[0] in soft) for p in PAL])[v.a]; W=np.array([p=="water" for p in PAL])[v.a]; o=v.o
    C=.5
    def step(x,z,vx,vz,d):
        vx=vx+d[...,0]*.0196; vz=vz+d[...,1]*.0196; x=x+vx; z=z+vz
        q=np.hypot(x-v.cx-C,z-v.cz-C); k=np.where(q>R-.4,(R-.4)/np.maximum(q,1e-6),1)
        return v.cx+C+(x-v.cx-C)*k, v.cz+C+(z-v.cz-C)*k, vx*.91, vz*.91
    def hit(x,z,y,y0,m):
        h=np.zeros(x.shape,bool)
        for yy in range(int(np.floor(max(y,D.FLOOR))),int(np.floor(y0+1.8))+1):
            j=yy-o[1]
            if 0<=j<v.s[1]:
                for a in(-m,m):
                    for b in(-m,m): h|=S[np.floor(x+a).astype(int)-o[0],j,np.floor(z+b).astype(int)-o[2]]
        return h
    a=r.uniform(0,6.28,n); x=v.cx+C+np.cos(a)*9.3; z=v.cz+C+np.sin(a)*9.3; vx=-.2*np.cos(a); vz=-.2*np.sin(a)
    ys=[v.H+1.0]; vy=0
    while ys[-1]>D.FLOOR: vy=(vy-.08)*.98; ys.append(ys[-1]+vy)
    alive=np.ones(n,bool); t=0; cur=np.zeros((n,2)); T=len(ys)-1
    I,J=np.meshgrid(range(9),range(9),indexing='ij'); I=I.ravel(); J=J.ravel()
    while t<T:
        if t%every==0:
            px=(x+r.normal(0,sig,n))[:,None]+np.zeros(81); pz=(z+r.normal(0,sig,n))[:,None]+np.zeros(81); pvx=vx[:,None]+np.zeros(81); pvz=vz[:,None]+np.zeros(81)
            ok=np.ones((n,81),bool); sc=np.zeros((n,81))
            for k in range(min(hor,T-t)):
                d=DIR[I] if k<10 else DIR[J] if k<20 else DIR[J]*0
                px,pz,pvx,pvz=step(px,pz,pvx,pvz,d[None])
                h=hit(px,pz,ys[t+k+1],ys[t+k],.3); ok&=~h
                sc+=ok*1.0 - ok*.35*hit(px,pz,ys[t+k+1],ys[t+k],1.2)
            if t+hor>=T:
                w=W[np.floor(px).astype(int)-o[0],D.FLOOR-1-o[1],np.floor(pz).astype(int)-o[2]]; sc+=(ok&w)*8
            sc+=r.normal(0,.3,sc.shape)-.01*np.hypot(px-v.cx-C,pz-v.cz-C)
            cur=DIR[I[sc.argmax(1)]]
        x,z,vx,vz=step(x,z,vx,vz,cur); alive&=~hit(x,z,ys[t+1],ys[t],.3); t+=1
    alive&=W[np.floor(x).astype(int)-o[0],D.FLOOR-1-o[1],np.floor(z).astype(int)-o[2]]
    return alive.mean()
def job(a):
    k,i,s=a
    if k=='new':
        import drop2; v=drop2.LEVELS[i](i)
    else: v=D.LEVELS[i](i)
    return k,i,D.NAMES[i][0],[round(float(success(v,sig=q)),2) for q in s]
if __name__=='__main__':
    s=[float(q) for q in sys.argv[2].split(',')]
    with P(4) as e:
        for r in e.map(job,[(k,i,s) for k in sys.argv[1].split(',') for i in range(8 if k=='new' else 6)]): print(*r,flush=True)
