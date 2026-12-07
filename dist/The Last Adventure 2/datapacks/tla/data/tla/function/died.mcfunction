scoreboard players set @s dead 0
scoreboard players add @s deaths 1
scoreboard players set @s fin 2
scoreboard players set @s rt 0
gamemode spectator @s
execute if entity @a[scores={fin=0}] run spectate @a[scores={fin=0},limit=1] @s
execute if entity @a[scores={fin=0}] run title @s actionbar {"text": "You are out. Your friend can still save this!", "color": "red"}
