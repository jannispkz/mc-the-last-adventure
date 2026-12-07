from t1x import *
import maze
r('execute in overworld run tp Tester 7.5 100 -26.5'); time.sleep(9.5)
pos=lambda: [float(q.strip(' []d')) for q in r('data get entity @e[tag=slim,limit=1] Pos').split('data:')[-1].split(',')]
m=maze.MID
for dx,dz in((11,9),(-10,8),(9,-11),(-12,-6),(0,-9)):
    r(f'tp Tester {m[0]+.5} 80 {m[1]+.5}'); r(f'tp @e[tag=slim] {m[0]+dx+.5} 80 {m[1]+dz+.5} 0 0'); r('execute as Tester at @s facing entity @e[tag=slim,limit=1] feet run tp @s ~ ~ ~ ~ ~'); time.sleep(.2); a=pos(); time.sleep(1); b=pos(); print(dx,dz,'moved',round(abs(a[0]-b[0])+abs(a[2]-b[2]),2))
r('function tla:leave')
