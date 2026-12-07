from t1x import *
r('execute in overworld run tp Tester -17.5 100 -18.5'); time.sleep(4); print(st())
for c in ['data get block 5 100 999 Items','data get entity @e[type=villager,limit=1] Offers.Recipes[5]','execute if entity @e[tag=archer]','data get entity @e[type=villager,limit=1] Offers.Recipes[0]','gamerule limited_crafting']: print(c,'->',r(c)[:700])
r('give Tester cobblestone 200'); r('give Tester oak_log 4')
r('tp Tester 15.5 100 1003.5 -90 10'); time.sleep(1)
