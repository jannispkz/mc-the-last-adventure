scoreboard players set #seen g 0
execute as @a[scores={fin=0},distance=..26] at @s facing entity @e[tag=slim,limit=1] feet positioned ^ ^ ^1 rotated as @s positioned ^ ^ ^-1 if entity @s[distance=..0.8] run function tla:maze/look
execute if score #seen g matches 1 run return run scoreboard players add @s rt 1
execute facing entity @p[scores={fin=0}] feet rotated ~ 0 run function tla:maze/step
execute at @s as @a[scores={fin=0},distance=..1.5] run function tla:maze/caught
scoreboard players operation #q g = #mt g
scoreboard players set #k g 500
scoreboard players operation #q g %= #k g
execute if score #q g matches 0 unless entity @a[scores={fin=0},distance=..14] at @r[scores={fin=0}] run tp @s ~12 80 ~4
