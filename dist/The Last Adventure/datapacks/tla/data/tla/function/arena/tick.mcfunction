scoreboard players add #wt g 1
execute as @a[scores={dead=1..,fin=0}] run function tla:died
scoreboard players set @a dead 0
execute as @e[tag=mob] at @s if entity @s[y=40,dy=52] run kill @s
execute if score #ws g matches 0 run return run function tla:arena/calm
execute unless entity @a[scores={fin=0}] run return run function tla:arena/lost
execute if score #wt g matches 1200 run effect give @e[tag=mob] glowing infinite 0 true
execute if score #wt g matches 10.. unless entity @e[tag=mob] run function tla:arena/clear
