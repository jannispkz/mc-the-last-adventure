kill @e[tag=tgt]
execute as @r[scores={fin=0}] at @s run summon marker ~ 100 ~ {Tags:["tgt","gb"]}
playsound entity.ravager.roar hostile @a 0 100 2000 4 0.7 1
title @a[scores={fin=0}] actionbar {"text": "He jumps! Get away, then jump over the shockwave!", "color": "yellow"}
