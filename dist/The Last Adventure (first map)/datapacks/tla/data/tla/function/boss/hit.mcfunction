swing @s mainhand
playsound entity.player.attack.strong hostile @a ~ ~ ~ 1 0.8
execute as @a[scores={s=4},distance=..2.6] run damage @s 6 mob_attack by @e[tag=hero,limit=1]
