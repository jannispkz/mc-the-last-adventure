kill @e[tag=gb,tag=!giant]
scoreboard players set @e[tag=giant] rt 0
execute if score #ph g matches 2 run scoreboard players set #ph g 1
execute if score #ph g matches 4 run scoreboard players set #ph g 3
execute if score #ph g matches 5 run function tla:boss/floor
execute if score #ph g matches 5 run scoreboard players set #ph g 3
scoreboard players set #k g 100
execute if score #ph g matches 3 run scoreboard players set #k g 66
scoreboard players operation #hh g = #max g
scoreboard players operation #hh g *= #k g
scoreboard players operation #hh g /= #100 g
scoreboard players add #hh g 150
execute store result entity @e[tag=giant,limit=1] Health float 1 run scoreboard players get #hh g
data merge entity @e[tag=giant,limit=1] {Invulnerable:0b}
tp @e[tag=giant] 0.5 100 1977.5 0 0
scoreboard players set #bt g 0
execute as @a run function tla:boss/revive
title @a times 5 50 15
title @a subtitle {"text": "The Giant laughs and heals up", "color": "gray"}
title @a title {"text": "Squashed", "color": "red"}
