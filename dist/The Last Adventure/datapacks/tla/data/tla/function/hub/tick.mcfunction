execute if score #done1 g matches 1 if block 7 102 4 redstone_lamp run function tla:hub/glow1
execute if score #done2 g matches 1 if block 0 102 8 redstone_lamp run function tla:hub/glow2
execute if score #done3 g matches 1 if block -7 102 4 redstone_lamp run function tla:hub/glow3
execute if score #done4 g matches 1 if block -7 102 -4 redstone_lamp run function tla:hub/glow4
execute if score #done5 g matches 1 if block 0 102 -8 redstone_lamp run function tla:hub/glow5
execute if score #done6 g matches 1 if block 7 102 -4 redstone_lamp run function tla:hub/glow6
execute if entity @a[x=-28,y=100,z=3,dx=0,dy=3,dz=2] run return run function tla:go1
execute if entity @a[x=-22,y=100,z=-17,dx=2,dy=3,dz=0] run return run function tla:go2
execute if entity @a[x=-8,y=100,z=-27,dx=2,dy=3,dz=0] run return run function tla:go3
execute if entity @a[x=20,y=100,z=-17,dx=2,dy=3,dz=0] run return run function tla:go4
execute if entity @a[x=28,y=100,z=3,dx=0,dy=3,dz=2] run return run function tla:go5
execute if entity @a[x=6,y=100,z=-27,dx=2,dy=3,dz=0] run return run function tla:go6
execute as @a at @s if entity @s[y=-200,dy=286] run tp @s 0.5 100 27.5 180 0
execute if score #bell g matches 1.. run return run function tla:hub/ring
execute if score #done g matches 6.. if entity @a[x=-2,y=99,z=-2,dx=4,dy=3,dz=4] run scoreboard players set #bell g 1
