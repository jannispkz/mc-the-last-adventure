execute unless entity @a[scores={fin=0}] run return run function tla:boss/lost
execute as @a[scores={fin=2}] run function tla:boss/wait
execute unless entity @e[tag=giant] run return 0
execute store result score #h g run data get entity @e[tag=giant,limit=1] Health
scoreboard players remove #h g 150
execute store result bossbar tla:giant value run scoreboard players get #h g
execute if score #h g matches ..0 run return run function tla:boss/victory
scoreboard players operation #f g = #h g
scoreboard players operation #f g *= #100 g
scoreboard players operation #f g /= #max g
execute if score #ph g matches 1 if score #f g matches ..66 run function tla:boss/geese
execute if score #ph g matches 3 if score #f g matches ..33 run function tla:boss/geese
execute if score #ph g matches 2 run function tla:boss/p_geese
execute if score #ph g matches 4 run function tla:boss/p_geese
execute if score #ph g matches 1 run function tla:boss/p_fight
execute if score #ph g matches 3 run function tla:boss/p_fight
execute if score #ph g matches 5 run function tla:boss/p_fight
execute as @e[tag=ring] at @s run function tla:boss/ring
execute as @e[tag=rockm] at @s run function tla:boss/rock
