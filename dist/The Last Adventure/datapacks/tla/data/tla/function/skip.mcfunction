scoreboard players set @a boss 0
execute if score #st g matches 7.. run return 0
tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":" took everybody straight to the Giant.","color":"gray"}]
execute if score #st g matches 1.. run function tla:leave
scoreboard players set #bell g 0
scoreboard players set #run g 1
function tla:boss/go
