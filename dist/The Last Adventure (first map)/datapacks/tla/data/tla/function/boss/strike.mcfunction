summon lightning_bolt ~ ~ ~
execute as @a[scores={s=4},distance=..2.6] run damage @s 5 lightning_bolt
kill @s
schedule function tla:boss/fire 3t
