scoreboard players set #put0 g 1
scoreboard players add #put g 1
clear @a blue_wool
fill -6 100 0 -4 100 2 air replace blue_wool
setblock -5 101 1 blue_wool
summon firework_rocket -5 102 1 {LifeTime:20,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{explosions:[{shape:"large_ball",colors:[I;3949738],has_trail:true}]}}}}
particle end_rod -5 102 1 0.3 1 0.3 0.1 80 force
playsound block.beacon.activate master @a 0 100 0 2 1 1
playsound ui.toast.challenge_complete master @a 0 100 0 1 1 0.6
execute if score #put g matches 1 run time set 6000
execute if score #put g matches 2 run time set 12300
execute if score #put g matches 1 run title @a[scores={s=0}] actionbar {"text": "2 wools to go", "color": "yellow"}
execute if score #put g matches 2 run title @a[scores={s=0}] actionbar {"text": "1 wool to go. It is getting dark...", "color": "yellow"}
execute if score #put g matches 3 run function tla:hub/open
