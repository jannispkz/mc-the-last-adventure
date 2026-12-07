from t1x import *
import subprocess
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
r('effect give Tester resistance 600 4 true'); r('function tla:boss/go'); time.sleep(12)
r('effect give Tester resistance 600 4 true')
def look(x,y,z,n,t='@e[tag=giant,limit=1]'):
    r(f'tp Tester {x} {y} {z}'); r(f'execute as Tester at @s facing entity {t} feet run tp @s ~ ~ ~ ~ ~'); time.sleep(.45); snap(n)
while int(g('#bt'))%320<138: r('tp Tester 0.5 100 2020.5 180 0'); time.sleep(.2)
time.sleep(.25); look(14.5,100,2016.5,'a.png')
r('data merge entity @e[tag=giant,limit=1] {Health:500f}'); time.sleep(1); print('ph',g('#ph'),r('execute if entity @e[tag=goose]'),r('data get entity @e[tag=giant,limit=1] Invulnerable'))
time.sleep(1.5); look(0.5,100,2012.5,'b.png')
time.sleep(5); print('heal',r('data get entity @e[tag=giant,limit=1] Health'))
r('kill @e[tag=goose]'); time.sleep(1); print('ph',g('#ph'))
r('data merge entity @e[tag=giant,limit=1] {Health:300f}'); time.sleep(1); print('ph',g('#ph')); r('kill @e[tag=goose]'); time.sleep(1.5); print('ph',g('#ph')); look(0.5,100,2012.5,'d.png')
r('effect clear Tester'); r('kill Tester'); time.sleep(1.5); print('lost->',g('#ph'),r('data get entity @e[tag=giant,limit=1] Health'),st(),r('execute if block 0 99 2026 air'))
r('effect give Tester resistance 600 4 true'); r('data merge entity @e[tag=giant,limit=1] {Health:140f}'); time.sleep(1); print('win',g('#bs')); time.sleep(.5); snap('e.png'); time.sleep(9); print(st()); time.sleep(2)
print([ (k,g(k)) for k in ('#t1','#t2','#t3','#t4','#t5','#t6','#time')])
snap('f.png'); 
