from t1x import *
import subprocess
snap=lambda n: subprocess.run([os.environ['S']+'/tools/snap.sh',n])
g=lambda k: r(f'scoreboard players get {k} g').split(' has ')[-1].split(' ')[0]
r('execute in overworld run tp Tester 27.5 100 4.5'); time.sleep(3); print(st())
for w in range(1,9):
    t=time.time()
    while g('#ws')!='1' and time.time()-t<12: time.sleep(.3)
    r('effect give Tester resistance 30 4 true'); time.sleep(3)
    print('wave',g('#lv'),r('execute if entity @e[tag=mob]'),flush=True)
    if w in(1,5,7,8): snap({1:'a.png',5:'b.png',7:'d.png',8:'e.png'}[w])
    if w==2:
        r('effect clear Tester'); r('kill Tester'); time.sleep(1.5); print('died, alone ->',st(),g('#ws'),g('#lv'),r('scoreboard players get Tester deaths'))
        while g('#ws')!='1': time.sleep(.3)
        time.sleep(1)
    r('kill @e[tag=mob]'); time.sleep(1.2)
time.sleep(1); print(st(),'done',g('#done'))
