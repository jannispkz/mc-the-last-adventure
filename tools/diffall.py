# every designed block vs what is really stored in the packaged world
import sys,os,struct,zlib,gzip,io,collections
import numpy as np, nbtlib
W=sys.argv[1]
need={}
d=W+'/dimensions/minecraft/overworld/region/'
def load(cx,cz,cache={}):
    k=(cx>>5,cz>>5)
    if k not in cache:
        p=f'{d}r.{k[0]}.{k[1]}.mca'; cache[k]=open(p,'rb').read() if os.path.exists(p) else b''
    b=cache[k]
    if len(b)<8192: return None
    i=(cx&31)+(cz&31)*32; off=int.from_bytes(b[i*4:i*4+3],'big')
    if not off: return None
    o=off*4096; n=struct.unpack('>I',b[o:o+4])[0]
    return nbtlib.File.parse(io.BytesIO({2:zlib.decompress,1:gzip.decompress,3:lambda x:x}[b[o+4]](b[o+5:o+4+n])))
def nm(p):
    if isinstance(p,str): q=str(p)
    else:
        k='Name' if 'Name' in p else ('id' if 'id' in p else list(p)[0]); q=str(p[k])
    return q if ':' in q else 'minecraft:'+q
def blocks(n):
    out={}
    for s in n['sections']:
        bs=s.get('block_states')
        if not bs: continue
        pal=[nm(p) for p in bs['palette']]
        if len(pal)==1: a=np.zeros(4096,int)
        else:
            bits=max(4,(len(pal)-1).bit_length()); per=64//bits
            L=np.array(bs['data'],dtype=np.int64).astype(np.uint64)
            a=np.stack([(L>>np.uint64(bits*i))&np.uint64((1<<bits)-1) for i in range(per)],1).reshape(-1)[:4096].astype(int)
        out[int(s['Y'])]=(np.array(pal,dtype=object)[a]).reshape(16,16,16)   # y z x
    return out
import make
p=make.all_()
bad=collections.Counter(); ex={}
for st,vols in p.vols.items():
    for v in vols:
        import kit; names=[str(x) for x in kit.PAL]
        base=np.array([('minecraft:'+x.split('[')[0]) if ':' not in x else x.split('[')[0] for x in names],dtype=object)
        for cx in range(v.o[0]>>4,(v.o[0]+v.s[0]-1>>4)+1):
            for cz in range(v.o[2]>>4,(v.o[2]+v.s[2]-1>>4)+1):
                x0=max(0,cx*16-v.o[0]);x1=min(v.s[0],cx*16+16-v.o[0]);z0=max(0,cz*16-v.o[2]);z1=min(v.s[2],cz*16+16-v.o[2])
                sub=v.a[x0:x1,:,z0:z1]
                idx=np.argwhere(sub>1)
                if not len(idx): continue
                n=load(cx,cz); B=blocks(n) if n is not None else {}
                for i,j,k in idx:
                    x,y,z=x0+i+v.o[0],j+v.o[1],z0+k+v.o[2]
                    want=base[sub[i,j,k]]; s=B.get(y>>4); got=s[y&15,z&15,x&15] if s is not None else 'none'
                    if want!=got:
                        bad[st,want,got]+=1; ex.setdefault((st,want,got),[]).append((int(x),int(y),int(z)))
for k,c in bad.most_common(): print(c,*k,ex[k][:4])
