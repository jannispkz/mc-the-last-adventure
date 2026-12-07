import numpy as np, math
from bean import *
out,cps=plan()
prev=None
cur=(*cps[0],1.9)
for i,o in enumerate(out):
    x,top,z,half,kind,part,blk,by=o
    g=gap(cur,o); dy=top-cur[1]
    if part==1 : print(i,blk,(math.floor(x),by,math.floor(z)),'top',top,'dy %.3f gap %.2f reach %.2f margin %.2f'%(dy,g,reach(dy)+.6,reach(dy)+.6-g))
    cur=o
