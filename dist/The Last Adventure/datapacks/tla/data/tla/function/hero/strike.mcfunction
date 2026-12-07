summon lightning_bolt ~ ~ ~
execute as @a[scores={st=8},distance=..2.6] run damage @s 5 lightning_bolt
kill @s
schedule function tla:hero/fire 3t
