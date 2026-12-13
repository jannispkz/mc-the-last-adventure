execute unless entity @a run return 0
execute as @a unless score @s st = #st g run function tla:sync
scoreboard players enable @a hub
execute as @a[scores={hub=1..}] run function tla:home
scoreboard players enable @a boss
execute as @a[scores={boss=1..}] run function tla:skip
execute if score #st g matches 0 run function tla:hub/tick
execute if score #st g matches 1 run function tla:dropper/tick
execute if score #st g matches 2 run function tla:sky/tick
execute if score #st g matches 3 run function tla:bean/tick
execute if score #st g matches 4 run function tla:temple/tick
execute if score #st g matches 5 run function tla:arena/tick
execute if score #st g matches 6 run function tla:maze/tick
execute if score #st g matches 7 run function tla:boss/tick
execute if score #st g matches 8 run function tla:hero/tick
execute if score #run g matches 1 run scoreboard players add #time g 1
execute if score #st g matches 1.. run scoreboard players add #stt g 1
scoreboard players add #c g 1
execute if score #c g matches 20.. run function tla:second
function tla:egg/tick
