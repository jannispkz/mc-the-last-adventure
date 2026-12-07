function tla:temple/stop
scoreboard players add #lv g 1
scoreboard players set #tw g 0
execute if score #lv g matches 6.. run return run function tla:won4
scoreboard players set @a fin 0
gamemode adventure @a
execute as @a run function tla:temple/put
execute as @a at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
title @a times 5 45 15
execute if score #lv g matches 1 run title @a subtitle {"text": "The Invisible Path", "color": "gray"}
execute if score #lv g matches 1 run title @a title {"text": "Room 1 of 5", "color": "gold"}
execute if score #lv g matches 2 run title @a subtitle {"text": "The Echo Hall", "color": "gray"}
execute if score #lv g matches 2 run title @a title {"text": "Room 2 of 5", "color": "gold"}
execute if score #lv g matches 3 run title @a subtitle {"text": "The Minefield", "color": "gray"}
execute if score #lv g matches 3 run title @a title {"text": "Room 3 of 5", "color": "gold"}
execute if score #lv g matches 4 run title @a subtitle {"text": "The Riddle Door", "color": "gray"}
execute if score #lv g matches 4 run title @a title {"text": "Room 4 of 5", "color": "gold"}
execute if score #lv g matches 5 run title @a subtitle {"text": "The Boulder", "color": "gray"}
execute if score #lv g matches 5 run title @a title {"text": "Room 5 of 5", "color": "gold"}
