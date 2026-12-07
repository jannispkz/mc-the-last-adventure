execute if entity @s[tag=open] run return 0
tag @s add open
fill ~-1 59 ~-0.25 ~0 59 ~0.75 smooth_quartz
execute if block ~-0.5 58 ~0.25 blue_wool run return run data merge entity @s {text:{text:"1",color:"#3355ff",bold:true}}
execute if block ~-0.5 58 ~0.25 lime_wool run return run data merge entity @s {text:{text:"2",color:"#118811",bold:true}}
execute if block ~-0.5 58 ~0.25 red_wool run return run data merge entity @s {text:{text:"3",color:"#dd2222",bold:true}}
execute if block ~-0.5 58 ~0.25 purple_wool run return run data merge entity @s {text:{text:"4",color:"#7722aa",bold:true}}
execute if block ~-0.5 58 ~0.25 orange_wool run return run data merge entity @s {text:{text:"5",color:"#aa5500",bold:true}}
execute if block ~-0.5 58 ~0.25 cyan_wool run return run data merge entity @s {text:{text:"6",color:"#118899",bold:true}}
execute if block ~-0.5 58 ~0.25 pink_wool run return run data merge entity @s {text:{text:"7",color:"black",bold:true}}
execute if block ~-0.5 58 ~0.25 brown_wool run return run data merge entity @s {text:{text:"8",color:"black",bold:true}}
execute as @e[tag=cell,tag=!open,distance=..2.95] at @s run function tla:temple/r3/open
