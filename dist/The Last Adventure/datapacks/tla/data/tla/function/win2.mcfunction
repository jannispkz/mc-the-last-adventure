function tla:tohub
execute at @s run function tla:win
title @s times 5 50 15
title @s subtitle {"text": "Place the wool on the monument", "color": "gray"}
title @s title {"text": "Find The Button beaten!", "color": "green", "bold": true}
tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":" beat Find The Button!","color":"green"}]
execute if entity @a[scores={s=3}] run tellraw @a[scores={s=3}] ["", {"text": "Stuck or done? ", "color": "gray"}, {"text": "[Back to the hub]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}]
execute if score #won2 g matches 1 run return 0
scoreboard players set #won2 g 1
function tla:hub/give2
