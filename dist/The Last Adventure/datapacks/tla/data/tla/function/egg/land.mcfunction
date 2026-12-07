summon firework_rocket ~ ~1 ~ {LifeTime:0,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{explosions:[{shape:"star",colors:[I;16766720,16777215],has_twinkle:true}]}}}}
particle end_rod ~ ~1 ~ 0.4 0.6 0.4 0.08 40 force
playsound entity.chicken.egg master @a ~ ~ ~ 2 0.6
kill @e[type=chicken,tag=!pet,tag=!goose,distance=..2]
execute store result score #eg g if entity @e[tag=pet]
execute if score #eg g matches ..5 run summon chicken ~ ~ ~ {Tags:["pet"],PersistenceRequired:1b,Glowing:1b,Health:16f,EggLayTime:2000000000,DeathLootTable:"minecraft:empty",CustomName:{"text": "Golden Goose", "color": "yellow"},attributes:[{id:"minecraft:scale",base:2},{id:"minecraft:max_health",base:16}]}
give @a[tag=eggback] egg[custom_data={golden:1b},enchantment_glint_override=true,custom_name={"text": "Golden Egg", "color": "gold", "italic": false},lore=[{"text": "You earned it. Go on, throw it.", "color": "gray"}]]
tag @a remove eggback
kill @s
