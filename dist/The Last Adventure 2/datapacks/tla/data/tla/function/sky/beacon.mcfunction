execute unless entity @a[nbt={Inventory:[{id:"minecraft:tripwire_hook"}]}] run return run title @s actionbar {"text": "You need the Fort Key from Bob", "color": "red"}
execute store result score #n g if entity @a
execute store result score #m g if entity @a[x=18,y=102,z=1044,dx=4,dy=3,dz=4]
execute if score #m g < #n g run return run title @s actionbar {"text": "Waiting for your friend", "color": "yellow"}
function tla:won2
