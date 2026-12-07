scoreboard players set #rl g 1
scoreboard players set #bz g -1600
tag @a[scores={fin=0}] add run
title @a[scores={fin=0}] title {"text": "RUN!", "color": "red", "bold": true}
playsound entity.ravager.roar master @a 0 60 -1400 3 0.6 1
