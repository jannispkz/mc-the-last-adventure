execute store result score #kc g if entity @a[scores={fin=0}]
scoreboard players operation #kc g *= #2 g
execute if score #kc g matches 7.. run scoreboard players set #kc g 6
execute store result score #m g if entity @e[tag=kid]
execute if score #m g >= #kc g run return 0
playsound entity.zombie.ambient hostile @a 0 100 2000 5 0.5 1
execute as @a[scores={fin=0}] at @s run function tla:boss/baby
execute if score #ph g matches 3.. as @a[scores={fin=0}] run function tla:boss/archer
