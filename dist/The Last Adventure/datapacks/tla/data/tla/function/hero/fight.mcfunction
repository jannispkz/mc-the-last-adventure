bossbar set tla:hero players @a[scores={st=8}]
execute unless entity @e[tag=hero] run scoreboard players add #gone g 1
execute if score #gone g matches 100.. run return run function tla:hero/reset
execute unless entity @e[tag=hero] run return 0
scoreboard players set #gone g 0
execute store result score #h g run data get entity @e[tag=hero,limit=1] Health
scoreboard players remove #h g 150
execute store result bossbar tla:hero value run scoreboard players get #h g
execute if score #h g matches ..0 run return run function tla:hero/victory
scoreboard players operation #p g = #bt g
scoreboard players operation #p g %= #400 g
execute if score #p g matches 0..179 as @e[tag=hero] at @s run function tla:hero/chase
execute if score #p g matches 180 as @e[tag=hero] at @s run function tla:hero/rise
execute if score #p g matches 190..299 as @e[tag=hero] at @s facing entity @p[scores={st=8}] eyes run tp @s ~ ~ ~ ~ ~
execute if score #p g matches 190 run function tla:hero/mark
execute if score #p g matches 220 run function tla:hero/mark
execute if score #p g matches 250 run function tla:hero/mark
execute if score #p g matches 280 run function tla:hero/mark
execute if score #p g matches 300 as @a[scores={st=8}] at @s run function tla:hero/minions
execute if score #p g matches 301 as @e[tag=hero] at @r[scores={st=8}] run function tla:hero/blink
execute if score #p g matches 302..399 as @e[tag=hero] at @s run function tla:hero/chase
execute as @e[tag=bolt] at @s run function tla:hero/bolt
execute as @e[tag=clone] at @s run function tla:hero/clone
execute if score #half g matches 0 if score #h g <= #max0 g run function tla:hero/half
