import make,time,re
t=time.time();p=make.all_();print(len(p.fn),round(time.time()-t,1))
names=set(p.fn)|{f'build/{s}/{k}' for s in p.vols for k in('load','place','unload')}
miss=set()
for n,l in p.fn.items():
    for c in l:
        for m in re.findall(r'function tla:([a-z0-9_/]+)',c):
            if m not in names: miss.add((n,m))
print('missing:',miss)
