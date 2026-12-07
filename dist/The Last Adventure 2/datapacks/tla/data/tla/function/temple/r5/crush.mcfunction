tag @s remove run
scoreboard players add @s splat 1
function tla:temple/put
execute at @s run playsound entity.player.big_fall player @s ~ ~ ~ 1 0.6
title @s actionbar {"text": "Squashed!", "color": "red"}
