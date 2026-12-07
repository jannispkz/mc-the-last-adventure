scoreboard players set #ws g 1
scoreboard players set #wt g 0
execute store result score #n g if entity @a
playsound event.raid.horn master @a 2000 103 0 60 1 1
execute if score #lv g matches 1 run function tla:arena/w1
execute if score #lv g matches 2 run function tla:arena/w2
execute if score #lv g matches 3 run function tla:arena/w3
execute if score #lv g matches 4 run function tla:arena/w4
execute if score #lv g matches 5 run function tla:arena/w5
execute if score #lv g matches 6 run function tla:arena/w6
execute if score #lv g matches 7 run function tla:arena/w7
execute if score #lv g matches 8 run function tla:arena/w8
