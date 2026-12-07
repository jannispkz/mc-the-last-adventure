scoreboard players set #bs g 3
scoreboard players set #bt g 0
scoreboard players set #run g 2
bossbar set tla:hero visible false
execute at @e[tag=hero] run particle explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
execute at @e[tag=hero] run particle end_rod ~ ~1 ~ 0.5 1 0.5 0.3 200 force
kill @e[tag=tlaboss]
stopsound @a[scores={s=4}] record
title @a[scores={s=4}] times 10 80 20
title @a[scores={s=4}] subtitle {"text": "for real this time", "color": "gray"}
title @a[scores={s=4}] title {"text": "Removed Herobrine", "color": "white", "bold": true}
playsound entity.ender_dragon.death master @a[scores={s=4}] 0 100 2000 4 1 1
