import dropper as d,sys
from concurrent.futures import ProcessPoolExecutor as P
T=[(.55,.55),(.45,.6),(.4,.65),(.35,.7),(.3,.7),(.25,.75)]
def go(i):
    v=d.LEVELS[i](i); return d.NAMES[i][0],d.simulate(v,i,*T[i]),d.simulate(v,i,T[i][0]+.12,T[i][1]-.07)
if __name__=='__main__':
    with P(6) as e:
        for r in e.map(go,range(6)): print(r)
