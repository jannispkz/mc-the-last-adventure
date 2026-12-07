scoreboard players set @s rt 0
scoreboard players add @s lv 1
execute if score @s lv matches 5.. run return run function tla:win2
function tla:buttons/go
execute at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
title @s times 5 35 10
execute if score @s lv matches 1 run title @s subtitle {"text": "The Living Room", "color": "gray"}
execute if score @s lv matches 1 run title @s title {"text": "Room 1", "color": "green"}
execute if score @s lv matches 2 run title @s subtitle {"text": "The Forest", "color": "gray"}
execute if score @s lv matches 2 run title @s title {"text": "Room 2", "color": "green"}
execute if score @s lv matches 3 run title @s subtitle {"text": "One Of These Is Different", "color": "gray"}
execute if score @s lv matches 3 run title @s title {"text": "Room 3", "color": "green"}
execute if score @s lv matches 4 run title @s subtitle {"text": "This Is Not A Button", "color": "gray"}
execute if score @s lv matches 4 run title @s title {"text": "Room 4", "color": "green"}
