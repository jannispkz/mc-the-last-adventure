scoreboard players set @s fin 0
gamemode adventure @s
tp @s 0.5 100 2020.5 180 0
function tla:boss/kit
effect give @s instant_health 1 4 true
effect give @s resistance 3 4 true
title @s actionbar {"text": "Back in the fight!", "color": "green"}
