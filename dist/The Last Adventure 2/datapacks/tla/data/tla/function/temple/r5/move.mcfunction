$execute positioned $(x) 63.4 -1399.5 as @e[tag=rock] run tp @s ~ ~ ~
$execute positioned $(x) 56 -1404 positioned ~-30 ~ ~ as @a[tag=run,dx=32,dy=12,dz=9] run function tla:temple/r5/crush
execute as @a[tag=run] at @s if entity @s[y=50,dy=8.4] run function tla:temple/r5/crush
