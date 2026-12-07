scoreboard players set #p2 g 1
scoreboard players add #pg g 1
kill @e[tag=page2]
playsound item.book.page_turn master @a ~ ~ ~ 1 0.8
playsound ambient.cave ambient @a ~ ~ ~ 1 1
title @a times 5 35 10
title @a subtitle ["",{"score":{"name":"#pg","objective":"g"},"color":"white"},{"text":" of 8 pages","color":"gray"}]
title @a title {"text": "", "color": "white"}
execute as @a[scores={fin=2}] run function tla:maze/back
execute if score #pg g matches 8.. run function tla:maze/open
