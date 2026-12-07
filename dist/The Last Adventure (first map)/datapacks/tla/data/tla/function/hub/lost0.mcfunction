execute if entity @a[nbt={Inventory:[{id:"minecraft:blue_wool"}]}] run return 0
execute as @a[scores={s=0},limit=1] run function tla:hub/give0
