scoreboard players add #bl g 1
execute if score #bl g matches 30 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1
execute if score #bl g matches 35 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1.2
execute if score #bl g matches 40 run function tla:bean/blue
execute if score #bl g matches 70 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1
execute if score #bl g matches 75 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1.2
execute if score #bl g matches 80.. run function tla:bean/red
execute as @a[scores={fin=0}] at @s run function tla:bean/player
execute unless entity @a[scores={fin=0}] run function tla:won3
