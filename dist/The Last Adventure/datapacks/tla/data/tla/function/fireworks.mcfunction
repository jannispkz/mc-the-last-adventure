scoreboard players add #end g 1
summon firework_rocket -12 104 -12 {LifeTime:25,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"large_ball",colors:[I;3949738,16777215],has_trail:true,has_twinkle:true}]}}}}
summon firework_rocket 12 104 -12 {LifeTime:30,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"star",colors:[I;16351261,16776960],has_trail:true,has_twinkle:true}]}}}}
summon firework_rocket 0 104 -20 {LifeTime:35,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"burst",colors:[I;8439583,16777215],has_trail:true,has_twinkle:true}]}}}}
summon firework_rocket -18 104 10 {LifeTime:28,FireworksItem:{id:"minecraft:firework_rocket",components:{"minecraft:fireworks":{flight_duration:1b,explosions:[{shape:"creeper",colors:[I;8439583,65280],has_trail:true,has_twinkle:true}]}}}}
execute if score #end g matches ..14 run schedule function tla:fireworks 30t
