"""Party-based game flow: everybody is always in the same stage and nobody can split up."""
import json
from kit import NS, Pack

STAGES = [("dropper", "The Dropper", "aqua", "Eight drops. Everybody has to land.", "blocks"),
          ("sky", "SkyBlock", "green", "One island. One lava bucket.", "chirp"),
          ("bean", "The Beanstalk", "dark_green", "Climb. Try not to look down.", "far"),
          ("temple", "The Temple", "gold", "Five rooms. You will need to talk to each other.", "ward"),
          ("arena", "The Colosseum", "red", "Eight waves. Watch each other's back.", "pigstep"),
          ("maze", "The Labyrinth", "dark_purple", "Eight pages. Do not turn around.", "13")]
BOSS = len(STAGES) + 1
HERO = BOSS + 1                  # the true final boss, right after the Giant falls


def P(a):
    return " ".join(str(x) for x in a)


def T(text, color="white", **k):
    return json.dumps({"text": text, "color": color, **k})


# the prize for beating the map: throw it and a Golden Goose hatches where it lands
EGG = f"""egg[custom_data={{golden:1b}},enchantment_glint_override=true,custom_name={T("Golden Egg", "gold", italic=False)},lore=[{T("You earned it. Go on, throw it.", "gray")}]]"""
GEESE = 6                        # more than this many hatched geese and an egg only makes fireworks


def title(who, big, sub="", color="white", t=(5, 45, 15)):
    return f"title {who} times {t[0]} {t[1]} {t[2]}\ntitle {who} subtitle {T(sub, 'gray')}\ntitle {who} title {T(big, color, bold=True)}"


def label(x, y, z, txt, yaw, size=3.0, tag="deco", extra="", pitch=0):
    return f"""summon text_display {x} {y} {z} {{Tags:["{tag}"],Rotation:[{yaw}f,{pitch}f],text:{txt},background:0,shadow:1b,brightness:{{sky:15,block:15}},line_width:400,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{size}f,{size}f,{size}f]}}{extra}}}"""


