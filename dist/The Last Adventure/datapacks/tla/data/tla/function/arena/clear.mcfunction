kill @e[type=vex]
scoreboard players add #lv g 1
execute if score #lv g matches 9.. run return run function tla:won5
scoreboard players set #ws g 0
scoreboard players set #wt g 0
execute as @a at @s run playsound entity.player.levelup master @s ~ ~ ~ 1 1
title @a actionbar {"text": "Wave cleared! New gear.", "color": "green"}
function tla:arena/revive
