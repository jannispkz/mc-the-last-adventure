execute store result score #m g if entity @e[tag=kid]
execute if score #m g >= #kc g run return 0
summon skeleton 6 100 1976 {Tags:["kid","gb"],PersistenceRequired:1b,attributes:[{id:"minecraft:follow_range",base:60}],equipment:{head:{id:"minecraft:golden_helmet",count:1},mainhand:{id:"minecraft:bow",count:1}}}
