from t1x import *
import maze
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
r('execute in overworld run tp Tester 7.5 100 -26.5'); time.sleep(9.5)
pos=lambda: [float(q.strip(' []d')) for q in r('data get entity @e[tag=slim,limit=1] Pos').split('data:')[-1].split(',')]
m=maze.MID
def put(yaw,dz=-4): r(f'tp Tester {m[0]+.5} 80 {m[1]+4.5} {yaw} 0'); r(f'tp @e[tag=slim] {m[0]+.5} 80 {m[1]+dz+.5} 0 0'); time.sleep(.2)
for yaw in (180,150,130,60,0):
    put(yaw); a=pos(); time.sleep(1); b=pos(); print(yaw,'moved',round(a[2]-b[2],2) if abs(a[2]-b[2])<9 else 'x')
put(180,-14); a=pos(); time.sleep(1); b=pos(); print('behind hedge, looking: moved',round(b[2]-a[2],2)); r('function tla:leave')
