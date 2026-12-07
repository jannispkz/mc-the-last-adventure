execute if score #bt g matches 30 run playsound entity.warden.heartbeat master @a 0 100 1970 10 0.5 1
execute if score #bt g matches 50 run playsound entity.ravager.step master @a 0 100 1970 10 0.5 1
execute if score #bt g matches 50 run function tla:boss/spawn
execute if score #bt g matches 70 run tellraw @a [{"text":"Giant: ","color":"gold","bold":true},{"text":"Fee. Fi. Fo. Fum.","color":"white","bold":false}]
execute if score #bt g matches 115 run tellraw @a [{"text":"Giant: ","color":"gold","bold":true},{"text":"YOU TWO. You jumped on my bed. You put LAVA on my carpet.","color":"white","bold":false}]
execute if score #bt g matches 165 run tellraw @a [{"text":"Giant: ","color":"gold","bold":true},{"text":"And now you climb my beanstalk?","color":"white","bold":false}]
execute if score #bt g matches 50..170 as @e[tag=giant] at @s run tp @s ~ ~ ~0.2 0 0
execute if score #bt g matches 50..170 as @e[tag=giant] at @s if predicate {type:"minecraft:random_chance",chance:0.06} run playsound entity.ravager.step master @a ~ ~ ~ 5 0.5 1
execute if score #bt g matches 185 run playsound entity.ravager.roar master @a 0 100 2000 10 0.5 1
execute if score #bt g matches 200.. run function tla:boss/begin
