scoreboard players enable @a lava
execute as @a[scores={lava=1..}] run function tla:sky/lava
execute as @a at @s if entity @s[y=-200,dy=276] run function tla:sky/fell
execute as @a[x=18,y=102,z=1044,dx=4,dy=3,dz=4] run function tla:sky/beacon
