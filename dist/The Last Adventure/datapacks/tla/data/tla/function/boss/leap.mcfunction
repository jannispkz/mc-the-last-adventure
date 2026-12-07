scoreboard players add @s rt 1
execute at @e[tag=tgt,limit=1] run particle dust{color:[1.0,0.1,0.1],scale:2.5} ~ ~0.2 ~ 2.6 0 2.6 0 30 force
execute if score @s rt matches ..22 run tp @s ~ ~0.75 ~
execute at @s if score @s rt matches 4..22 unless entity @e[tag=tgt,distance=..1] positioned ~ 100 ~ unless entity @e[tag=tgt,distance=..1] facing entity @e[tag=tgt,limit=1] feet run function tla:boss/glide
execute at @s if score @s rt matches 25..33 run tp @s ~ ~-1.83 ~
execute at @s if score @s rt matches 34.. run function tla:boss/stomp
