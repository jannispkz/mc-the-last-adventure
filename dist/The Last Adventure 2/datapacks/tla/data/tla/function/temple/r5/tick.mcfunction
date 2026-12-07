execute if score #rl g matches 0 if entity @a[scores={fin=0},x=1,y=56,z=-1404,dx=130,dy=12,dz=8] run function tla:temple/r5/start
execute if score #rl g matches 1 run function tla:temple/r5/roll
execute as @a[scores={fin=0},x=132,y=59,z=-1404,dx=14,dy=10,dz=8] run function tla:temple/r5/safe
execute unless entity @a[scores={fin=0}] run function tla:temple/next
