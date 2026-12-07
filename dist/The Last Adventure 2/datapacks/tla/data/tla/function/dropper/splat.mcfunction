scoreboard players add @s splat 1
scoreboard players add @s fail 1
particle cloud ~ ~ ~ 0.3 0.1 0.3 0.1 20 force
function tla:dropper/put
execute at @s run playsound entity.player.big_fall player @s ~ ~ ~ 1 0.8
title @s actionbar ["",{"text":"Splat #","color":"red"},{"score":{"name":"@s","objective":"splat"},"color":"red"}]
execute if score @s fail matches 12 run attribute @s gravity base set 0.062
execute if score @s fail matches 12 run tellraw @s {"text": "The map feels a tiny bit sorry for you. Gravity turned down.", "color": "gray", "italic": true}
execute if score @s fail matches 20 run attribute @s gravity base set 0.045
