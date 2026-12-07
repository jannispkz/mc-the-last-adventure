execute if score #lk g matches 1.. run scoreboard players remove #lk g 1
execute if block -6 61 -1316 stone_button[powered=true] run function tla:temple/r4/press0
execute if block -2 61 -1316 stone_button[powered=true] run function tla:temple/r4/press1
execute if block 2 61 -1316 stone_button[powered=true] run function tla:temple/r4/press2
execute if block 6 61 -1316 stone_button[powered=true] run function tla:temple/r4/press3
execute if block 11 61 -1316 polished_blackstone_button[powered=true] run function tla:temple/r4/try
