scoreboard players set #run g 1
scoreboard players set @s s 3
scoreboard players set @s lv 1
scoreboard players set @s fail 0
scoreboard players set @s cp 0
scoreboard players set @s rt 0
stopsound @s record
tellraw @s ["", {"text": "Stuck or done? ", "color": "gray"}, {"text": "[Back to the hub]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}]
title @s times 5 45 15
title @s subtitle {"text": "Every room hides one real button", "color": "gray"}
title @s title {"text": "Find The Button", "color": "green", "bold": true}
function tla:buttons/go
execute at @s run playsound minecraft:music_disc.mall record @s ~ ~ ~ 0.5 1 1
