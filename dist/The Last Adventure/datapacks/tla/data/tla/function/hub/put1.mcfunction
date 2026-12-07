scoreboard players set #put1 g 1
scoreboard players add #put g 1
clear @a orange_wool
fill -1 100 -6 1 100 -4 air replace orange_wool
setblock 0 101 -5 orange_wool
summon firework_rocket 0 102 -5 {LifeTime:20,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{explosions:[{shape:"large_ball",colors:[I;16351261],has_trail:true}]}}}}
particle end_rod 0 102 -5 0.3 1 0.3 0.1 80 force
playsound block.beacon.activate master @a 0 100 0 2 1 1
playsound ui.toast.challenge_complete master @a 0 100 0 1 1 0.6
execute if score #put g matches 1 run time set 6000
execute if score #put g matches 2 run time set 12300
execute if score #put g matches 1 run title @a[scores={s=0}] actionbar {"text": "2 wools to go", "color": "yellow"}
execute if score #put g matches 2 run title @a[scores={s=0}] actionbar {"text": "1 wool to go. It is getting dark...", "color": "yellow"}
execute if score #put g matches 3 run function tla:hub/open
