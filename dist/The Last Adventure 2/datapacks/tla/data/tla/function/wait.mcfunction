scoreboard players set @s fin 1
execute unless entity @a[scores={fin=0}] run return 0
gamemode spectator @s
spectate @a[scores={fin=0},limit=1] @s
title @s actionbar {"text": "You made it! Waiting for your friend...", "color": "yellow"}
