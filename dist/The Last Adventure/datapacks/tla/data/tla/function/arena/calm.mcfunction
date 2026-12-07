execute if score #wt g matches 40 as @a at @s run playsound block.note_block.hat master @s ~ ~ ~ 1 1
execute if score #wt g matches 60 as @a at @s run playsound block.note_block.hat master @s ~ ~ ~ 1 1
execute if score #wt g matches 80 as @a at @s run playsound block.note_block.hat master @s ~ ~ ~ 1 1.3
execute if score #wt g matches 20 run title @a times 5 45 15
execute if score #wt g matches 20 if score #lv g matches 1 run title @a subtitle {"text": "Warm-up", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 1 run title @a title {"text": "Wave 1 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 2 run title @a subtitle {"text": "Bone orchestra", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 2 run title @a title {"text": "Wave 2 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 3 run title @a subtitle {"text": "Eight legs each", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 3 run title @a title {"text": "Wave 3 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 4 run title @a subtitle {"text": "Do not hug", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 4 run title @a title {"text": "Wave 4 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 5 run title @a subtitle {"text": "The raid", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 5 run title @a title {"text": "Wave 5 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 6 run title @a subtitle {"text": "Too hot", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 6 run title @a title {"text": "Wave 6 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 7 run title @a subtitle {"text": "Angry farm", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 7 run title @a title {"text": "Wave 7 of 8", "color": "red"}
execute if score #wt g matches 20 if score #lv g matches 8 run title @a subtitle {"text": "The champions", "color": "gray"}
execute if score #wt g matches 20 if score #lv g matches 8 run title @a title {"text": "Wave 8 of 8", "color": "red"}
execute if score #wt g matches 100.. run function tla:arena/spawn
