# compare every built block with what is actually stored in the world's region files
import sys,os,struct,zlib,gzip,io,collections
import numpy as np, nbtlib
W=sys.argv[1]
def chunks():
    d=W+'/dimensions/minecraft/overworld/region/'
    for f in os.listdir(d):
        b=open(d+f,'rb').read()
        if len(b)<8192: continue
        rx,rz=map(int,f.split('.')[1:3])
        for i in range(1024):
            off=int.from_bytes(b[i*4:i*4+3],'big')
            if off:
                o=off*4096; n=struct.unpack('>I',b[o:o+4])[0]; c=b[o+4]
                yield rx*32+i%32,rz*32+i//32,c,b[o+5:o+4+n]
have={}
for cx,cz,c,raw in chunks():
    data={2:zlib.decompress,1:gzip.decompress,3:lambda x:x}[c](raw)
    n=nbtlib.File.parse(io.BytesIO(data))
    have[cx,cz]=n
print('chunks stored',len(have), collections.Counter(str(n.get('Status')) for n in have.values()))
import make
p=make.all_()
miss=collections.Counter(); tot=0
for st,vols in p.vols.items():
    for v in vols:
        for cx in range(v.o[0]>>4,(v.o[0]+v.s[0]-1>>4)+1):
            for cz in range(v.o[2]>>4,(v.o[2]+v.s[2]-1>>4)+1):
                x0=max(0,cx*16-v.o[0]);x1=min(v.s[0],cx*16+16-v.o[0]);z0=max(0,cz*16-v.o[2]);z1=min(v.s[2],cz*16+16-v.o[2])
                if not (v.a[x0:x1,:,z0:z1]>1).any(): continue
                tot+=1; n=have.get((cx,cz))
                if n is None: miss[st,'absent']+=1; continue
                secs=n.get('sections') or []
                full=sum(1 for s in secs if len(s.get('block_states',{}).get('palette',[]))>1)
                if not full: miss[st,'empty']+=1
print('chunks needed',tot,'problems',dict(miss))
