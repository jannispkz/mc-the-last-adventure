execute if score #rd g matches 1 run scoreboard players set #len g 4
execute if score #rd g matches 2 run scoreboard players set #len g 5
execute if score #rd g matches 3 run scoreboard players set #len g 6
execute if score #rd g matches 4 run scoreboard players set #len g 7
execute if score #rd g matches 5 run scoreboard players set #len g 8
execute if score #rd g matches 6 run scoreboard players set #len g 5
scoreboard players set #sm g 0
scoreboard players set #sc g 0
scoreboard players set #ix g 0
execute store result score #q0 g run random value 0..3
execute store result score #q1 g run random value 1..3
scoreboard players operation #q1 g += #q0 g
scoreboard players operation #q1 g %= #4 g
execute store result score #q2 g run random value 1..3
scoreboard players operation #q2 g += #q1 g
scoreboard players operation #q2 g %= #4 g
execute store result score #q3 g run random value 1..3
scoreboard players operation #q3 g += #q2 g
scoreboard players operation #q3 g %= #4 g
execute store result score #q4 g run random value 1..3
scoreboard players operation #q4 g += #q3 g
scoreboard players operation #q4 g %= #4 g
execute store result score #q5 g run random value 1..3
scoreboard players operation #q5 g += #q4 g
scoreboard players operation #q5 g %= #4 g
execute store result score #q6 g run random value 1..3
scoreboard players operation #q6 g += #q5 g
scoreboard players operation #q6 g %= #4 g
execute store result score #q7 g run random value 1..3
scoreboard players operation #q7 g += #q6 g
scoreboard players operation #q7 g %= #4 g
function tla:temple/r2/off0
function tla:temple/r2/off1
function tla:temple/r2/off2
function tla:temple/r2/off3
