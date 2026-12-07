scoreboard players set @s lava 0
execute unless entity @a[nbt={Inventory:[{id:"minecraft:lava_bucket"}]}] run give @s lava_bucket
execute unless entity @a[nbt={Inventory:[{id:"minecraft:ice"}]}] run give @s ice 2
execute unless items entity @s container.* #pickaxes run give @s wooden_pickaxe
