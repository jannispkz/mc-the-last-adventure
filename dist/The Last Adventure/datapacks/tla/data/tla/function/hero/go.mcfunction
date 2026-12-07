function tla:boss/stop
scoreboard players set #st g 8
scoreboard players set #stt g 0
time set 18000
execute as @a run function tla:sync
