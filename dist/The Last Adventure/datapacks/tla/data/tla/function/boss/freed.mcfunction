scoreboard players add #ph g 1
scoreboard players set #bt g 0
kill @e[tag=kid]
data merge entity @e[tag=giant,limit=1] {Invulnerable:0b}
playsound entity.ravager.stunned master @a 0 100 2000 10 0.5 1
title @a times 5 40 15
title @a subtitle {"text": "Hit him!", "color": "yellow"}
title @a title {"text": "The geese are free", "color": "gold"}
execute as @a[scores={fin=2}] run function tla:boss/revive
execute as @a run function tla:boss/kit
effect give @a instant_health 1 4 true
execute if score #ph g matches 5 run function tla:boss/shrink
