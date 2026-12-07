scoreboard players add @s rt 1
execute if score @s rt matches 3 as @e[tag=rnew,distance=..30,limit=1,sort=nearest] at @s run tp @s ~ 100 ~
execute if score @s rt matches 3 as @e[tag=rnew,distance=..30,limit=1,sort=nearest] run tag @s remove rnew
particle dust{color:[1.0,0.1,0.1],scale:1.8} ~ ~0.2 ~ 1.3 0 1.3 0 14 force
execute if score @s rt matches 27.. run function tla:boss/crash
