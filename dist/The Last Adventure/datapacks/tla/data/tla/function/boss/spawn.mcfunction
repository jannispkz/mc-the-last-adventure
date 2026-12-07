kill @e[tag=gb]
execute store result score #n g if entity @a
execute if score #n g matches 3.. run scoreboard players set #n g 2
scoreboard players set #max g 287
scoreboard players operation #max g *= #n g
scoreboard players add #max g 300
scoreboard players operation #cap g = #max g
scoreboard players add #cap g 150
summon giant 0.5 100 1963.5 {Tags:["giant","gb"],PersistenceRequired:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,DeathLootTable:"minecraft:empty",attributes:[{id:"minecraft:knockback_resistance",base:1}],equipment:{head:{id:"minecraft:golden_helmet",count:1}}}
effect give @e[tag=giant] resistance infinite 1 true
execute store result storage tla:boss cap int 1 run scoreboard players get #cap g
execute store result storage tla:boss max int 1 run scoreboard players get #max g
function tla:boss/hp with storage tla:boss
bossbar set tla:giant players @a
bossbar set tla:giant visible true
