execute unless entity @a[scores={s=4},distance=..1.5] facing entity @p[scores={s=4}] feet run tp @s ^ ^ ^0.15 ~ ~
scoreboard players add @s rt 1
execute if score @s rt matches 40.. if entity @a[scores={s=4},distance=..2.2] run function tla:boss/clonehit
