execute store result score #m g if entity @e[tag=kid]
execute if score #m g >= #kc g run return 0
summon zombie ~ 100 1976 {Tags:["kid","gb"],IsBaby:1b,PersistenceRequired:1b,CustomName:{"text": "Giant Baby", "color": "gold"},attributes:[{id:"minecraft:scale",base:2.2},{id:"minecraft:follow_range",base:60}],equipment:{head:{id:"minecraft:golden_helmet",count:1}}}
