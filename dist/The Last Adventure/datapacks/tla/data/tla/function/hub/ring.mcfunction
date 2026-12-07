scoreboard players add #bell g 1
execute if score #bell g matches 2 run title @a times 10 60 20
execute if score #bell g matches 2 run title @a subtitle {"text": "It can be heard above the clouds", "color": "gray"}
execute if score #bell g matches 2 run title @a title {"text": "The bell rings", "color": "gold"}
execute if score #bell g matches 2 run playsound block.bell.use master @a 0 108 0 10 0.5 1
execute if score #bell g matches 32 run playsound block.bell.use master @a 0 108 0 10 0.5 1
execute if score #bell g matches 62 run playsound block.bell.use master @a 0 108 0 10 0.5 1
execute if score #bell g matches 80 run playsound entity.ravager.roar master @a 0 108 0 10 0.5 1
execute if score #bell g matches 60.. run particle cloud 0 100 0 8 1 8 0.2 40 force
execute if score #bell g matches 110.. run function tla:boss/go
execute if score #bell g matches 110.. run scoreboard players set #bell g 0
