execute unless entity @a[scores={s=4}] if score #bs g matches 1..2 run return run function tla:boss/reset
execute unless entity @a[scores={s=4}] run return 0
execute as @a[scores={s=4}] at @s if entity @s[y=-300,dy=384] run function tla:boss/fell
execute as @a[scores={s=4,dead=1..}] run function tla:boss/died
scoreboard players add #bt g 1
execute unless score #bs g matches 1..3 run function tla:boss/start
execute if score #bs g matches 1 run function tla:boss/intro
execute if score #bs g matches 2 run function tla:boss/fight
execute if score #bs g matches 3 run function tla:boss/outro
