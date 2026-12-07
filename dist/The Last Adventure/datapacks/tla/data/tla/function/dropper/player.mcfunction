execute if entity @s[y=-30,dy=30] if block ~ ~ ~ water run return run function tla:dropper/next
execute if entity @s[y=-200,dy=160] run return run function tla:dropper/splat
execute if score @s lv matches 1 if entity @s[y=-60,dy=191,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score @s lv matches 2 if entity @s[y=-60,dy=221,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score @s lv matches 3 if entity @s[y=-60,dy=241,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score @s lv matches 4 if entity @s[y=-60,dy=256,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score @s lv matches 5 if entity @s[y=-60,dy=271,nbt={OnGround:1b}] run return run function tla:dropper/splat
execute if score @s lv matches 6 if entity @s[y=-60,dy=296,nbt={OnGround:1b}] run return run function tla:dropper/splat
