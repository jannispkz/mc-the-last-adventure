scoreboard players set #c g 0
execute unless score #st g matches 5 unless score #st g matches 7..8 run effect give @a saturation 5 0 true
execute if score #st g matches 0..1 run effect give @a resistance 5 4 true
execute if score #st g matches 3..4 run effect give @a resistance 5 4 true
execute if score #st g matches 6 run effect give @a resistance 5 4 true
