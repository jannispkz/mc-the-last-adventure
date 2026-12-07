scoreboard players add #ph g 1
scoreboard players set #bt g 0
kill @e[tag=tgt]
data merge entity @e[tag=giant,limit=1] {Invulnerable:1b}
scoreboard players set @e[tag=giant] rt 0
tp @e[tag=giant] 0.5 100 1977.5 0 0
title @a times 5 60 15
title @a subtitle {"text": "Shoot the four golden geese on the pillars", "color": "yellow"}
title @a title {"text": "He is healing!", "color": "gold"}
playsound entity.evoker.prepare_summon master @a 0 100 2000 10 0.6 1
summon chicken -16.5 107 1991.5 {Tags:["goose","gb"],NoAI:1b,PersistenceRequired:1b,Glowing:1b,Health:16f,DeathLootTable:"minecraft:empty",CustomName:{"text": "Golden Goose", "color": "yellow"},attributes:[{id:"minecraft:scale",base:2},{id:"minecraft:max_health",base:16}]}
summon chicken 17.5 109 1991.5 {Tags:["goose","gb"],NoAI:1b,PersistenceRequired:1b,Glowing:1b,Health:16f,DeathLootTable:"minecraft:empty",CustomName:{"text": "Golden Goose", "color": "yellow"},attributes:[{id:"minecraft:scale",base:2},{id:"minecraft:max_health",base:16}]}
summon chicken -16.5 108 2011.5 {Tags:["goose","gb"],NoAI:1b,PersistenceRequired:1b,Glowing:1b,Health:16f,DeathLootTable:"minecraft:empty",CustomName:{"text": "Golden Goose", "color": "yellow"},attributes:[{id:"minecraft:scale",base:2},{id:"minecraft:max_health",base:16}]}
summon chicken 17.5 106 2011.5 {Tags:["goose","gb"],NoAI:1b,PersistenceRequired:1b,Glowing:1b,Health:16f,DeathLootTable:"minecraft:empty",CustomName:{"text": "Golden Goose", "color": "yellow"},attributes:[{id:"minecraft:scale",base:2},{id:"minecraft:max_health",base:16}]}
execute as @e[tag=goose] run data merge entity @s {Health:16f}
