scoreboard players add #bz g 27
execute store result storage tla:rock x double 0.01 run scoreboard players get #bz g
function tla:temple/r5/move with storage tla:rock
scoreboard players operation #q g = #bz g
scoreboard players operation #q g %= #20 g
execute if score #q g matches ..3 at @e[tag=rock,limit=1] run playsound block.grindstone.use master @a ~ ~ ~ 2 0.5
execute if score #bz g matches 13800.. run function tla:temple/r5/reset
execute unless entity @a[tag=run] run function tla:temple/r5/reset
