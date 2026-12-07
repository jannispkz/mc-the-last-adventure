execute if score #done g matches 1..5 run tellraw @a ["",{"text":"Lights on: ","color":"gray"},{"score":{"name":"#done","objective":"g"},"color":"yellow"},{"text":" of 6","color":"gray"}]
execute if score #done g matches 6 run time set 12800
execute if score #done g matches 6 run tellraw @a {"text": "All six lights burn. Stand under the great bell to ring it.", "color": "gold"}
