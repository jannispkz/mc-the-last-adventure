function tla:tohub
execute at @s run function tla:win
title @s times 5 50 15
title @s subtitle {"text": "Place the wool on the monument", "color": "gray"}
title @s title {"text": "The Dropper beaten!", "color": "aqua", "bold": true}
tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":" beat The Dropper!","color":"aqua"}]
execute if entity @a[scores={s=1}] run tellraw @a[scores={s=1}] ["", {"text": "Stuck or done? ", "color": "gray"}, {"text": "[Back to the hub]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}]
execute if score #won0 g matches 1 run return 0
scoreboard players set #won0 g 1
function tla:hub/give0
