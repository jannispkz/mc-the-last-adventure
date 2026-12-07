execute store result score #m g if entity @e[tag=kid]
execute if score #m g matches 6.. run return 0
playsound entity.zombie.ambient hostile @a 0 100 2000 5 0.5 1
execute as @a[scores={fin=0}] at @s run summon zombie ~ 100 1976 {Tags:["kid","gb"],IsBaby:1b,PersistenceRequired:1b,CustomName:{"text": "Giant Baby", "color": "gold"},attributes:[{id:"minecraft:scale",base:2.2},{id:"minecraft:follow_range",base:60}],equipment:{head:{id:"minecraft:golden_helmet",count:1}}}
execute if score #ph g matches 3.. as @a[scores={fin=0}] run summon skeleton 6 100 1976 {Tags:["kid","gb"],PersistenceRequired:1b,attributes:[{id:"minecraft:follow_range",base:60}],equipment:{head:{id:"minecraft:golden_helmet",count:1},mainhand:{id:"minecraft:bow",count:1}}}
