function tla:tohub
execute at @s run function tla:win
title @s times 5 50 15
title @s subtitle {"text": "Place the wool on the monument", "color": "gray"}
title @s title {"text": "The Floor Is Lava beaten!", "color": "gold", "bold": true}
tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":" beat The Floor Is Lava!","color":"gold"}]
execute if entity @a[scores={s=2}] run tellraw @a[scores={s=2}] ["", {"text": "Stuck or done? ", "color": "gray"}, {"text": "[Back to the hub]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}]
execute if score #won1 g matches 1 run return 0
scoreboard players set #won1 g 1
function tla:hub/give1
