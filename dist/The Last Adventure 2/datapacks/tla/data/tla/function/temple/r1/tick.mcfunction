execute as @a[x=0,y=59,z=-1000,dx=20,dy=6,dz=26,gamemode=!spectator] at @s positioned ~ 60 ~ if block ~ ~-2 ~ coal_block run function tla:temple/r1/trap
execute as @a[x=0,y=59,z=-1000,dx=20,dy=6,dz=26,gamemode=!spectator] at @s if block ~ 59 ~ #air positioned ~-0.3 60 ~-0.3 if block ~ ~-2 ~ coal_block run function tla:temple/r1/trap
execute as @a[x=0,y=59,z=-1000,dx=20,dy=6,dz=26,gamemode=!spectator] at @s if block ~ 59 ~ #air positioned ~-0.3 60 ~0.3 if block ~ ~-2 ~ coal_block run function tla:temple/r1/trap
execute as @a[x=0,y=59,z=-1000,dx=20,dy=6,dz=26,gamemode=!spectator] at @s if block ~ 59 ~ #air positioned ~0.3 60 ~-0.3 if block ~ ~-2 ~ coal_block run function tla:temple/r1/trap
execute as @a[x=0,y=59,z=-1000,dx=20,dy=6,dz=26,gamemode=!spectator] at @s if block ~ 59 ~ #air positioned ~0.3 60 ~0.3 if block ~ ~-2 ~ coal_block run function tla:temple/r1/trap
execute as @a at @s if entity @s[y=-60,dy=111] run function tla:temple/r1/fell
execute store result score #n g if entity @a
execute store result score #m g if entity @a[x=-14,y=59,z=-972,dx=35,dy=10,dz=12]
execute if score #m g = #n g run function tla:temple/next
