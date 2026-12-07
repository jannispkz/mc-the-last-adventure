scoreboard players set #bz g -1600
scoreboard players set #rl g 0
kill @e[tag=rock]
tag @a remove run
summon block_display -14 63.4 -1399.5 {Tags:["rock","tpl"],teleport_duration:2,block_state:{id:"minecraft:cobblestone"},transformation:{left_rotation:{angle:0f,axis:[0f,0f,1f]},right_rotation:[0f,0f,0f,1f],translation:[-3.1000f,-3.1000f,-3.3f],scale:[6.2f,6.2f,6.6f]}}
summon block_display -14 63.4 -1399.5 {Tags:["rock","tpl"],teleport_duration:2,block_state:{id:"minecraft:mossy_cobblestone"},transformation:{left_rotation:{angle:0.5236f,axis:[0f,0f,1f]},right_rotation:[0f,0f,0f,1f],translation:[-1.1347f,-4.2347f,-3.3f],scale:[6.2f,6.2f,6.6f]}}
summon block_display -14 63.4 -1399.5 {Tags:["rock","tpl"],teleport_duration:2,block_state:{id:"minecraft:cobblestone"},transformation:{left_rotation:{angle:1.0472f,axis:[0f,0f,1f]},right_rotation:[0f,0f,0f,1f],translation:[1.1347f,-4.2347f,-3.3f],scale:[6.2f,6.2f,6.6f]}}
tellraw @a {"text": "Step over the red line when everybody is ready. Then run.", "color": "gold", "italic": true}
