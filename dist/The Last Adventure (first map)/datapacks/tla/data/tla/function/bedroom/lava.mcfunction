scoreboard players add @s bath 1
particle lava ~ ~1 ~ 0.3 0.3 0.3 0 15 force
function tla:bedroom/go
execute at @s run playsound entity.generic.extinguish_fire player @s ~ ~ ~ 1 1
title @s actionbar ["",{"text":"Lava bath #","color":"gold"},{"score":{"name":"@s","objective":"bath"},"color":"gold"}]
