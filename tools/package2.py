import os,shutil,nbtlib,glob
from PIL import Image
S=os.environ['S']; D=os.path.expanduser('~/dev/minecraft-adventure-map/dist'); N='The Last Adventure 2'; W=f'{D}/{N}'
assert W.endswith('/dist/The Last Adventure 2'); shutil.rmtree(W,ignore_errors=True)
shutil.copytree(S+'/server/world',W)
T=W+'/datapacks/tla/data/tla'
for p in ['session.lock','level.dat_old','players/data','datapacks/tla/data/tla/function/setup.mcfunction']:
    q=W+'/'+p
    if os.path.isdir(q): shutil.rmtree(q)
    elif os.path.exists(q): os.remove(q)
for q in glob.glob(T+'/structure/*')+glob.glob(T+'/function/build/*'):      # SkyBlock keeps its copy: it resets itself after use
    if not q.endswith('/sky'): shutil.rmtree(q)
f=nbtlib.load(W+'/level.dat'); f['Data']['LevelName']=nbtlib.String(N); f.save()
im=Image.open(S+'/b_icon.png') if os.path.exists(S+'/b_icon.png') else Image.open(S+'/hub_over.png')
w,h=im.size; s=min(w,h); im.convert('RGB').crop(((w-s)//2,(h-s)//2,(w+s)//2,(h+s)//2)).resize((64,64),Image.LANCZOS).save(W+'/icon.png')
z=shutil.make_archive(f'{D}/{N}','zip',D,N); print(z,os.path.getsize(z)//1024,'KB'); print(os.listdir(T+'/structure'),os.listdir(T+'/function/build'),os.listdir(W+'/players') if os.path.isdir(W+'/players') else '')
