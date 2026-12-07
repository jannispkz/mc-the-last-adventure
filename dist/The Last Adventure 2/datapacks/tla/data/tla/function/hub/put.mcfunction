execute in overworld run tp @s 0.5 100 27.5 180 0
execute in overworld run spawnpoint @s 0 100 27 180 0
execute if score #run g matches 1.. run return 0
title @s times 10 70 20
title @s subtitle {"text": "The Giant", "color": "gray"}
title @s title {"text": "The Last Adventure 2", "color": "gold", "bold": true}
execute at @s run playsound minecraft:music_disc.cat record @s ~ ~ ~ 0.5 1 1
