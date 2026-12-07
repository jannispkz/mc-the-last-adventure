execute if entity @s[y=-30,dy=30] if block ~ ~ ~ water run return run function tla:dropper/land
execute if entity @s[y=-200,dy=160] run return run function tla:dropper/splat
execute if score #lv g matches 1 if entity @s[y=-60,dy=206,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 2 if entity @s[y=-60,dy=236,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 3 if entity @s[y=-60,dy=246,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 4 if entity @s[y=-60,dy=256,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 5 if entity @s[y=-60,dy=266,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 6 if entity @s[y=-60,dy=276,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 7 if entity @s[y=-60,dy=286,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score #lv g matches 8 if entity @s[y=-60,dy=301,nbt={OnGround:1b}] run return run function tla:dropper/splat
