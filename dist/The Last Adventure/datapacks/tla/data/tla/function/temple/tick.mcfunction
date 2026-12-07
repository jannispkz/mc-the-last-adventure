scoreboard players add #tw g 1
execute if score #tw g matches ..30 run return 0
execute if score #tw g matches 31 if score #lv g matches 1 run function tla:temple/r1/init
execute if score #tw g matches 31 if score #lv g matches 2 run function tla:temple/r2/init
execute if score #tw g matches 31 if score #lv g matches 3 run function tla:temple/r3/init
execute if score #tw g matches 31 if score #lv g matches 4 run function tla:temple/r4/init
execute if score #tw g matches 31 if score #lv g matches 5 run function tla:temple/r5/init
execute if score #tw g matches 31 run return 0
execute if score #lv g matches 1 run return run function tla:temple/r1/tick
execute if score #lv g matches 2 run return run function tla:temple/r2/tick
execute if score #lv g matches 3 run return run function tla:temple/r3/tick
execute if score #lv g matches 4 run return run function tla:temple/r4/tick
execute if score #lv g matches 5 run return run function tla:temple/r5/tick
