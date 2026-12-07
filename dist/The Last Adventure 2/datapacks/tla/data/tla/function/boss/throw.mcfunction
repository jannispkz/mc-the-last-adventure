execute as @a[scores={fin=0}] at @s run summon marker ~ 100 ~ {Tags:["rockm","gb"]}
execute as @a[scores={fin=0}] at @s run summon block_display ~ 126 ~ {Tags:["rockd","rnew","gb"],teleport_duration:24,block_state:{id:"minecraft:cobblestone"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-1.5f,0f,-1.5f],scale:[3f,3f,3f]}}
execute as @e[tag=giant] run swing @s mainhand
playsound entity.snowball.throw hostile @a 0 100 2000 5 0.4 1
