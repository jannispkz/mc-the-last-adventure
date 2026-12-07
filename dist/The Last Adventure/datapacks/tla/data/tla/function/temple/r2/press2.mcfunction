function tla:temple/r2/on2
scoreboard players set #sc g 0
function tla:temple/r2/want
execute unless score #cur g matches 2 run return run function tla:temple/r2/wrong
scoreboard players add #ix g 1
execute if score #ix g = #len g run function tla:temple/r2/right
