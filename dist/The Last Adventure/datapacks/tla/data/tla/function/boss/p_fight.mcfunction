scoreboard players operation #p g = #bt g
scoreboard players set #k g 320
scoreboard players operation #p g %= #k g
execute if score #p g matches 0..99 as @e[tag=giant] at @s run function tla:boss/chase
execute if score #p g matches 100 run function tla:boss/aim
execute if score #p g matches 101..134 as @e[tag=giant] at @s run function tla:boss/leap
execute if score #p g matches 150..219 as @e[tag=giant] at @s run function tla:boss/chase
execute if score #p g matches 160 run function tla:boss/throw
execute if score #p g matches 180 run function tla:boss/throw
execute if score #p g matches 200 run function tla:boss/throw
execute if score #p g matches 220 run function tla:boss/call
execute if score #p g matches 221..235 as @e[tag=giant] at @s run function tla:boss/chase
execute if score #p g matches 236 run function tla:boss/aim
execute if score #p g matches 237..270 as @e[tag=giant] at @s run function tla:boss/leap
execute if score #p g matches 285..319 as @e[tag=giant] at @s run function tla:boss/chase
