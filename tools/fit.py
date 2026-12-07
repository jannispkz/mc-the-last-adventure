import sys
from concurrent.futures import ProcessPoolExecutor as P
from human import success
def job(a):
    i,g,seed=a
    import drop2; drop2.GAP[i]=g; v=drop2.LEVELS[i](i)
    return i,g,round(float(success(v,sig=.4,n=240)),2),round(float(success(v,sig=.8,n=240)),2),drop2.D.simulate(v,i,.25,.85)[0]
if __name__=='__main__':
    with P(4) as e:
        for r in e.map(job,[(i,g,0) for i in range(6) for g in (3.0,3.6,4.2,4.8)]): print(*r,flush=True)
