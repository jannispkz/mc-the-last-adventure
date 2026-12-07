scoreboard players set @s st 8
scoreboard players set @s dead 0
stopsound @s record
effect clear @s
clear @s
execute in overworld run spawnpoint @s 0 100 3022 180 0
execute in overworld run tp @s 0.5 100.1 3022.5 180 0
execute at @s run function tla:apart
item replace entity @s armor.head with iron_helmet[unbreakable={}]
item replace entity @s armor.chest with iron_chestplate[unbreakable={}]
item replace entity @s armor.legs with iron_leggings[unbreakable={}]
item replace entity @s armor.feet with iron_boots[unbreakable={}]
item replace entity @s weapon.offhand with shield[unbreakable={}]
item replace entity @s hotbar.0 with iron_sword[unbreakable={},enchantments={sharpness:2}]
item replace entity @s hotbar.1 with bow[unbreakable={},enchantments={infinity:1,power:1}]
item replace entity @s hotbar.2 with golden_apple 4
item replace entity @s hotbar.3 with cooked_beef 32
item replace entity @s inventory.0 with arrow
execute at @s run playsound entity.wither.ambient hostile @s ~ ~ ~ 1 0.5
