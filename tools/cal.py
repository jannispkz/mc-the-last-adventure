import sys,importlib
from concurrent.futures import ProcessPoolExecutor as P
def old(i):
    import dropper as D
    n,p=list(D.NAMES),list(D.POOL)
    v=D.LEVELS[i](i)
    import drop2
    return n[i][0], float(drop2.casual(v))
def new(i):
    import drop2
    v=drop2.LEVELS[i](i); r=drop2.D
    return r.NAMES[i][0], float(drop2.casual(v)), r.simulate(v,i,.08,1.0), r.simulate(v,i,.25,.85)
if __name__=='__main__':
    with P(4) as e:
        if 'old' in sys.argv:
            print('OLD'); [print(' ',*x) for x in e.map(old,range(6))]
    with P(4) as e:
        print('NEW'); [print(' ',*x) for x in e.map(new,range(6))]
