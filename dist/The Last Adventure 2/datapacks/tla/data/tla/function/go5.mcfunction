scoreboard players set #st g 5
scoreboard players set #run g 1
scoreboard players set #stt g 0
scoreboard players set #lv g 1
function tla:arena/init
execute as @a run function tla:sync
tellraw @a ["", {"text": "Want to leave? ", "color": "gray"}, {"text": "[Everybody back to the village]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}]
title @a times 5 60 15
title @a subtitle {"text": "Eight waves. Watch each other's back.", "color": "gray"}
title @a title {"text": "The Colosseum", "color": "red", "bold": true}
execute as @a at @s run playsound minecraft:music_disc.pigstep record @s ~ ~ ~ 0.4 1 1
