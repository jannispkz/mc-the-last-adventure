particle block{block_state:"minecraft:cobblestone"} ~ ~0.5 ~ 1.4 0.4 1.4 0.2 120 force
playsound entity.generic.explode hostile @a ~ ~ ~ 2 1.2
execute as @a[scores={fin=0},distance=..2.7] run damage @s 9 mob_attack
kill @e[tag=rockd,distance=..4]
kill @s
