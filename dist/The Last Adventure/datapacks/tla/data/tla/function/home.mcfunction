scoreboard players set @a hub 0
execute if score #st g matches 0 run return 0
tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":" called everybody back to the village.","color":"gray"}]
function tla:leave
