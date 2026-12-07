execute unless entity @a[scores={fin=0},distance=..2.2] facing entity @p[scores={fin=0}] feet rotated ~ 0 run tp @s ^ ^ ^0.17 ~ ~
execute if score #ph g matches 5 unless entity @a[scores={fin=0},distance=..2.2] facing entity @p[scores={fin=0}] feet rotated ~ 0 run tp @s ^ ^ ^0.23 ~ ~
scoreboard players operation #q g = #bt g
scoreboard players operation #q g %= #20 g
execute if score #q g matches 0 run playsound entity.ravager.step hostile @a ~ ~ ~ 3 0.5
execute if score #q g matches 10 if entity @a[scores={fin=0},distance=..4.6] run function tla:boss/kick
