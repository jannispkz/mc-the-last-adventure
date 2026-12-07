execute unless score @s splat matches 0.. run function tla:new
scoreboard players operation @s st = #st g
scoreboard players set @s fin 0
scoreboard players set @s fail 0
scoreboard players set @s cp 0
scoreboard players set @s rt 0
scoreboard players set @s dead 0
function tla:clean
execute if score #st g matches 0 run function tla:hub/put
execute if score #st g matches 1 run function tla:dropper/put
execute if score #st g matches 2 run function tla:sky/put
execute if score #st g matches 3 run function tla:bean/put
execute if score #st g matches 4 run function tla:temple/put
execute if score #st g matches 5 run function tla:arena/put
execute if score #st g matches 6 run function tla:maze/put
execute if score #st g matches 7 run function tla:boss/put
execute if score #st g matches 8 run function tla:hero/put
execute at @s run function tla:apart
