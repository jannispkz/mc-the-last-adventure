time set 18000
title @a times 10 60 20
title @a subtitle {"text": "Jump in. One last drop.", "color": "gray"}
title @a title {"text": "The monument opens", "color": "red"}
playsound entity.wither.spawn master @a 0 100 0 1 0.7 0.7
particle explosion 0 100 0 2 0.5 2 0 20 force
fill -2 99 -2 2 99 2 air replace tinted_glass
scoreboard players set #open g 1
