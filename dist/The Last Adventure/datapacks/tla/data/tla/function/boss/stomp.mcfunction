scoreboard players set @s rt 0
execute at @s run tp @s ~ 100 ~
execute at @s run particle explosion_emitter ~ ~0.5 ~ 1.5 0 1.5 0 4 force
execute at @s run particle block{block_state:"minecraft:stone"} ~ ~0.5 ~ 4 0.3 4 0.3 300 force
execute at @s run playsound entity.generic.explode hostile @a ~ ~ ~ 4 0.6
execute at @s as @a[scores={fin=0},distance=..4.5] run damage @s 16 mob_attack by @e[tag=giant,limit=1]
execute at @s run summon marker ~ ~ ~ {Tags:["ring","gb"]}
execute if score #ph g matches 5 at @s run summon marker ~ ~ ~ {Tags:["ring","late","gb"]}
scoreboard players set @e[tag=ring,tag=!old] rt 30
scoreboard players set @e[tag=late,tag=!old] rt -60
tag @e[tag=ring] add old
kill @e[tag=tgt]
