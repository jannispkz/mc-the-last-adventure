setblock 11 61 -1316 polished_blackstone_button[face=wall,facing=south]
execute if score #lk g matches 1.. run return run title @a actionbar {"text": "The door is still angry. Wait.", "color": "red"}
execute if score #d0 g matches 5 if score #d1 g matches 4 if score #d2 g matches 2 if score #d3 g matches 7 run return run function tla:temple/next
scoreboard players set #lk g 300
playsound entity.elder_guardian.curse master @a 0 60 -1300 2 1 1
effect give @a darkness 4 0 true
title @a actionbar {"text": "Wrong. The door locks itself for 15 seconds.", "color": "red"}
