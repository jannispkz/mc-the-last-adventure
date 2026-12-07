execute unless entity @a[scores={st=8}] if score #bs g matches 1..2 run return run function tla:hero/reset
execute unless entity @a[scores={st=8}] run return 0
execute as @a[scores={st=8}] at @s if entity @s[y=-300,dy=384] run function tla:hero/fell
execute as @a[scores={st=8,dead=1..}] run function tla:hero/died
scoreboard players add #bt g 1
execute unless score #bs g matches 1..3 run function tla:hero/start
execute if score #bs g matches 1 run function tla:hero/intro
execute if score #bs g matches 2 run function tla:hero/fight
execute if score #bs g matches 3 run function tla:hero/outro
