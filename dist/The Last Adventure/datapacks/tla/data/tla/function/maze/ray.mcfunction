execute if entity @e[tag=slim,distance=..3.1] run return run scoreboard players set #seen g 1
execute unless block ~ ~ ~ #air unless block ~ ~ ~ light run return 0
scoreboard players add #ray g 1
execute if score #ray g matches 60.. run return 0
execute positioned ^ ^ ^0.5 run function tla:maze/ray
