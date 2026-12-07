scoreboard players set #bs g 0
scoreboard players set #end g 0
time set 23600
clear @a[scores={s=4}]
execute as @a[scores={s=4}] run function tla:tohub
execute as @a at @s run playsound minecraft:music_disc.wait record @s ~ ~ ~ 0.6 1 1
scoreboard players operation #min g = #time g
scoreboard players operation #min g /= #20 g
scoreboard players operation #sec g = #min g
scoreboard players operation #min g /= #60 g
scoreboard players operation #sec g %= #60 g
title @a times 10 90 30
title @a subtitle {"text": "Thanks for playing", "color": "gray"}
title @a title {"text": "You beat the map!", "color": "gold", "bold": true}
tellraw @a {"text": " ", "color": "white"}
tellraw @a ["",{"text":"THE LAST ADVENTURE ","color":"gold","bold":true},{"text":"finished in ","color":"gray"},{"score":{"name":"#min","objective":"g"},"color":"yellow"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"yellow"},{"text":" sec","color":"gray"}]
execute as @a run tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":":  ","color":"gray"},{"score":{"name":"@s","objective":"splat"},"color":"aqua"},{"text":" splats, ","color":"gray"},{"score":{"name":"@s","objective":"bath"},"color":"gold"},{"text":" lava baths, ","color":"gray"},{"score":{"name":"@s","objective":"deaths"},"color":"red"},{"text":" deaths","color":"gray"}]
tellraw @a {"text": "All doors stay open if you want a rematch.", "color": "gray", "italic": true}
schedule function tla:fireworks 20t
