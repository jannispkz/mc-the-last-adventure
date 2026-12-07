scoreboard players set #st g 7
scoreboard players set #stt g 0
scoreboard players set #bs g 1
scoreboard players set #bt g 0
scoreboard players set #ph g 1
time set 13200
kill @e[tag=gb]
fill -2 100 2023 2 102 2027 air
execute as @a run function tla:sync
