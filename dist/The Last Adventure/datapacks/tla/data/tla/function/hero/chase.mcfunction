particle smoke ~ ~0.2 ~ 0.2 0.1 0.2 0.01 2
execute unless entity @a[scores={st=8},distance=..1.5] facing entity @p[scores={st=8}] feet run tp @s ^ ^ ^0.2 ~ ~
scoreboard players operation #q g = #bt g
scoreboard players operation #q g %= #20 g
execute if score #q g matches 0 if entity @a[scores={st=8},distance=..2.6] run function tla:hero/hit
