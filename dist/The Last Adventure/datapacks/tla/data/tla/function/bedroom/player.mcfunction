execute if entity @s[y=0,dy=60.6] run return run function tla:bedroom/lava
execute positioned -994 92 48 if entity @s[distance=..2.2] run return run function tla:win1
execute if score @s cp matches ..0 positioned -941 65 27 if entity @s[distance=..2.6,nbt={OnGround:1b}] run function tla:bedroom/cp1
execute if score @s cp matches ..1 positioned -971.5 74 10.5 if entity @s[distance=..2.6,nbt={OnGround:1b}] run function tla:bedroom/cp2
execute if score @s cp matches ..2 positioned -997.5 81 22.5 if entity @s[distance=..2.6,nbt={OnGround:1b}] run function tla:bedroom/cp3
execute if score @s cp matches ..3 positioned -981.5 88 45.5 if entity @s[distance=..2.6,nbt={OnGround:1b}] run function tla:bedroom/cp4
