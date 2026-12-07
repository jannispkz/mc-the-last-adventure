from t1x import *
import numpy as np, drop2
from kit import PAL
D=drop2.D
r('scoreboard players set #lv g 4'); r('execute as Tester run function tla:dropper/put'); time.sleep(1)
for i in range(3,8):
    v=drop2.LEVELS[i](i); W=np.array([p=='water' for p in PAL])[v.a][:,2,:]; a,b=np.nonzero(W)
    tpx(f"{a.mean()+v.o[0]+.5:.2f} 6 {b.mean()+v.o[2]+.5:.2f}"); time.sleep(1.5); print(i,len(a),st())
time.sleep(4); print(st()); print(r('scoreboard players get #t1 g'))
