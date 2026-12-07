scoreboard players set #bs g 2
scoreboard players set #bt g 0
data merge entity @e[tag=giant,limit=1] {Invulnerable:0b}
execute as @a at @s run playsound minecraft:music_disc.otherside record @s ~ ~ ~ 0.5 1 1
