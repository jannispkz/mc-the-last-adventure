execute unless entity @a[x=-11,y=59,z=-1111,dx=4,dy=2,dz=4] if score #on0 g matches 1 run function tla:temple/r2/off0
execute unless entity @a[x=-11,y=59,z=-1111,dx=4,dy=2,dz=4] run scoreboard players set #on0 g 0
execute if score #sm g matches 2 if entity @a[x=-11,y=59,z=-1111,dx=4,dy=2,dz=4] unless score #on0 g matches 1 run function tla:temple/r2/step0
execute unless entity @a[x=7,y=59,z=-1111,dx=4,dy=2,dz=4] if score #on1 g matches 1 run function tla:temple/r2/off1
execute unless entity @a[x=7,y=59,z=-1111,dx=4,dy=2,dz=4] run scoreboard players set #on1 g 0
execute if score #sm g matches 2 if entity @a[x=7,y=59,z=-1111,dx=4,dy=2,dz=4] unless score #on1 g matches 1 run function tla:temple/r2/step1
execute unless entity @a[x=-11,y=59,z=-1093,dx=4,dy=2,dz=4] if score #on2 g matches 1 run function tla:temple/r2/off2
execute unless entity @a[x=-11,y=59,z=-1093,dx=4,dy=2,dz=4] run scoreboard players set #on2 g 0
execute if score #sm g matches 2 if entity @a[x=-11,y=59,z=-1093,dx=4,dy=2,dz=4] unless score #on2 g matches 1 run function tla:temple/r2/step2
execute unless entity @a[x=7,y=59,z=-1093,dx=4,dy=2,dz=4] if score #on3 g matches 1 run function tla:temple/r2/off3
execute unless entity @a[x=7,y=59,z=-1093,dx=4,dy=2,dz=4] run scoreboard players set #on3 g 0
execute if score #sm g matches 2 if entity @a[x=7,y=59,z=-1093,dx=4,dy=2,dz=4] unless score #on3 g matches 1 run function tla:temple/r2/step3
execute if score #sm g matches 2 if score #sc g matches 160.. run function tla:temple/r2/wrong
