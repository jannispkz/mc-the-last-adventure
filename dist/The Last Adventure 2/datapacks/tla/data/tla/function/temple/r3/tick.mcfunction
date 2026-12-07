execute as @a[x=0,y=59,z=-1200,dx=17,dy=5,dz=25,nbt={OnGround:1b}] at @s positioned ~ 60.02 ~-0.75 as @e[tag=cell,tag=!open,distance=..1.45,limit=1,sort=nearest] at @s run function tla:temple/r3/step
execute store result score #n g if entity @a
execute store result score #m g if entity @a[x=0,y=59,z=-1173,dx=17,dy=8,dz=8]
execute if score #m g = #n g run function tla:temple/next
