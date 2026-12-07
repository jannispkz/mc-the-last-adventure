import bedroom as m
from kit import *
from place import place
v,P,G=m.build(); print(len(P),'hops',m.check(P),G)
p=Pack(); p.vol('bedroom',v); place(p,['bedroom'])
