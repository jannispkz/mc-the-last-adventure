scoreboard players add @s deaths 1
scoreboard players set @s fin 2
playsound entity.enderman.scream master @s ~ ~ ~ 2 0.6
playsound entity.enderman.stare master @a ~ ~ ~ 1 1
effect give @s blindness 3 0 true
title @s times 0 25 15
title @s subtitle {"text": "Your friend must find a page to bring you back", "color": "gray"}
title @s title {"text": "He got you", "color": "dark_red", "bold": true}
gamemode spectator @s
execute if entity @a[scores={fin=0}] run spectate @a[scores={fin=0},limit=1] @s
execute as @e[tag=slim] run tp @s 3003 80 2.5
