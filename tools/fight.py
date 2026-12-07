# crude fighter: always face the boss and swing whenever the sword is charged; walks toward him. logs both healths
import os,sys,time,subprocess,re
S=os.environ['S']; sys.path.insert(0,S+'/tools')
from rcon import Rcon
r=Rcon(); dur=float(sys.argv[1]); shots=sys.argv[2:]
num=lambda s:(re.findall(r'data: (-?[\d.]+)',s) or ['none'])[0]
K=lambda a:subprocess.Popen(['docker','exec','mcshot','bash','-c','DISPLAY=:77 xdotool '+a])
K('keydown w'); t0=time.time(); last=0; si=0; n=0
while time.time()-t0<dur:
    r('execute as Tester at @s anchored eyes facing entity @e[tag=hero,sort=nearest,limit=1] eyes run tp @s ~ ~ ~ ~ ~')
    if time.time()-last>.7: K('click 1'); last=time.time(); n+=1
    if n%12==0 and n and si<len(shots) and time.time()-t0>(si+1)*dur/(len(shots)+1):
        subprocess.run([S+'/tools/snap.sh',shots[si]]); si+=1
        print(round(time.time()-t0),'hero',num(r('data get entity @e[tag=hero,limit=1] Health')),'me',num(r('data get entity Tester Health')))
    time.sleep(.06)
K('keyup w')
print('end hero',num(r('data get entity @e[tag=hero,limit=1] Health')),'me',num(r('data get entity Tester Health')),r('scoreboard players get Tester deaths'),r('scoreboard players get #bs g'))
