from t1x import *
print(r('execute if entity @e[tag=archer]'),r('data get entity Tester Health'),r('data get entity Tester Pos'))
r('tp Tester 20.5 102 1046.5'); time.sleep(1); print('no key',st())
r('give Tester tripwire_hook'); time.sleep(1); print('key',st()); time.sleep(1)
print('reset',r('execute if block 1 100 1000 crafter'),r('execute if block 5 100 999 chest'),r('execute if entity @e[tag=sky]'),r('data get entity Tester Inventory'))
