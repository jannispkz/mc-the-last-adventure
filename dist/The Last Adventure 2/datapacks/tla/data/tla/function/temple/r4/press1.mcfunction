setblock -2 61 -1316 stone_button[face=wall,facing=south]
scoreboard players add #d1 g 1
execute if score #d1 g matches 10.. run scoreboard players set #d1 g 1
playsound ui.button.click master @a -2 61 -1316 1 1.4
execute if score #d1 g matches 1 as @e[tag=dial1] run data merge entity @s {text:{text:"1",color:"gold",bold:true}}
execute if score #d1 g matches 2 as @e[tag=dial1] run data merge entity @s {text:{text:"2",color:"gold",bold:true}}
execute if score #d1 g matches 3 as @e[tag=dial1] run data merge entity @s {text:{text:"3",color:"gold",bold:true}}
execute if score #d1 g matches 4 as @e[tag=dial1] run data merge entity @s {text:{text:"4",color:"gold",bold:true}}
execute if score #d1 g matches 5 as @e[tag=dial1] run data merge entity @s {text:{text:"5",color:"gold",bold:true}}
execute if score #d1 g matches 6 as @e[tag=dial1] run data merge entity @s {text:{text:"6",color:"gold",bold:true}}
execute if score #d1 g matches 7 as @e[tag=dial1] run data merge entity @s {text:{text:"7",color:"gold",bold:true}}
execute if score #d1 g matches 8 as @e[tag=dial1] run data merge entity @s {text:{text:"8",color:"gold",bold:true}}
execute if score #d1 g matches 9 as @e[tag=dial1] run data merge entity @s {text:{text:"9",color:"gold",bold:true}}
