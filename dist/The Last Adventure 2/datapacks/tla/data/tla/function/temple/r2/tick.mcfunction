scoreboard players add #sc g 1
execute if score #sm g matches 0 if score #sc g matches 25 unless score #rd g matches 6 run title @a title {"text": "Watch", "color": "gold"}
execute if score #sm g matches 0 if score #sc g matches 25 if score #rd g matches 6 run title @a subtitle {"text": "Last round: play it BACKWARDS", "color": "red"}
execute if score #sm g matches 0 if score #sc g matches 25 if score #rd g matches 6 run title @a title {"text": "Watch", "color": "gold"}
execute if score #sm g matches 0 if score #sc g matches 70.. run function tla:temple/r2/show
execute if score #sm g matches 1 run function tla:temple/r2/play
execute if score #sm g matches 2 run function tla:temple/r2/input
