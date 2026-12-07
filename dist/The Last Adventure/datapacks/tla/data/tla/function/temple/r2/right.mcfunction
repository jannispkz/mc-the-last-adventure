playsound entity.player.levelup master @a 0 60 -1100 3 1.4 1
scoreboard players add #rd g 1
execute if score #rd g matches 7.. run return run function tla:temple/next
title @a actionbar {"text": "Correct!", "color": "green"}
function tla:temple/r2/new
