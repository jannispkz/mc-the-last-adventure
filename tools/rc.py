import sys,os
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
r=Rcon()
for c in sys.argv[1:]: print('>',c,'->',r(c)[:600])
