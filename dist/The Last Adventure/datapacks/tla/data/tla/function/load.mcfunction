scoreboard objectives add g dummy
scoreboard objectives add st dummy
scoreboard objectives add fin dummy
scoreboard objectives add fail dummy
scoreboard objectives add cp dummy
scoreboard objectives add rt dummy
scoreboard objectives add splat dummy
scoreboard objectives add fall dummy
scoreboard objectives add boom dummy
scoreboard objectives add dead deathCount
scoreboard objectives add deaths dummy
scoreboard objectives add hub trigger
scoreboard objectives add lava trigger
scoreboard objectives add boss trigger
scoreboard players set #2 g 2
scoreboard players set #3 g 3
scoreboard players set #4 g 4
scoreboard players set #5 g 5
scoreboard players set #10 g 10
scoreboard players set #20 g 20
scoreboard players set #60 g 60
scoreboard players set #100 g 100
difficulty normal
gamerule fall_damage false
gamerule keep_inventory true
gamerule immediate_respawn true
gamerule pvp false
gamerule spawn_mobs false
gamerule advance_time false
gamerule advance_weather false
gamerule mob_griefing false
gamerule command_block_output false
gamerule show_advancement_messages false
gamerule mob_drops false
gamerule allow_entering_nether_using_portals false
gamerule fire_spread_radius_around_player 0
gamerule respawn_radius 0
gamerule raids false
gamerule random_tick_speed 0
gamerule spawn_wandering_traders false
gamerule spawn_phantoms false
gamerule show_death_messages false
gamerule locator_bar false
scoreboard players set #-1 g -1
bossbar add tla:giant {"text": "THE GIANT", "color": "gold", "bold": true}
bossbar set tla:giant color yellow
bossbar set tla:giant style notched_12
scoreboard players set #400 g 400
bossbar add tla:hero {"text": "HEROBRINE", "color": "red", "bold": true}
bossbar set tla:hero color red
bossbar set tla:hero style notched_10
