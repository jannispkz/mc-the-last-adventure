execute at @e[tag=goose] run particle end_rod ~ ~2 ~ 0.4 0.6 0.4 0.02 2 force
execute as @e[tag=giant] at @s facing entity @p[scores={fin=0}] feet rotated ~ 0 run tp @s ~ ~ ~ ~ ~
scoreboard players operation #q g = #bt g
scoreboard players set #k g 36
scoreboard players operation #q g %= #k g
execute if score #q g matches 0 run function tla:boss/throw
execute if score #bt g matches 100 run function tla:boss/call
execute if score #bt g matches 400 run function tla:boss/call
execute if score #q g matches 10 run function tla:boss/heal
execute unless entity @e[tag=goose] run function tla:boss/freed
