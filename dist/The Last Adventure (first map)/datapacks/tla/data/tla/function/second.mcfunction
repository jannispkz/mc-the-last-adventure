scoreboard players set #c g 0
execute as @a[scores={s=0..3}] run effect give @s saturation 5 0 true
execute as @a[scores={s=0..3}] run effect give @s resistance 5 4 true
execute as @a[scores={s=2}] run effect give @s fire_resistance 5 0 true
execute if score #won0 g matches 1 unless score #put0 g matches 1 run function tla:hub/lost0
execute if score #won1 g matches 1 unless score #put1 g matches 1 run function tla:hub/lost1
execute if score #won2 g matches 1 unless score #put2 g matches 1 run function tla:hub/lost2
