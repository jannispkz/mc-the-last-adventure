execute as @a[scores={fin=0}] at @s run function tla:dropper/player
execute unless entity @a[scores={fin=0}] run function tla:dropper/next
