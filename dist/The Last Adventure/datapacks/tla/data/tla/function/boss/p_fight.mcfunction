scoreboard players operation #p g = #bt g
scoreboard players set #k g 410
scoreboard players operation #p g %= #k g
execute if score #p g matches 0..99 as @e[tag=giant] at @s run function tla:boss/chase
execute if score #p g matches 100 run function tla:boss/aim
execute if score #p g matches 101..134 as @e[tag=giant] at @s run function tla:boss/leap
execute if score #p g matches 135..194 as @e[tag=giant] at @s run function tla:boss/dizzy
execute if score #p g matches 195..264 as @e[tag=giant] at @s run function tla:boss/chase
execute if score #p g matches 205 run function tla:boss/throw
execute if score #p g matches 225 run function tla:boss/throw
execute if score #p g matches 245 run function tla:boss/throw
execute if score #p g matches 265 run function tla:boss/call
execute if score #p g matches 266..280 as @e[tag=giant] at @s run function tla:boss/chase
execute if score #p g matches 281 run function tla:boss/aim
execute if score #p g matches 282..315 as @e[tag=giant] at @s run function tla:boss/leap
execute if score #p g matches 316..375 as @e[tag=giant] at @s run function tla:boss/dizzy
execute if score #p g matches 376..409 as @e[tag=giant] at @s run function tla:boss/chase
