import dropper as d
from kit import *
from place import place
p=Pack()
for i,f in enumerate(d.LEVELS): p.vol('dropper',f(i))
place(p,['dropper'])
