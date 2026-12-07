execute as @a[tag=!tla] run function tla:join
scoreboard players enable @a hub
execute as @a[scores={hub=1..}] at @s run function tla:home
execute as @a[scores={s=0}] at @s run function tla:hub/player
execute as @a[scores={s=1}] at @s run function tla:dropper/player
execute as @a[scores={s=2}] at @s run function tla:bedroom/player
execute as @a[scores={s=3}] at @s run function tla:buttons/player
execute if entity @a[scores={s=3}] run function tla:buttons/tick
function tla:boss/tick
execute if score #run g matches 1 run scoreboard players add #time g 1
scoreboard players add #c g 1
execute if score #c g matches 20.. run function tla:second
