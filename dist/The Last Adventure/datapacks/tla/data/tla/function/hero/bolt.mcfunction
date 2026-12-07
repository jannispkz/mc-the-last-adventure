scoreboard players add @s rt 1
particle dust{color:[1.0,0.1,0.1],scale:1.5} ~ ~0.2 ~ 1.1 0 1.1 0 12 force
execute if score @s rt matches 24.. run function tla:hero/strike
