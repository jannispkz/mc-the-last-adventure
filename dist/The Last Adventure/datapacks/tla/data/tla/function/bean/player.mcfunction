execute if score @s cp matches 0 if entity @s[y=-60,dy=120] run return run function tla:bean/fall
execute if score @s cp matches 0 positioned -999.5 74.0 -12.5 if entity @s[distance=..2.7,nbt={OnGround:1b}] run function tla:bean/cp1
execute if score @s cp matches 1 if entity @s[y=-60,dy=131] run return run function tla:bean/fall
execute if score @s cp matches 1 positioned -993.5 80.0 12.5 if entity @s[distance=..2.7,nbt={OnGround:1b}] run function tla:bean/cp2
execute if score @s cp matches 2 if entity @s[y=-60,dy=136] run return run function tla:bean/fall
execute if score @s cp matches 2 positioned -988.5 90.0 -6.5 if entity @s[distance=..2.7,nbt={OnGround:1b}] run function tla:bean/cp3
execute if score @s cp matches 3 if entity @s[y=-60,dy=147] run return run function tla:bean/fall
execute if score @s cp matches 3 positioned -1011.5 101.0 7.5 if entity @s[distance=..2.7,nbt={OnGround:1b}] run function tla:bean/cp4
execute if score @s cp matches 4 if entity @s[y=-60,dy=157] run return run function tla:bean/fall
execute if score @s cp matches 4 positioned -984.5 109.0 1.5 if entity @s[distance=..2.7,nbt={OnGround:1b}] run function tla:bean/cp5
