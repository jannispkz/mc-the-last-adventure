particle explosion_emitter ~ ~1 ~0.75 0 0 0 0 1 force
playsound entity.generic.explode master @a ~ ~ ~ 2 0.9 1
scoreboard players add @p boom 1
execute as @a run function tla:temple/put
title @a actionbar {"text": "BOOM! New minefield.", "color": "red"}
function tla:temple/r3/new
