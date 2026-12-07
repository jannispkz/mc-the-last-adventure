particle end_rod 3026.5 84 26.5 0.4 5 0.4 0.02 10 force
execute as @a[scores={fin=0},x=3025,y=79,z=25,dx=2,dy=3,dz=2] run function tla:maze/safe
execute unless entity @a[scores={fin=0}] if entity @a[scores={fin=1}] run function tla:won6
