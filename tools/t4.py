from t1x import *
r('setblock 1 100 1000 crafter'); r('item replace block 1 100 1000 container.0 with oak_log 2'); r('setblock 1 101 1000 redstone_block'); time.sleep(1)
print('crafted:',r('execute as @e[type=item,limit=3,x=1,y=100,z=1000,distance=..6] run data get entity @s Item'))
print('archers',r('execute as @e[tag=archer] run data get entity @s Pos')[:900])
r('tp Tester 20.5 103 1028.5 0 0'); r('setblock 20 102 1028 stone'); time.sleep(1.5)
