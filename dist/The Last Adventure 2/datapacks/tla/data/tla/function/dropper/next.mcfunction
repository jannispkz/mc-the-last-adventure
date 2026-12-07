scoreboard players add #lv g 1
execute if score #lv g matches 9.. run return run function tla:won1
scoreboard players set @a fin 0
scoreboard players set @a fail 0
gamemode adventure @a
execute as @a run attribute @s gravity base reset
execute as @a run function tla:dropper/put
execute as @a at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
execute if score #lv g matches 1 run title @a subtitle {"text": "Level 1 of 8", "color": "gray"}
execute if score #lv g matches 1 run title @a title {"text": "Down the Chimney", "color": "red"}
execute if score #lv g matches 2 run title @a subtitle {"text": "Level 2 of 8", "color": "gray"}
execute if score #lv g matches 2 run title @a title {"text": "Tetris", "color": "aqua"}
execute if score #lv g matches 3 run title @a subtitle {"text": "Level 3 of 8", "color": "gray"}
execute if score #lv g matches 3 run title @a title {"text": "The Aquarium", "color": "blue"}
execute if score #lv g matches 4 run title @a subtitle {"text": "Level 4 of 8", "color": "gray"}
execute if score #lv g matches 4 run title @a title {"text": "Honeycomb", "color": "gold"}
execute if score #lv g matches 5 run title @a subtitle {"text": "Level 5 of 8", "color": "gray"}
execute if score #lv g matches 5 run title @a title {"text": "Space", "color": "light_purple"}
execute if score #lv g matches 6 run title @a subtitle {"text": "Level 6 of 8", "color": "gray"}
execute if score #lv g matches 6 run title @a title {"text": "Laser Grid", "color": "green"}
execute if score #lv g matches 7 run title @a subtitle {"text": "Level 7 of 8", "color": "gray"}
execute if score #lv g matches 7 run title @a title {"text": "The Storm", "color": "gray"}
execute if score #lv g matches 8 run title @a subtitle {"text": "Level 8 of 8", "color": "gray"}
execute if score #lv g matches 8 run title @a title {"text": "The Needle", "color": "yellow"}
