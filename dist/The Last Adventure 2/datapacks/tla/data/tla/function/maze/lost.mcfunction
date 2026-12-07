execute if entity @a[scores={fin=1}] if score #ex g matches 1 run return run function tla:won6
scoreboard players set #rm g 2
execute if score #rm g matches 1.. if score #p0 g matches 1 run function tla:maze/drop0
execute if score #rm g matches 1.. if score #p1 g matches 1 run function tla:maze/drop1
execute if score #rm g matches 1.. if score #p2 g matches 1 run function tla:maze/drop2
execute if score #rm g matches 1.. if score #p3 g matches 1 run function tla:maze/drop3
execute if score #rm g matches 1.. if score #p4 g matches 1 run function tla:maze/drop4
execute if score #rm g matches 1.. if score #p5 g matches 1 run function tla:maze/drop5
execute if score #rm g matches 1.. if score #p6 g matches 1 run function tla:maze/drop6
execute if score #rm g matches 1.. if score #p7 g matches 1 run function tla:maze/drop7
scoreboard players set #ex g 0
fill 3025 79 25 3027 79 27 obsidian
execute as @a run function tla:maze/back
scoreboard players set #mt g 41
title @a times 5 50 15
title @a subtitle {"text": "He took two pages back", "color": "gray"}
title @a title {"text": "Nobody left", "color": "dark_red"}
