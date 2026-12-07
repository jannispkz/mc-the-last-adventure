import os,shutil,nbtlib
from PIL import Image
S=os.environ['S']; D=os.path.expanduser('~/dev/minecraft-adventure-map/dist'); W=D+'/The Last Adventure (first map)'
os.makedirs(D,exist_ok=True); shutil.rmtree(W,ignore_errors=True)
shutil.copytree(S+'/server/world',W)
for p in ['session.lock','level.dat_old','players/data','datapacks/tla/data/tla/structure','datapacks/tla/data/tla/function/build','datapacks/tla/data/tla/function/setup.mcfunction']:
    q=W+'/'+p
    if os.path.isdir(q): shutil.rmtree(q)
    elif os.path.exists(q): os.remove(q)
f=nbtlib.load(W+'/level.dat'); f['Data']['LevelName']=nbtlib.String('The Last Adventure'); f.save()
Image.open(S+'/icon_src.png').convert('RGB').crop((440,180,840,580)).resize((64,64),Image.LANCZOS).save(W+'/icon.png')
z=shutil.make_archive(D+'/The Last Adventure (first map)','zip',D,'The Last Adventure (first map)'); print(z,os.path.getsize(z)//1024,'KB')
