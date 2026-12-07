execute if score #sc g matches 1 run function tla:temple/r2/pick
execute if score #sc g matches 1 if score #cur g matches 0 run function tla:temple/r2/on0
execute if score #sc g matches 9 if score #cur g matches 0 run function tla:temple/r2/off0
execute if score #sc g matches 1 if score #cur g matches 1 run function tla:temple/r2/on1
execute if score #sc g matches 9 if score #cur g matches 1 run function tla:temple/r2/off1
execute if score #sc g matches 1 if score #cur g matches 2 run function tla:temple/r2/on2
execute if score #sc g matches 9 if score #cur g matches 2 run function tla:temple/r2/off2
execute if score #sc g matches 1 if score #cur g matches 3 run function tla:temple/r2/on3
execute if score #sc g matches 9 if score #cur g matches 3 run function tla:temple/r2/off3
execute if score #sc g matches 12.. run scoreboard players add #ix g 1
execute if score #sc g matches 12.. run scoreboard players set #sc g 0
execute if score #ix g >= #len g run function tla:temple/r2/go
