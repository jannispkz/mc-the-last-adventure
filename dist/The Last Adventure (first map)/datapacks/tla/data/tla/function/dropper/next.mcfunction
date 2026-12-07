scoreboard players set @s fail 0
scoreboard players add @s lv 1
attribute @s gravity base reset
execute if score @s lv matches 7.. run return run function tla:win0
function tla:dropper/go
execute at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
title @s times 5 35 10
title @s subtitle {"text": "", "color": "white"}
execute if score @s lv matches 1 run title @s subtitle {"text": "Level 1 of 6", "color": "gray"}
execute if score @s lv matches 1 run title @s title {"text": "Sugar Rush", "color": "#ff77bb"}
execute if score @s lv matches 2 run title @s subtitle {"text": "Level 2 of 6", "color": "gray"}
execute if score @s lv matches 2 run title @s title {"text": "Overdue Books", "color": "gold"}
execute if score @s lv matches 3 run title @s subtitle {"text": "Level 3 of 6", "color": "gray"}
execute if score @s lv matches 3 run title @s title {"text": "The World Tree", "color": "green"}
execute if score @s lv matches 4 run title @s subtitle {"text": "Level 4 of 6", "color": "gray"}
execute if score @s lv matches 4 run title @s title {"text": "Clockwork", "color": "#e0884f"}
execute if score @s lv matches 5 run title @s subtitle {"text": "Level 5 of 6", "color": "gray"}
execute if score @s lv matches 5 run title @s title {"text": "Down the Hatch", "color": "red"}
execute if score @s lv matches 6 run title @s subtitle {"text": "Level 6 of 6", "color": "gray"}
execute if score @s lv matches 6 run title @s title {"text": "Hypnosis", "color": "white"}
