scoreboard players add @s rt 4
execute if score @s rt matches ..29 run return 0
execute if score @s rt matches 420.. run return run kill @s
execute store result storage tla:ring r double 0.1 run scoreboard players get @s rt
scoreboard players operation #ra g = @s rt
scoreboard players remove #ra g 6
execute store result storage tla:ring a double 0.1 run scoreboard players get #ra g
scoreboard players add #ra g 12
execute store result storage tla:ring b double 0.1 run scoreboard players get #ra g
function tla:boss/wave with storage tla:ring
