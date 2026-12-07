from t1x import *
import subprocess, numpy as np, drop2, maze, giant
from kit import PAL
snap2=lambda n: (subprocess.run(['docker','exec','mcshot2','bash','-c','DISPLAY=:78 import -window root /game/shot.png']),subprocess.run(['cp',os.environ['S']+'/client2/shot.png',os.environ['S']+'/'+n]))
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
def both():
    o=''
    for p in('Tester','Tester2'): o+=f"{p}: st{r(f'scoreboard players get {p} st').split(' has ')[-1][0]} fin{r(f'scoreboard players get {p} fin').split(' has ')[-1][0]} mode{r(f'data get entity {p} playerGameType')[-1]} {r(f'data get entity {p} Pos').split('data:')[-1]} | "
    return o
r('function tla:leave'); time.sleep(1); print('hub  ',both())
r('execute in overworld run tp Tester -27.5 100 4.5'); time.sleep(5); print('drop ',both())
v=drop2.LEVELS[0](0); W=np.array([p=='water' for p in PAL])[v.a][:,2,:]; a,b=np.nonzero(W); pool=f"{a.mean()+v.o[0]+.5:.2f} 6 {b.mean()+v.o[2]+.5:.2f}"
def tp2(who,pos):
    r(f'scoreboard players set #st g 9'); r('scoreboard players set @a st 9'); r(f'tp {who} {pos}'); time.sleep(.25); r('scoreboard players set #st g 1'); r('scoreboard players set @a st 1')
tp2('Tester',pool); time.sleep(1.5); print('T in ',both(),g('#lv')); snap('a.png')
tp2('Tester2',pool); time.sleep(2); print('both ',both(),g('#lv'))
r('function tla:leave'); time.sleep(1)
# arena: one dies, the other clears
r('execute in overworld run tp Tester2 28.5 100 4.5'); time.sleep(7); print('arena',both()); r('kill Tester2'); time.sleep(1.5); print('T2 die',both()); snap2('b.png')
r('kill @e[tag=mob]'); time.sleep(1.5); print('clear',both(),g('#lv'))
r('function tla:leave'); time.sleep(1)
# maze
r('execute in overworld run tp Tester2 7.5 100 -26.5'); time.sleep(5); r('execute as Tester at @s run function tla:maze/caught'); time.sleep(1); print('caught',both())
x,z=maze.centre(maze.carve()[1][0]); r(f'tp Tester2 {x+.5} 80 {z+.5}'); time.sleep(1); print('page ',both())
r('function tla:leave'); time.sleep(1)
# boss
r('function tla:boss/go'); time.sleep(12); print('boss ',both(),g('#max')); r('kill Tester'); time.sleep(2); print('T die',both()); r('effect give Tester2 resistance 60 4 true'); time.sleep(20); print('20s  ',both())
r('kill Tester'); r('effect clear Tester2'); r('kill Tester2'); time.sleep(2); print('both dead',both(),g('#ph'))
r('function tla:leave'); time.sleep(1); print(both())
