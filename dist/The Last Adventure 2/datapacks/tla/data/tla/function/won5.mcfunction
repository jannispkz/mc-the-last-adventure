execute unless score #done5 g matches 1 run scoreboard players operation #t5 g = #stt g
function tla:leave
title @a times 5 60 15
title @a subtitle {"text": "The bell glows a little brighter", "color": "gray"}
title @a title {"text": "The Colosseum beaten!", "color": "red", "bold": true}
execute as @a at @s run playsound ui.toast.challenge_complete master @s ~ ~ ~ 1 1 1
execute as @a at @s run particle totem_of_undying ~ ~1 ~ 0.5 1 0.5 0.4 120 force
execute if score #done5 g matches 1 run return 0
scoreboard players set #done5 g 1
scoreboard players add #done g 1
function tla:hub/lit5
