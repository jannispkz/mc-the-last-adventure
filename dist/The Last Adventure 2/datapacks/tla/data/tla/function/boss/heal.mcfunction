execute store result score #gs g if entity @e[tag=goose]
execute store result score #hh g run data get entity @e[tag=giant,limit=1] Health
scoreboard players operation #hh g += #gs g
execute if score #hh g <= #cap g store result entity @e[tag=giant,limit=1] Health float 1 run scoreboard players get #hh g
