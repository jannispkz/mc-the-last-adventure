scoreboard players set @s dead 0
scoreboard players add @s deaths 1
effect give @s resistance 4 4 true
execute unless score #bs g matches 2 run return 0
execute store result score #h g run data get entity @e[tag=hero,limit=1] Health
scoreboard players add #h g 25
execute if score #h g > #cap g run scoreboard players operation #h g = #cap g
execute if score #h g matches 1.. store result entity @e[tag=hero,limit=1] Health float 1 run scoreboard players get #h g
tellraw @a {"text": "Herobrine feeds on your defeat. (+25 health)", "color": "red", "italic": true}
