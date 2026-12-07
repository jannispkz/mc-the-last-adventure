execute as @a[scores={fin=2}] run function tla:arena/back
scoreboard players set @a fin 0
execute as @a run function tla:arena/kit
effect give @a instant_health 1 4 true
effect give @a saturation 2 4 true
