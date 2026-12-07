# shot.py out.png x y z yaw pitch [x y z yaw pitch ...] -> grid
import sys,os,time,subprocess
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
from PIL import Image
r=Rcon(); S=os.environ['S']; out=sys.argv[1]; a=list(map(float,sys.argv[2:]))
wait=float(os.environ.get('WAIT','6')); who=os.environ.get('WHO','Tester')
r(f'gamemode spectator {who}')
if os.environ.get('NV'): r(f'effect give {who} night_vision infinite 0 true')
else: r(f'effect clear {who}')
ims=[]
for i in range(0,len(a),5):
    x,y,z,yw,p=a[i:i+5]
    r(f'execute in overworld run tp {who} {x} {y} {z} {yw} {p}'); time.sleep(wait)
    subprocess.run(['docker','exec','mcshot','bash','-c','DISPLAY=:77 import -window root /game/shot.png'],check=True)
    ims.append(Image.open(S+'/client/shot.png').convert('RGB'))
n=len(ims)
if n==1: g=ims[0]
else:
    c=2 if n<=4 else 3; w,h=(880,495) if c==2 else (640,360); rows=(n+c-1)//c
    g=Image.new('RGB',(w*c,h*rows))
    for i,m in enumerate(ims): g.paste(m.resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
g.save(out)
