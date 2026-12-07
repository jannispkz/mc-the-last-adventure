kill @e[tag=mob]
kill @e[type=vex]
scoreboard players set #ws g 0
scoreboard players set #wt g 0
title @a actionbar {"text": "Everybody is down. Same wave again.", "color": "red"}
playsound entity.wither.death master @a 2000 100 0 60 1.4 0.5
function tla:arena/revive
