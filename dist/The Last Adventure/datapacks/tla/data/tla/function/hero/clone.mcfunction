execute unless entity @a[scores={st=8},distance=..1.5] facing entity @p[scores={st=8}] feet run tp @s ^ ^ ^0.15 ~ ~
scoreboard players add @s rt 1
execute if score @s rt matches 40.. if entity @a[scores={st=8},distance=..2.2] run function tla:hero/clonehit
