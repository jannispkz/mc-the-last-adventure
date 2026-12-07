scoreboard players add @s fall 1
function tla:temple/put
function tla:temple/r1/lay
execute at @s run playsound entity.generic.burn player @s ~ ~ ~ 1 1
execute store result score #n g if entity @a
execute if score #n g matches 1 run return run function tla:temple/r1/redo
execute if entity @a[x=0,y=59,z=-1000,dx=20,dy=6,dz=26] run return run function tla:temple/r1/redo
function tla:temple/r1/roll
title @a actionbar {"text": "The path has changed!", "color": "gold"}
