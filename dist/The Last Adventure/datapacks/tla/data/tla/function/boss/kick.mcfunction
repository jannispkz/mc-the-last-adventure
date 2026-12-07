swing @s mainhand
playsound entity.player.attack.knockback hostile @a ~ ~ ~ 2 0.5
particle sweep_attack ~ ~1.5 ~ 2 0.5 2 0 12 force
execute as @a[scores={fin=0},distance=..4.6] run damage @s 10 mob_attack by @e[tag=giant,limit=1]
