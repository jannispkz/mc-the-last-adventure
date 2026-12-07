tag @s add tla
scoreboard players set @s s 0
scoreboard players set @s splat 0
scoreboard players set @s bath 0
scoreboard players set @s deaths 0
scoreboard players set @s dead 0
gamemode adventure @s
clear @s
function tla:tohub
title @s times 10 70 20
title @s subtitle {"text": "a map for two old friends", "color": "gray"}
title @s title {"text": "The Last Adventure", "color": "gold", "bold": true}
execute at @s run playsound minecraft:music_disc.cat record @s ~ ~ ~ 0.6 1 1
