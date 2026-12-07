execute store result score #m g if entity @e[tag=minion]
execute if score #m g matches 6.. run return 0
summon zombie ~4 101 ~ {Tags:["minion","tlaboss"],PersistenceRequired:1b,Health:12f,DeathLootTable:"minecraft:empty",equipment:{head:{id:"minecraft:carved_pumpkin",count:1}}}
summon skeleton ~-4 101 ~ {Tags:["minion","tlaboss"],PersistenceRequired:1b,Health:10f,DeathLootTable:"minecraft:empty",equipment:{head:{id:"minecraft:carved_pumpkin",count:1},mainhand:{id:"minecraft:bow",count:1}}}
