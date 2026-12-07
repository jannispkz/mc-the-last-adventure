import json,os,sys,urllib.request,hashlib
from concurrent.futures import ThreadPoolExecutor
root=sys.argv[1]; d=json.load(open(root+'/26.3.json'))
jobs=[]
for k in('server','client'):
    jobs.append((d['downloads'][k]['url'],f'{root}/{k}.jar',d['downloads'][k]['sha1']))
cp=[]
for l in d['libraries']:
    ok=True
    if 'rules' in l:
        ok=False
        for r in l['rules']:
            if 'os' not in r or r['os'].get('name')=='linux': ok = r['action']=='allow'
    if not ok: continue
    a=l['downloads'].get('artifact')
    if a:
        p=f"{root}/libraries/{a['path']}"; cp.append(a['path']); jobs.append((a['url'],p,a['sha1']))
open(root+'/classpath.txt','w').write('\n'.join(cp))
os.makedirs(root+'/assets/indexes',exist_ok=True)
ai=d['assetIndex']; ip=f"{root}/assets/indexes/{ai['id']}.json"
urllib.request.urlretrieve(ai['url'],ip)
idx=json.load(open(ip))['objects']; n=0
for name,o in idx.items():
    if name.endswith('.ogg') or (name.startswith('minecraft/lang/') ): continue
    h=o['hash']; jobs.append((f'https://resources.download.minecraft.net/{h[:2]}/{h}',f'{root}/assets/objects/{h[:2]}/{h}',h)); n+=1
def get(j):
    u,p,s=j
    if os.path.exists(p) and hashlib.sha1(open(p,'rb').read()).hexdigest()==s: return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    for t in range(4):
        try:
            b=urllib.request.urlopen(u,timeout=60).read()
            if hashlib.sha1(b).hexdigest()!=s: raise Exception('sha')
            open(p,'wb').write(b); return
        except Exception as e: err=e
    print('FAIL',u,err)
with ThreadPoolExecutor(16) as ex: list(ex.map(get,jobs))
print(len(jobs),'files',n,'assets'); print([c for c in cp if 'vulkan' in c or 'opengl' in c or 'lwjgl' in c][:20])