def make(p: Pack):
    f = p.f
    p.files["minecraft/tags/function/load.json"] = {"values": [f"{NS}:load"]}
    p.files["minecraft/tags/function/tick.json"] = {"values": [f"{NS}:tick"]}
    f("load", "\n".join(f"scoreboard objectives add {o} {c}" for o, c in [
        ("g", "dummy"), ("st", "dummy"), ("fin", "dummy"), ("fail", "dummy"), ("cp", "dummy"), ("rt", "dummy"), ("splat", "dummy"),
        ("fall", "dummy"), ("boom", "dummy"), ("dead", "deathCount"), ("deaths", "dummy"), ("hub", "trigger"), ("lava", "trigger"), ("boss", "trigger")]) + "\n" +
      "\n".join(f"scoreboard players set #{n} g {n}" for n in (2, 3, 4, 5, 10, 20, 60, 100)) + "\ndifficulty normal\n" +
      "\n".join(f"gamerule {r}" for r in [
        "fall_damage false", "keep_inventory true", "immediate_respawn true", "pvp false", "spawn_mobs false", "advance_time false",
        "advance_weather false", "mob_griefing false", "command_block_output false", "show_advancement_messages false", "mob_drops false",
        "allow_entering_nether_using_portals false", "fire_spread_radius_around_player 0", "respawn_radius 0", "raids false", "random_tick_speed 0",
        "spawn_wandering_traders false", "spawn_phantoms false", "show_death_messages false", "locator_bar false"]))
    f("tick", f"""
        execute unless entity @a run return 0
        execute as @a unless score @s st = #st g run function {NS}:sync
        scoreboard players enable @a hub
        execute as @a[scores={{hub=1..}}] run function {NS}:home
        scoreboard players enable @a boss
        execute as @a[scores={{boss=1..}}] run function {NS}:skip
        execute if score #st g matches 0 run function {NS}:hub/tick
        """ + "\n".join(f"execute if score #st g matches {k+1} run function {NS}:{s[0]}/tick" for k, s in enumerate(STAGES)) + f"""
        execute if score #st g matches {BOSS} run function {NS}:boss/tick
        execute if score #st g matches {HERO} run function {NS}:hero/tick
        execute if score #run g matches 1 run scoreboard players add #time g 1
        execute if score #st g matches 1.. run scoreboard players add #stt g 1
        scoreboard players add #c g 1
        execute if score #c g matches 20.. run function {NS}:second
        function {NS}:egg/tick
        """)
    # ------------------------------------------------ the Golden Egg. A thrown egg is gone the moment it lands, so a marker follows it to keep the spot.
    gold = 'nbt={Item:{components:{"minecraft:custom_data":{golden:1b}}}}'
    f("egg/tick", f"""
        execute as @e[type=egg,tag=!gold,{gold}] at @s run function {NS}:egg/thrown
        execute as @e[type=egg,tag=gold] at @s run tp @e[type=marker,tag=eggm,limit=1,sort=nearest] ~ ~ ~
        execute as @e[type=marker,tag=eggm] at @s unless entity @e[type=egg,tag=gold,distance=..3] run function {NS}:egg/land
        """)
    f("egg/thrown", f"""
        tag @s add gold
        summon marker ~ ~ ~ {{Tags:["eggm"]}}
        execute on origin run tag @s add eggback
        """)
    f("egg/land", f"""
        summon firework_rocket ~ ~1 ~ {{LifeTime:0,FireworksItem:{{id:"minecraft:firework_rocket",components:{{"minecraft:fireworks":{{explosions:[{{shape:"star",colors:[I;16766720,16777215],has_twinkle:true}}]}}}}}}}}
        particle end_rod ~ ~1 ~ 0.4 0.6 0.4 0.08 40 force
        playsound entity.chicken.egg master @a ~ ~ ~ 2 0.6
        kill @e[type=chicken,tag=!pet,tag=!goose,distance=..2]
        execute store result score #eg g if entity @e[tag=pet]
        execute if score #eg g matches ..{GEESE-1} run summon chicken ~ ~ ~ {{Tags:["pet"],PersistenceRequired:1b,Glowing:1b,Health:16f,EggLayTime:2000000000,DeathLootTable:"minecraft:empty",CustomName:{T("Golden Goose", "yellow")},attributes:[{{id:"minecraft:scale",base:2}},{{id:"minecraft:max_health",base:16}}]}}
        give @a[tag=eggback] {EGG}
        tag @a remove eggback
        kill @s
        """)
    f("second", f"""
        scoreboard players set #c g 0
        execute unless score #st g matches 5 unless score #st g matches {BOSS}..{HERO} run effect give @a saturation 5 0 true
        execute if score #st g matches 0..1 run effect give @a resistance 5 4 true
        execute if score #st g matches 3..4 run effect give @a resistance 5 4 true
        execute if score #st g matches 6 run effect give @a resistance 5 4 true
        """)
    # ------------------------------------------------ put a player where the party is (also runs on join)
    f("sync", f"""
        execute unless score @s splat matches 0.. run function {NS}:new
        scoreboard players operation @s st = #st g
        scoreboard players set @s fin 0
        scoreboard players set @s fail 0
        scoreboard players set @s cp 0
        scoreboard players set @s rt 0
        scoreboard players set @s dead 0
        function {NS}:clean
        execute if score #st g matches 0 run function {NS}:hub/put
        """ + "\n".join(f"execute if score #st g matches {k+1} run function {NS}:{s[0]}/put" for k, s in enumerate(STAGES)) + f"""
        execute if score #st g matches {BOSS} run function {NS}:boss/put
        execute if score #st g matches {HERO} run function {NS}:hero/put
        execute at @s run function {NS}:apart
        """)
    f("new", "\n".join(f"scoreboard players set @s {o} 0" for o in ("splat", "fall", "boom", "deaths", "hub")) + "\n" + f"""
        execute unless score #st g matches 0.. run scoreboard players set #st g 0
        """)
    f("clean", """
        gamemode adventure @s
        clear @s
        effect clear @s
        attribute @s gravity base reset
        attribute @s max_health base reset
        attribute @s block_interaction_range base reset
        stopsound @s record
        effect give @s instant_health 1 4 true
        """)
    f("apart", f"""
        execute store result score #n g if entity @a[distance=..0.7,gamemode=!spectator]
        execute if score #n g matches 2.. run tp @s ~1.3 ~ ~
        """)
    # a player is done and waits (as that player)
    f("wait", f"""
        scoreboard players set @s fin 1
        execute unless entity @a[scores={{fin=0}}] run return 0
        gamemode spectator @s
        spectate @a[scores={{fin=0}},limit=1] @s
        title @s actionbar {T("You made it! Waiting for your friend...", "yellow")}
        """)
    f("home", f"""
        scoreboard players set @a hub 0
        execute if score #st g matches 0 run return 0
        tellraw @a ["",{{"selector":"@s","color":"yellow"}},{{"text":" called everybody back to the village.","color":"gray"}}]
        function {NS}:leave
        """)
    # "/trigger boss" takes the party straight to the Giant. It works without cheats, for players who come back just for the bosses.
    f("skip", f"""
        scoreboard players set @a boss 0
        execute if score #st g matches {BOSS}.. run return 0
        tellraw @a ["",{{"selector":"@s","color":"yellow"}},{{"text":" took everybody straight to the Giant.","color":"gray"}}]
        execute if score #st g matches 1.. run function {NS}:leave
        scoreboard players set #bell g 0
        scoreboard players set #run g 1
        function {NS}:boss/go
        """)
    f("leave", "\n".join(f"execute if score #st g matches {k+1} run function {NS}:{s[0]}/stop" for k, s in enumerate(STAGES)) + f"""
        execute if score #st g matches {BOSS} run function {NS}:boss/stop
        execute if score #st g matches {HERO} run function {NS}:hero/stop
        scoreboard players set #st g 0
        execute as @a run function {NS}:sync
        """)
    home = json.dumps(["", {"text": "Want to leave? ", "color": "gray"}, {"text": "[Everybody back to the village]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}])
    for k, (key, name, col, sub, disc) in enumerate(STAGES):
        f(f"go{k+1}", f"""
            scoreboard players set #st g {k+1}
            scoreboard players set #run g 1
            scoreboard players set #stt g 0
            scoreboard players set #lv g 1
            function {NS}:{key}/init
            execute as @a run function {NS}:sync
            tellraw @a {home}
            {title("@a", name, sub, col, (5, 60, 15))}
            execute as @a at @s run playsound minecraft:music_disc.{disc} record @s ~ ~ ~ 0.4 1 1
            """)
        f(f"won{k+1}", f"""
            execute unless score #done{k+1} g matches 1 run scoreboard players operation #t{k+1} g = #stt g
            function {NS}:leave
            {title("@a", name + " beaten!", "The bell glows a little brighter", col, (5, 60, 15))}
            execute as @a at @s run playsound ui.toast.challenge_complete master @s ~ ~ ~ 1 1 1
            execute as @a at @s run particle totem_of_undying ~ ~1 ~ 0.5 1 0.5 0.4 120 force
            execute if score #done{k+1} g matches 1 run return 0
            scoreboard players set #done{k+1} g 1
            scoreboard players add #done g 1
            function {NS}:hub/lit{k+1}
            """)
    # time helper: #x g ticks -> #min / #sec
    f("clock", """
        scoreboard players operation #min g = #x g
        scoreboard players operation #min g /= #20 g
        scoreboard players operation #sec g = #min g
        scoreboard players operation #min g /= #60 g
        scoreboard players operation #sec g %= #60 g
        """)


def drop_logic(p: Pack):
    import drop2
    D, f, L = drop2.D, p.f, drop2.D.NAMES
    n = len(L)
    f("dropper/init", "scoreboard players set #lv g 1")
    f("dropper/stop", "scoreboard players set #lv g 1")
    f("dropper/put", "\n".join(
        f"execute if score #lv g matches {i+1} in overworld run tp @s {D.CX+.5} {H+1} {D.CZ0+i*D.GAP+D.R-1.5} 180 35\n"
        f"execute if score #lv g matches {i+1} run spawnpoint @s {D.CX} {H+1} {D.CZ0+i*D.GAP+D.R-2} 180 0" for i, (_, c, H) in enumerate(L)) +
      f"\nexecute at @s run function {NS}:apart")
    f("dropper/tick", f"""
        execute as @a[scores={{fin=0}}] at @s run function {NS}:dropper/player
        execute unless entity @a[scores={{fin=0}}] run function {NS}:dropper/next
        """)
    f("dropper/player", f"""
        execute if entity @s[y=-30,dy=30] if block ~ ~ ~ water run return run function {NS}:dropper/land
        execute if entity @s[y=-200,dy=160] run return run function {NS}:dropper/splat
        """ + "\n".join(f"execute if score #lv g matches {i+1} if entity @s[y=-60,dy={H+56},nbt={{OnGround:1b}}] run return run function {NS}:dropper/splat" for i, (_, c, H) in enumerate(L)))
    f("dropper/land", f"""
        playsound entity.player.levelup player @a ~ ~ ~ 1 1.2
        particle splash ~ ~1 ~ 1 1 1 0.2 120 force
        attribute @s gravity base reset
        function {NS}:wait
        """)
    f("dropper/splat", f"""
        scoreboard players add @s splat 1
        scoreboard players add @s fail 1
        particle cloud ~ ~ ~ 0.3 0.1 0.3 0.1 20 force
        function {NS}:dropper/put
        execute at @s run playsound entity.player.big_fall player @s ~ ~ ~ 1 0.8
        title @s actionbar ["",{{"text":"Splat #","color":"red"}},{{"score":{{"name":"@s","objective":"splat"}},"color":"red"}}]
        execute if score @s fail matches 12 run attribute @s gravity base set 0.062
        execute if score @s fail matches 12 run tellraw @s {T("The map feels a tiny bit sorry for you. Gravity turned down.", "gray", italic=True)}
        execute if score @s fail matches 20 run attribute @s gravity base set 0.045
        """)
    f("dropper/next", f"""
        scoreboard players add #lv g 1
        execute if score #lv g matches {n+1}.. run return run function {NS}:won1
        scoreboard players set @a fin 0
        scoreboard players set @a fail 0
        gamemode adventure @a
        execute as @a run attribute @s gravity base reset
        execute as @a run function {NS}:dropper/put
        execute as @a at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
        """ + "\n".join(f"execute if score #lv g matches {i+1} run title @a subtitle {T(f'Level {i+1} of {n}', 'gray')}\nexecute if score #lv g matches {i+1} run title @a title {T(nm, c)}" for i, (nm, c, H) in enumerate(L)))
