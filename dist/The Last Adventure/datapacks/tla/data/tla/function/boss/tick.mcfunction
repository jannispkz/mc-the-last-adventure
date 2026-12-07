scoreboard players add #bt g 1
execute as @a at @s if entity @s[y=-200,dy=296] run function tla:boss/fell
execute as @a[scores={dead=1..,fin=0}] run function tla:died
scoreboard players set @a dead 0
execute if score #bs g matches 1 run return run function tla:boss/intro
execute if score #bs g matches 2 run return run function tla:boss/fight
execute if score #bs g matches 3 run function tla:boss/outro
