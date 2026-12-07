execute if entity @s[x=-24,y=100,z=-1,dx=0,dy=3,dz=2] run return run function tla:dropper/enter
execute if entity @s[x=-1,y=100,z=-24,dx=2,dy=3,dz=0] run return run function tla:bedroom/enter
execute if entity @s[x=24,y=100,z=-1,dx=0,dy=3,dz=2] run return run function tla:buttons/enter
execute if entity @s[x=-3,y=60,z=-3,dx=6,dy=34,dz=6] if score #open g matches 1 run return run function tla:boss/enter
execute if entity @s[y=-200,dy=285] run function tla:hub/fell
execute unless score #put0 g matches 1 if block -5 101 1 blue_wool run function tla:hub/put0
execute unless score #put0 g matches 1 if block -4 100 1 blue_wool run function tla:hub/put0
execute unless score #put0 g matches 1 if block -6 100 1 blue_wool run function tla:hub/put0
execute unless score #put0 g matches 1 if block -5 100 2 blue_wool run function tla:hub/put0
execute unless score #put0 g matches 1 if block -5 100 0 blue_wool run function tla:hub/put0
execute unless score #put1 g matches 1 if block 0 101 -5 orange_wool run function tla:hub/put1
execute unless score #put1 g matches 1 if block 1 100 -5 orange_wool run function tla:hub/put1
execute unless score #put1 g matches 1 if block -1 100 -5 orange_wool run function tla:hub/put1
execute unless score #put1 g matches 1 if block 0 100 -4 orange_wool run function tla:hub/put1
execute unless score #put1 g matches 1 if block 0 100 -6 orange_wool run function tla:hub/put1
execute unless score #put2 g matches 1 if block 5 101 1 lime_wool run function tla:hub/put2
execute unless score #put2 g matches 1 if block 6 100 1 lime_wool run function tla:hub/put2
execute unless score #put2 g matches 1 if block 4 100 1 lime_wool run function tla:hub/put2
execute unless score #put2 g matches 1 if block 5 100 2 lime_wool run function tla:hub/put2
execute unless score #put2 g matches 1 if block 5 100 0 lime_wool run function tla:hub/put2
