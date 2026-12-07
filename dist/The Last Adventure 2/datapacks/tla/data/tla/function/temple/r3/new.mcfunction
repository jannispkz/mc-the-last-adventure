function tla:temple/r3/cover
tag @e[tag=cell] remove open
execute as @e[tag=cell] run data merge entity @s {text:""}
execute store result score #v g run random value 0..7
execute if score #v g matches 0 run function tla:temple/r3/v0
execute if score #v g matches 1 run function tla:temple/r3/v1
execute if score #v g matches 2 run function tla:temple/r3/v2
execute if score #v g matches 3 run function tla:temple/r3/v3
execute if score #v g matches 4 run function tla:temple/r3/v4
execute if score #v g matches 5 run function tla:temple/r3/v5
execute if score #v g matches 6 run function tla:temple/r3/v6
execute if score #v g matches 7 run function tla:temple/r3/v7
execute as @e[tag=first] at @s run function tla:temple/r3/open
