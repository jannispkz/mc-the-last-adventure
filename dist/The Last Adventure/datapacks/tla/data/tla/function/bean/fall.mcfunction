scoreboard players add @s fall 1
function tla:bean/put
execute at @s run playsound entity.enderman.teleport player @s ~ ~ ~ 0.7 1
title @s actionbar ["",{"text":"Fall #","color":"gold"},{"score":{"name":"@s","objective":"fall"},"color":"gold"}]
