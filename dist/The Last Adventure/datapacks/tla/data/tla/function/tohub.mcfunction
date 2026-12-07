scoreboard players set @s s 0
scoreboard players set @s dead 0
attribute @s gravity base reset
stopsound @s record
effect clear @s
execute in overworld run spawnpoint @s 0 100 25 180 0
execute in overworld run tp @s 0.5 100 25.5 180 0
execute at @s run function tla:apart
