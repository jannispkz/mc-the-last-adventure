execute as @e[type=egg,tag=!gold,nbt={Item:{components:{"minecraft:custom_data":{golden:1b}}}}] at @s run function tla:egg/thrown
execute as @e[type=egg,tag=gold] at @s run tp @e[type=marker,tag=eggm,limit=1,sort=nearest] ~ ~ ~
execute as @e[type=marker,tag=eggm] at @s unless entity @e[type=egg,tag=gold,distance=..3] run function tla:egg/land
