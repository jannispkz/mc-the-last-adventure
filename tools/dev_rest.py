import sys,buttons,finale,hub
from kit import *
from place import place
w=sys.argv[1:] or ['hub','buttons','finale']
p=Pack()
if 'hub' in w: p.vol('hub',hub.build())
if 'buttons' in w:
    for v in buttons.build(): p.vol('buttons',v)
if 'finale' in w: p.vol('finale',finale.build())
place(p,w)
