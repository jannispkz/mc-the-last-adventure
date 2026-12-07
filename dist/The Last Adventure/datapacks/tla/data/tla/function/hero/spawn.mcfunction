scoreboard players set #bs g 2
scoreboard players set #bt g 0
scoreboard players set #gone g 0
scoreboard players set #half g 0
execute store result score #max g if entity @a[scores={st=8}]
scoreboard players set #k g 160
scoreboard players operation #max g *= #k g
scoreboard players add #max g 220
summon mannequin 0.5 101 2992.5 {Tags:["hero","tlaboss"],NoGravity:1b,immovable:1b,profile:{properties:[{name:"textures",value:"eyJ0ZXh0dXJlcyI6IHsiU0tJTiI6IHsidXJsIjogImh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMmM2NWVkMjgyOWM4M2UxMTlhODBkZmIyMjIxNjQ0M2U4NzhlZjEwNjQ5YzRhMzU0Zjc0YmY0NWFkMDZiYzFhNyJ9fX0="}]},hide_description:1b,CustomName:{"text": "Herobrine", "color": "white"},attributes:[{id:"minecraft:name_tag_distance",base:0}],equipment:{mainhand:{id:"minecraft:diamond_pickaxe",count:1}}}
execute store result storage tla:boss max int 1 run scoreboard players get #max g
scoreboard players operation #cap g = #max g
scoreboard players add #cap g 150
execute store result storage tla:boss cap int 1 run scoreboard players get #cap g
function tla:hero/hp with storage tla:boss
bossbar set tla:hero players @a[scores={st=8}]
bossbar set tla:hero visible true
execute as @a[scores={st=8}] at @s run playsound minecraft:music_disc.pigstep record @s ~ ~ ~ 0.6 1 1
playsound entity.lightning_bolt.thunder master @a[scores={st=8}] 0 100 3000 4 1 1
scoreboard players operation #max0 g = #max g
scoreboard players operation #max0 g /= #2 g
