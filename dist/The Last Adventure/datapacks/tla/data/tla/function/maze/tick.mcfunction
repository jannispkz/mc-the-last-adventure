scoreboard players add #mt g 1
execute if score #mt g matches 40 run function tla:maze/begin
execute if score #mt g matches ..41 run return 0
execute unless entity @a[scores={fin=0}] run return run function tla:maze/lost
execute if score #p0 g matches 0 positioned 3050.5 80 6.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get0
execute if score #p1 g matches 0 positioned 3002.5 80 10.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get1
execute if score #p2 g matches 0 positioned 3006.5 80 46.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get2
execute if score #p3 g matches 0 positioned 3046.5 80 42.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get3
execute if score #p4 g matches 0 positioned 3042.5 80 22.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get4
execute if score #p5 g matches 0 positioned 3002.5 80 30.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get5
execute if score #p6 g matches 0 positioned 3034.5 80 6.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get6
execute if score #p7 g matches 0 positioned 3022.5 80 38.5 as @a[scores={fin=0},distance=..2,limit=1] run function tla:maze/get7
execute if score #mt g matches 160.. as @e[tag=slim] at @s run function tla:maze/slim
execute if score #ex g matches 1 run function tla:maze/exit
scoreboard players operation #q g = #mt g
scoreboard players set #k g 60
scoreboard players operation #q g %= #k g
execute if score #q g matches 0 as @a[scores={fin=0}] at @s if entity @e[tag=slim,distance=..14] run playsound entity.warden.heartbeat ambient @s ~ ~ ~ 1 1
execute if score #q g matches 30 as @a[scores={fin=0}] at @s if entity @e[tag=slim,distance=..8] run playsound entity.warden.heartbeat ambient @s ~ ~ ~ 1 1.2
