scoreboard players set #bs g 3
scoreboard players set #bt g 0
scoreboard players set #run g 2
execute unless score #t7 g matches 1.. run scoreboard players operation #t7 g = #stt g
bossbar set tla:giant visible false
kill @e[tag=gb,tag=!giant]
execute as @e[tag=giant] at @s run tp @s ~ 100 ~
effect clear @e[tag=giant]
kill @e[tag=giant]
stopsound @a record
title @a times 10 80 20
title @a subtitle {"text": "The bigger they are...", "color": "gray"}
title @a title {"text": "The Giant has fallen", "color": "gold", "bold": true}
playsound entity.ender_dragon.death master @a 0 100 2000 10 0.8 1
