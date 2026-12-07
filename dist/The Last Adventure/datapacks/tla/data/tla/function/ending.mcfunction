execute if score #st g matches 8 unless score #t8 g matches 1.. run function tla:hero/time
function tla:leave
scoreboard players set #end g 0
execute as @a at @s run playsound minecraft:music_disc.wait record @s ~ ~ ~ 0.6 1 1
title @a times 10 90 30
title @a subtitle {"text": "Thanks for playing", "color": "gray"}
title @a title {"text": "You beat the map!", "color": "gold", "bold": true}
tellraw @a {"text": " ", "color": "white"}
scoreboard players operation #x g = #time g
function tla:clock
tellraw @a ["",{"text":"THE LAST ADVENTURE ","color":"gold","bold":true},{"text":"finished in ","color":"gray"},{"score":{"name":"#min","objective":"g"},"color":"yellow"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"yellow"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t1 g
function tla:clock
tellraw @a ["",{"text":"  The Dropper: ","color":"aqua"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t2 g
function tla:clock
tellraw @a ["",{"text":"  SkyBlock: ","color":"green"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t3 g
function tla:clock
tellraw @a ["",{"text":"  The Beanstalk: ","color":"dark_green"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t4 g
function tla:clock
tellraw @a ["",{"text":"  The Temple: ","color":"gold"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t5 g
function tla:clock
tellraw @a ["",{"text":"  The Colosseum: ","color":"red"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t6 g
function tla:clock
tellraw @a ["",{"text":"  The Labyrinth: ","color":"dark_purple"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t7 g
function tla:clock
tellraw @a ["",{"text":"  The Giant: ","color":"gold"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
scoreboard players operation #x g = #t8 g
function tla:clock
tellraw @a ["",{"text":"  Herobrine: ","color":"red"},{"score":{"name":"#min","objective":"g"},"color":"white"},{"text":" min ","color":"gray"},{"score":{"name":"#sec","objective":"g"},"color":"white"},{"text":" sec","color":"gray"}]
execute as @a run tellraw @a ["",{"selector":"@s","color":"yellow"},{"text":":  ","color":"gray"},{"score":{"name":"@s","objective":"splat"},"color":"aqua"},{"text":" splats, ","color":"gray"},{"score":{"name":"@s","objective":"fall"},"color":"green"},{"text":" falls, ","color":"gray"},{"score":{"name":"@s","objective":"boom"},"color":"gold"},{"text":" mines, ","color":"gray"},{"score":{"name":"@s","objective":"deaths"},"color":"red"},{"text":" deaths","color":"gray"}]
give @a egg[custom_data={golden:1b},enchantment_glint_override=true,custom_name={"text": "Golden Egg", "color": "gold", "italic": false},lore=[{"text": "You earned it. Go on, throw it.", "color": "gray"}]]
schedule function tla:fireworks 20t
