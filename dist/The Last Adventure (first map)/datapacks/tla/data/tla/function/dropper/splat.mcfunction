scoreboard players add @s splat 1
scoreboard players add @s fail 1
particle cloud ~ ~ ~ 0.3 0.1 0.3 0.1 20 force
function tla:dropper/go
execute at @s run playsound entity.player.big_fall player @s ~ ~ ~ 1 0.8
title @s actionbar ["",{"text":"Splat #","color":"red"},{"score":{"name":"@s","objective":"splat"},"color":"red"}]
execute if score @s fail matches 6 run function tla:dropper/mercy
execute if score @s fail matches 12 run attribute @s gravity base set 0.04
