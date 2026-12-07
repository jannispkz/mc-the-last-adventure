import socket,struct,sys
class Rcon:
    def __init__(s,port=25598,pw='workshop'):
        s.k=socket.create_connection(('127.0.0.1',port),timeout=600); s._s(3,pw); s._r()
    def _s(s,t,b):
        b=b.encode(); s.k.sendall(struct.pack('<iii',len(b)+10,7,t)+b+b'\0\0')
    def _n(s,n):
        d=b''
        while len(d)<n:
            c=s.k.recv(n-len(d))
            if not c: raise EOFError
            d+=c
        return d
    def _r(s):
        l=struct.unpack('<i',s._n(4))[0]; d=s._n(l); return d[8:-2].decode('utf8','replace')
    def __call__(s,c): s._s(2,c); return s._r()
if __name__=='__main__':
    r=Rcon()
    cmds=sys.argv[1:] or [l.strip() for l in sys.stdin if l.strip()]
    for c in cmds: print('>',c,'\n ',r(c))
