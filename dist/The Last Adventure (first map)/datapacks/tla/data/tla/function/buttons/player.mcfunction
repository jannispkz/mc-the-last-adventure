scoreboard players add @s rt 1
execute if score @s lv matches 1 if score @s rt matches 900 run tellraw @s {"text": "Hint: Art is a lie.", "color": "gray", "italic": true}
execute if score @s lv matches 2 if score @s rt matches 900 run tellraw @s {"text": "Hint: Birds put their houses up high.", "color": "gray", "italic": true}
execute if score @s lv matches 3 if score @s rt matches 900 run tellraw @s {"text": "Hint: Birch people know what birch looks like.", "color": "gray", "italic": true}
execute if score @s lv matches 4 if score @s rt matches 900 run tellraw @s {"text": "Hint: It is. But the real one is on top of it.", "color": "gray", "italic": true}
execute if entity @s[y=-200,dy=250] run function tla:buttons/go
