playsound entity.zombie.break_wooden_door block @a ~ ~ ~ 0.7 0.6
execute as @e[tag=tile,distance=..2.6,limit=1,sort=nearest] at @s run fill ~-1 ~-2 ~-1 ~1 ~-1 ~1 air destroy
kill @e[type=item]
