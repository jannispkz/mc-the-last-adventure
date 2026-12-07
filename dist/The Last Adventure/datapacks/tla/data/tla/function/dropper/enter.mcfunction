scoreboard players set #run g 1
scoreboard players set @s s 1
scoreboard players set @s lv 1
scoreboard players set @s fail 0
scoreboard players set @s cp 0
scoreboard players set @s rt 0
stopsound @s record
tellraw @s ["", {"text": "Stuck or done? ", "color": "gray"}, {"text": "[Back to the hub]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}]
title @s times 5 45 15
title @s subtitle {"text": "Jump. Land in the water.", "color": "gray"}
title @s title {"text": "The Dropper", "color": "aqua", "bold": true}
function tla:dropper/go
execute at @s run playsound minecraft:music_disc.blocks record @s ~ ~ ~ 0.5 1 1
