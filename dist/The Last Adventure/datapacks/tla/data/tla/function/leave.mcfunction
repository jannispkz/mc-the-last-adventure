execute if score #st g matches 1 run function tla:dropper/stop
execute if score #st g matches 2 run function tla:sky/stop
execute if score #st g matches 3 run function tla:bean/stop
execute if score #st g matches 4 run function tla:temple/stop
execute if score #st g matches 5 run function tla:arena/stop
execute if score #st g matches 6 run function tla:maze/stop
execute if score #st g matches 7 run function tla:boss/stop
execute if score #st g matches 8 run function tla:hero/stop
scoreboard players set #st g 0
execute as @a run function tla:sync
