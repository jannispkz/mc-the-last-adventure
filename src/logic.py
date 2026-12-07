"""All gameplay functions."""
import json, os
import dropper, bedroom, buttons, finale, hub
from kit import NS, Pack

HERO = os.environ.get("TLA_HERO", "")
WOOL = hub.WOOL
STAGE = ["The Dropper", "The Floor Is Lava", "Find The Button"]
MC = ["aqua", "gold", "green"]


def P(a):
    return " ".join(str(x) for x in a)


def T(text, color="white", **k):
    return json.dumps({"text": text, "color": color, **k})


def make(p: Pack, GOAL):
    f = p.f
    L = dropper.NAMES
    p.files["minecraft/tags/function/load.json"] = {"values": [f"{NS}:load"]}
    p.files["minecraft/tags/function/tick.json"] = {"values": [f"{NS}:tick"]}
    f("load", "\n".join(f"scoreboard objectives add {o} {c}" for o, c in [
        ("g", "dummy"), ("s", "dummy"), ("lv", "dummy"), ("fail", "dummy"), ("cp", "dummy"), ("rt", "dummy"), ("splat", "dummy"),
        ("bath", "dummy"), ("dead", "deathCount"), ("deaths", "dummy"), ("hub", "trigger")]) + f"""
        scoreboard players set #20 g 20
        scoreboard players set #60 g 60
        scoreboard players set #400 g 400
        scoreboard players set #2 g 2
        bossbar add {NS}:hero {T("HEROBRINE", "red", bold=True)}
        bossbar set {NS}:hero color red
        bossbar set {NS}:hero style notched_10
        difficulty normal
        """ + "\n".join(f"gamerule {r}" for r in [
        "fall_damage false", "keep_inventory true", "immediate_respawn true", "pvp false", "spawn_mobs false", "advance_time false",
        "advance_weather false", "mob_griefing false", "command_block_output false", "show_advancement_messages false", "mob_drops false",
        "allow_entering_nether_using_portals false", "fire_spread_radius_around_player 0", "respawn_radius 0", "raids false", "random_tick_speed 0",
        "spawn_wandering_traders false", "spawn_phantoms false", "show_death_messages false", "locator_bar false"]))

    # ------------------------------------------------------------ main loop
    f("tick", f"""
        execute as @a[tag=!tla] run function {NS}:join
        scoreboard players enable @a hub
        execute as @a[scores={{hub=1..}}] at @s run function {NS}:home
        execute as @a[scores={{s=0}}] at @s run function {NS}:hub/player
        execute as @a[scores={{s=1}}] at @s run function {NS}:dropper/player
        execute as @a[scores={{s=2}}] at @s run function {NS}:bedroom/player
        execute as @a[scores={{s=3}}] at @s run function {NS}:buttons/player
        execute if entity @a[scores={{s=3}}] run function {NS}:buttons/tick
        function {NS}:boss/tick
        execute if score #run g matches 1 run scoreboard players add #time g 1
        scoreboard players add #c g 1
        execute if score #c g matches 20.. run function {NS}:second
        """)
    f("second", f"""
        scoreboard players set #c g 0
        execute as @a[scores={{s=0..3}}] run effect give @s saturation 5 0 true
        execute as @a[scores={{s=0..3}}] run effect give @s resistance 5 4 true
        execute as @a[scores={{s=2}}] run effect give @s fire_resistance 5 0 true
        """ + "\n".join(f"execute if score #won{k} g matches 1 unless score #put{k} g matches 1 run function {NS}:hub/lost{k}" for k in range(3)))
    f("join", f"""
        tag @s add tla
        scoreboard players set @s s 0
        scoreboard players set @s splat 0
        scoreboard players set @s bath 0
        scoreboard players set @s deaths 0
        scoreboard players set @s dead 0
        gamemode adventure @s
        clear @s
        function {NS}:tohub
        title @s times 10 70 20
        title @s subtitle {T("a map for two old friends", "gray")}
        title @s title {T("The Last Adventure", "gold", bold=True)}
        execute at @s run playsound minecraft:music_disc.cat record @s ~ ~ ~ 0.6 1 1
        """)
    f("tohub", f"""
        scoreboard players set @s s 0
        scoreboard players set @s dead 0
        attribute @s gravity base reset
        stopsound @s record
        effect clear @s
        execute in overworld run spawnpoint @s 0 {hub.CY} 25 180 0
        execute in overworld run tp @s {P(hub.SPAWN)} 0
        execute at @s run function {NS}:apart
        """)
    f("apart", f"""
        execute store result score #n g if entity @a[distance=..0.7]
        execute if score #n g matches 2.. run tp @s ~1.3 ~ ~
        """)
    f("home", f"""
        scoreboard players set @s hub 0
        execute if score @s s matches 4 run clear @s
        function {NS}:tohub
        """)
    home = json.dumps(["", {"text": "Stuck or done? ", "color": "gray"}, {"text": "[Back to the hub]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger hub set 1"}}])

    # ------------------------------------------------------------ hub
    doors = ""
    for k, (px, pz, ax) in enumerate(hub.DOOR):
        box = f"x={px},y={hub.CY},z={pz-1},dx=0,dy=3,dz=2" if ax == "x" else f"x={px-1},y={hub.CY},z={pz},dx=2,dy=3,dz=0"
        doors += f"execute if entity @s[{box}] run return run function {NS}:{['dropper','bedroom','buttons'][k]}/enter\n"
    f("hub/player", doors + f"""
        execute if entity @s[x=-3,y=60,z=-3,dx=6,dy=34,dz=6] if score #open g matches 1 run return run function {NS}:boss/enter
        execute if entity @s[y=-200,dy=285] run function {NS}:hub/fell
        """ + "\n".join(
        f"execute unless score #put{k} g matches 1 if block {x+dx} {y+dy} {z+dz} {WOOL[k]}_wool run function {NS}:hub/put{k}"
        for k, (x, y, z) in enumerate(hub.PED) for dx, dy, dz in ((0, 0, 0), (1, -1, 0), (-1, -1, 0), (0, -1, 1), (0, -1, -1))))
    f("hub/fell", f"execute in overworld run tp @s {P(hub.SPAWN)} 0\nexecute at @s run playsound entity.enderman.teleport player @s")
    for k in range(3):
        w = WOOL[k]
        f(f"hub/give{k}", f"""give @s {w}_wool[can_place_on={{blocks:"minecraft:chiseled_quartz_block"}},enchantment_glint_override=true,custom_name={T(STAGE[k] + " Wool", MC[k], italic=False)},lore=[{T("Place it on the monument", "gray")}]]""")
        f(f"hub/lost{k}", f"""
            execute if entity @a[nbt={{Inventory:[{{id:"minecraft:{w}_wool"}}]}}] run return 0
            execute as @a[scores={{s=0}},limit=1] run function {NS}:hub/give{k}
            """)
        x, y, z = hub.PED[k]
        f(f"hub/put{k}", f"""
            scoreboard players set #put{k} g 1
            scoreboard players add #put g 1
            clear @a {w}_wool
            fill {x-1} {y-1} {z-1} {x+1} {y-1} {z+1} air replace {w}_wool
            setblock {x} {y} {z} {w}_wool
            summon firework_rocket {x} {y+1} {z} {{LifeTime:20,FireworksItem:{{id:"minecraft:firework_rocket",components:{{"minecraft:fireworks":{{explosions:[{{shape:"large_ball",colors:[I;{[3949738, 16351261, 8439583][k]}],has_trail:true}}]}}}}}}}}
            particle end_rod {x} {y+1} {z} 0.3 1 0.3 0.1 80 force
            playsound block.beacon.activate master @a 0 100 0 2 1 1
            playsound ui.toast.challenge_complete master @a 0 100 0 1 1 0.6
            execute if score #put g matches 1 run time set 6000
            execute if score #put g matches 2 run time set 12300
            execute if score #put g matches 1 run title @a[scores={{s=0}}] actionbar {T("2 wools to go", "yellow")}
            execute if score #put g matches 2 run title @a[scores={{s=0}}] actionbar {T("1 wool to go. It is getting dark...", "yellow")}
            execute if score #put g matches 3 run function {NS}:hub/open
            """)
    f("hub/open", f"""
        time set 18000
        title @a times 10 60 20
        title @a subtitle {T("Jump in. One last drop.", "gray")}
        title @a title {T("The monument opens", "red")}
        playsound entity.wither.spawn master @a 0 100 0 1 0.7 0.7
        particle explosion 0 100 0 2 0.5 2 0 20 force
        fill -2 {hub.CY-1} -2 2 {hub.CY-1} 2 air replace tinted_glass
        scoreboard players set #open g 1
        """)
    f("win", f"playsound ui.toast.challenge_complete master @a ~ ~ ~ 1 1 1\nexecute at @s run particle totem_of_undying ~ ~1 ~ 0.5 1 0.5 0.4 120 force")
    for k in range(3):
        f(f"win{k}", f"""
            function {NS}:tohub
            execute at @s run function {NS}:win
            title @s times 5 50 15
            title @s subtitle {T("Place the wool on the monument", "gray")}
            title @s title {T(STAGE[k] + " beaten!", MC[k], bold=True)}
            tellraw @a ["",{{"selector":"@s","color":"yellow"}},{{"text":" beat {STAGE[k]}!","color":"{MC[k]}"}}]
            execute if entity @a[scores={{s={k+1}}}] run tellraw @a[scores={{s={k+1}}}] {home}
            execute if score #won{k} g matches 1 run return 0
            scoreboard players set #won{k} g 1
            function {NS}:hub/give{k}
            """)

    def enter(name, s, disc, sub):
        return f"""
            scoreboard players set #run g 1
            scoreboard players set @s s {s}
            scoreboard players set @s lv 1
            scoreboard players set @s fail 0
            scoreboard players set @s cp 0
            scoreboard players set @s rt 0
            stopsound @s record
            tellraw @s {home}
            title @s times 5 45 15
            title @s subtitle {T(sub, "gray")}
            title @s title {T(STAGE[s-1], MC[s-1], bold=True)}
            function {NS}:{name}/go
            execute at @s run playsound minecraft:music_disc.{disc} record @s ~ ~ ~ 0.5 1 1
            """

    # ------------------------------------------------------------ dropper
    f("dropper/enter", enter("dropper", 1, "blocks", "Jump. Land in the water."))
    f("dropper/go", "\n".join(
        f"execute if score @s lv matches {i+1} in overworld run tp @s {dropper.CX+.5} {H+1} {dropper.CZ0+i*dropper.GAP+dropper.R-1.5} 180 35\n"
        f"execute if score @s lv matches {i+1} run spawnpoint @s {dropper.CX} {H+1} {dropper.CZ0+i*dropper.GAP+dropper.R-2} 180 0"
        for i, (n, c, H) in enumerate(L)))
    f("dropper/player", f"""
        execute if entity @s[y=-30,dy=30] if block ~ ~ ~ water run return run function {NS}:dropper/next
        execute if entity @s[y=-200,dy=160] run return run function {NS}:dropper/splat
        """ + "\n".join(f"execute if score @s lv matches {i+1} if entity @s[y=-60,dy={H+56},nbt={{OnGround:1b}}] run return run function {NS}:dropper/splat" for i, (n, c, H) in enumerate(L)))
    f("dropper/splat", f"""
        scoreboard players add @s splat 1
        scoreboard players add @s fail 1
        particle cloud ~ ~ ~ 0.3 0.1 0.3 0.1 20 force
        function {NS}:dropper/go
        execute at @s run playsound entity.player.big_fall player @s ~ ~ ~ 1 0.8
        title @s actionbar ["",{{"text":"Splat #","color":"red"}},{{"score":{{"name":"@s","objective":"splat"}},"color":"red"}}]
        execute if score @s fail matches 6 run function {NS}:dropper/mercy
        execute if score @s fail matches 12 run attribute @s gravity base set 0.04
        """)
    f("dropper/mercy", f"""
        attribute @s gravity base set 0.058
        tellraw @s {T("The map feels sorry for you. Gravity turned down.", "gray", italic=True)}
        """)
    f("dropper/next", f"""
        scoreboard players set @s fail 0
        scoreboard players add @s lv 1
        attribute @s gravity base reset
        execute if score @s lv matches {len(L)+1}.. run return run function {NS}:win0
        function {NS}:dropper/go
        execute at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
        title @s times 5 35 10
        title @s subtitle {T("")}
        """ + "\n".join(f"execute if score @s lv matches {i+1} run title @s subtitle {T(f'Level {i+1} of {len(L)}', 'gray')}\nexecute if score @s lv matches {i+1} run title @s title {T(n, c)}" for i, (n, c, H) in enumerate(L)))

    # ------------------------------------------------------------ bedroom
    C = bedroom.CHECK
    f("bedroom/enter", enter("bedroom", 2, "chirp", "Get to the top of the wardrobe"))
    f("bedroom/go", "\n".join(f"execute if score @s cp matches {i} in overworld run tp @s {P(c)} 10" for i, c in enumerate(C)))
    f("bedroom/player", f"""
        execute if entity @s[y={bedroom.Y0-60},dy=60.6] run return run function {NS}:bedroom/lava
        execute positioned {P(GOAL)} if entity @s[distance=..2.2] run return run function {NS}:win1
        """ + "\n".join(f"execute if score @s cp matches ..{i-1} positioned {c[0]} {c[1]} {c[2]} if entity @s[distance=..2.6,nbt={{OnGround:1b}}] run function {NS}:bedroom/cp{i}" for i, c in enumerate(C) if i))
    for i in range(1, len(C)):
        f(f"bedroom/cp{i}", f"""
            scoreboard players set @s cp {i}
            playsound block.note_block.pling player @s ~ ~ ~ 1 1.5
            title @s actionbar {T("Checkpoint", "green")}
            """)
    f("bedroom/lava", f"""
        scoreboard players add @s bath 1
        particle lava ~ ~1 ~ 0.3 0.3 0.3 0 15 force
        function {NS}:bedroom/go
        execute at @s run playsound entity.generic.extinguish_fire player @s ~ ~ ~ 1 1
        title @s actionbar ["",{{"text":"Lava bath #","color":"gold"}},{{"score":{{"name":"@s","objective":"bath"}},"color":"gold"}}]
        """)

    # ------------------------------------------------------------ buttons
    f("buttons/enter", enter("buttons", 3, "mall", "Every room hides one real button"))
    f("buttons/go", "\n".join(f"execute if score @s lv matches {i+1} in overworld run tp @s {P(c)} 0" for i, c in enumerate(buttons.SPAWN)))
    f("buttons/player", "scoreboard players add @s rt 1\n" + "\n".join(
        f"execute if score @s lv matches {i+1} if score @s rt matches 900 run tellraw @s {T('Hint: ' + h, 'gray', italic=True)}" for i, h in enumerate(buttons.HINTS)) + f"""
        execute if entity @s[y=-200,dy=250] run function {NS}:buttons/go""")
    f("buttons/tick", "\n".join(
        f"execute if block {P(b)} #buttons[powered=true] as @a[scores={{s=3,lv={i+1}}}] run function {NS}:buttons/next" for i, b in reversed(list(enumerate(buttons.BTN)))))
    f("buttons/next", f"""
        scoreboard players set @s rt 0
        scoreboard players add @s lv 1
        execute if score @s lv matches 5.. run return run function {NS}:win2
        function {NS}:buttons/go
        execute at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
        title @s times 5 35 10
        """ + "\n".join(f"execute if score @s lv matches {i+1} run title @s subtitle {T(n, 'gray')}\nexecute if score @s lv matches {i+1} run title @s title {T(f'Room {i+1}', 'green')}" for i, n in enumerate(buttons.NAMES)))

    for k in ("dropper", "bedroom", "buttons"):
        f(f"{k}/go", f"execute at @s run function {NS}:apart")
    # ------------------------------------------------------------ boss
    bx, by, bz = finale.CX, finale.CY, finale.CZ
    prof = f"""profile:{{properties:[{{name:"textures",value:"{HERO}"}}]}},hide_description:1b"""
    f("boss/enter", f"""
        scoreboard players set @s s 4
        scoreboard players set @s dead 0
        stopsound @s record
        effect clear @s
        clear @s
        execute in overworld run spawnpoint @s {bx} {by} {bz+22} 180 0
        execute in overworld run tp @s {bx+.5} {by+.1} {bz+22.5} 180 0
        execute at @s run function {NS}:apart
        item replace entity @s armor.head with iron_helmet[unbreakable={{}}]
        item replace entity @s armor.chest with iron_chestplate[unbreakable={{}}]
        item replace entity @s armor.legs with iron_leggings[unbreakable={{}}]
        item replace entity @s armor.feet with iron_boots[unbreakable={{}}]
        item replace entity @s weapon.offhand with shield[unbreakable={{}}]
        item replace entity @s hotbar.0 with iron_sword[unbreakable={{}},enchantments={{sharpness:2}}]
        item replace entity @s hotbar.1 with bow[unbreakable={{}},enchantments={{infinity:1,power:1}}]
        item replace entity @s hotbar.2 with golden_apple 4
        item replace entity @s hotbar.3 with cooked_beef 32
        item replace entity @s inventory.0 with arrow
        execute at @s run playsound entity.wither.ambient hostile @s ~ ~ ~ 1 0.5
        """)
    f("boss/tick", f"""
        execute unless entity @a[scores={{s=4}}] if score #bs g matches 1..2 run return run function {NS}:boss/reset
        execute unless entity @a[scores={{s=4}}] run return 0
        execute as @a[scores={{s=4}}] at @s if entity @s[y=-300,dy={by+300-16}] run function {NS}:boss/fell
        execute as @a[scores={{s=4,dead=1..}}] run function {NS}:boss/died
        scoreboard players add #bt g 1
        execute unless score #bs g matches 1..3 run function {NS}:boss/start
        execute if score #bs g matches 1 run function {NS}:boss/intro
        execute if score #bs g matches 2 run function {NS}:boss/fight
        execute if score #bs g matches 3 run function {NS}:boss/outro
        """)
    f("boss/reset", f"""
        scoreboard players set #bs g 0
        kill @e[tag=tlaboss]
        bossbar set {NS}:hero visible false
        """)
    f("boss/fell", f"""
        tp @s {bx+.5} {by+1} {bz+10.5}
        damage @s 4 magic
        playsound entity.enderman.teleport player @s
        """)
    f("boss/died", f"""
        scoreboard players set @s dead 0
        scoreboard players add @s deaths 1
        effect give @s resistance 4 4 true
        execute unless score #bs g matches 2 run return 0
        execute store result score #h g run data get entity @e[tag=hero,limit=1] Health
        scoreboard players add #h g 25
        execute if score #h g > #cap g run scoreboard players operation #h g = #cap g
        execute if score #h g matches 1.. store result entity @e[tag=hero,limit=1] Health float 1 run scoreboard players get #h g
        tellraw @a {T("Herobrine feeds on your defeat. (+25 health)", "red", italic=True)}
        """)
    f("boss/start", f"""
        scoreboard players set #bs g 1
        scoreboard players set #bt g 0
        kill @e[tag=tlaboss]
        title @a[scores={{s=4}}] times 10 50 20
        title @a[scores={{s=4}}] subtitle {T("...", "gray")}
        title @a[scores={{s=4}}] title {T("He was never removed", "white")}
        """)
    f("boss/intro", f"""
        execute if score #bt g matches 60 run summon lightning_bolt {bx} {by+8} {bz-8}
        execute if score #bt g matches 80 run summon lightning_bolt {bx} {by+8} {bz-8}
        execute if score #bt g matches 100.. run function {NS}:boss/spawn
        """)
    f("boss/spawn", f"""
        scoreboard players set #bs g 2
        scoreboard players set #bt g 0
        scoreboard players set #gone g 0
        scoreboard players set #half g 0
        execute store result score #max g if entity @a[scores={{s=4}}]
        scoreboard players set #k g 160
        scoreboard players operation #max g *= #k g
        scoreboard players add #max g 220
        summon mannequin {bx+.5} {by+1} {bz-7.5} {{Tags:["hero","tlaboss"],NoGravity:1b,immovable:1b,{prof},CustomName:{T("Herobrine", "white")},attributes:[{{id:"minecraft:name_tag_distance",base:0}}],equipment:{{mainhand:{{id:"minecraft:diamond_pickaxe",count:1}}}}}}
        execute store result storage {NS}:boss max int 1 run scoreboard players get #max g
        scoreboard players operation #cap g = #max g
        scoreboard players add #cap g 150
        execute store result storage {NS}:boss cap int 1 run scoreboard players get #cap g
        function {NS}:boss/hp with storage {NS}:boss
        bossbar set {NS}:hero players @a[scores={{s=4}}]
        bossbar set {NS}:hero visible true
        execute as @a[scores={{s=4}}] at @s run playsound minecraft:music_disc.pigstep record @s ~ ~ ~ 0.6 1 1
        playsound entity.lightning_bolt.thunder master @a[scores={{s=4}}] {bx} {by} {bz} 4 1 1
        """)
    f("boss/hp", f"""
        $attribute @e[tag=hero,limit=1] max_health base set $(cap)
        $data merge entity @e[tag=hero,limit=1] {{Health:$(cap)f}}
        $bossbar set {NS}:hero max $(max)
        """)
    near = "@p[scores={s=4}]"
    f("boss/fight", f"""
        bossbar set {NS}:hero players @a[scores={{s=4}}]
        execute unless entity @e[tag=hero] run scoreboard players add #gone g 1
        execute if score #gone g matches 100.. run return run function {NS}:boss/reset
        execute unless entity @e[tag=hero] run return 0
        scoreboard players set #gone g 0
        execute store result score #h g run data get entity @e[tag=hero,limit=1] Health
        scoreboard players remove #h g 150
        execute store result bossbar {NS}:hero value run scoreboard players get #h g
        execute if score #h g matches ..0 run return run function {NS}:boss/victory
        scoreboard players operation #p g = #bt g
        scoreboard players operation #p g %= #400 g
        execute if score #p g matches 0..179 as @e[tag=hero] at @s run function {NS}:boss/chase
        execute if score #p g matches 180 as @e[tag=hero] at @s run function {NS}:boss/rise
        execute if score #p g matches 190..299 as @e[tag=hero] at @s facing entity {near} eyes run tp @s ~ ~ ~ ~ ~
        execute if score #p g matches 190 run function {NS}:boss/mark
        execute if score #p g matches 220 run function {NS}:boss/mark
        execute if score #p g matches 250 run function {NS}:boss/mark
        execute if score #p g matches 280 run function {NS}:boss/mark
        execute if score #p g matches 300 as @a[scores={{s=4}}] at @s run function {NS}:boss/minions
        execute if score #p g matches 301 as @e[tag=hero] at @r[scores={{s=4}}] run function {NS}:boss/blink
        execute if score #p g matches 302..399 as @e[tag=hero] at @s run function {NS}:boss/chase
        execute as @e[tag=bolt] at @s run function {NS}:boss/bolt
        execute as @e[tag=clone] at @s run function {NS}:boss/clone
        execute if score #half g matches 0 if score #h g <= #max0 g run function {NS}:boss/half
        """)
    p.fn["boss/spawn"].append("scoreboard players operation #max0 g = #max g")
    p.fn["boss/spawn"].append("scoreboard players operation #max0 g /= #2 g")
    f("boss/chase", f"""
        particle smoke ~ ~0.2 ~ 0.2 0.1 0.2 0.01 2
        execute unless entity @a[scores={{s=4}},distance=..1.5] facing entity {near} feet run tp @s ^ ^ ^0.2 ~ ~
        scoreboard players operation #q g = #bt g
        scoreboard players operation #q g %= #20 g
        execute if score #q g matches 0 if entity @a[scores={{s=4}},distance=..2.6] run function {NS}:boss/hit
        """)
    f("boss/hit", f"""
        swing @s mainhand
        playsound entity.player.attack.strong hostile @a ~ ~ ~ 1 0.8
        execute as @a[scores={{s=4}},distance=..2.6] run damage @s 6 mob_attack by @e[tag=hero,limit=1]
        """)
    f("boss/rise", f"""
        particle portal ~ ~1 ~ 0.3 0.8 0.3 0.5 60 force
        playsound entity.enderman.teleport hostile @a ~ ~ ~ 2 0.6
        tp @s {bx+.5} {by+7} {bz+.5}
        title @a[scores={{s=4}}] actionbar {T("Keep moving!", "yellow")}
        """)
    f("boss/blink", f"""
        tp @s ^ ^ ^-3
        execute at @s run particle portal ~ ~1 ~ 0.3 0.8 0.3 0.5 60 force
        execute at @s run playsound entity.enderman.teleport hostile @a ~ ~ ~ 2 0.8
        """)
    f("boss/mark", f"""execute at @a[scores={{s=4}}] run summon marker ~ ~ ~ {{Tags:["bolt","tlaboss"]}}""")
    f("boss/bolt", f"""
        scoreboard players add @s rt 1
        particle dust{{color:[1.0,0.1,0.1],scale:1.5}} ~ ~0.2 ~ 1.1 0 1.1 0 12 force
        execute if score @s rt matches 24.. run function {NS}:boss/strike
        """)
    f("boss/strike", f"""
        summon lightning_bolt ~ ~ ~
        execute as @a[scores={{s=4}},distance=..2.6] run damage @s 5 lightning_bolt
        kill @s
        schedule function {NS}:boss/fire 3t
        """)
    f("boss/fire", f"fill {bx-26} {by} {bz-26} {bx+26} {by+1} {bz+26} air replace fire")
    f("boss/minions", f"""
        execute store result score #m g if entity @e[tag=minion]
        execute if score #m g matches 6.. run return 0
        summon zombie ~4 {by+1} ~ {{Tags:["minion","tlaboss"],PersistenceRequired:1b,Health:12f,DeathLootTable:"minecraft:empty",equipment:{{head:{{id:"minecraft:carved_pumpkin",count:1}}}}}}
        summon skeleton ~-4 {by+1} ~ {{Tags:["minion","tlaboss"],PersistenceRequired:1b,Health:10f,DeathLootTable:"minecraft:empty",equipment:{{head:{{id:"minecraft:carved_pumpkin",count:1}},mainhand:{{id:"minecraft:bow",count:1}}}}}}
        """)
    f("boss/half", f"""
        scoreboard players set #half g 1
        title @a[scores={{s=4}}] actionbar {T("Which one is real?", "red")}
        playsound entity.illusioner.prepare_mirror hostile @a[scores={{s=4}}] {bx} {by} {bz} 4 0.7 1
        """ + "\n".join(f"""summon mannequin {bx+dx} {by+1} {bz+dz} {{Tags:["clone","tlaboss"],NoGravity:1b,Health:1f,{prof},attributes:[{{id:"minecraft:name_tag_distance",base:0}}],equipment:{{mainhand:{{id:"minecraft:diamond_pickaxe",count:1}}}}}}""" for dx, dz in ((10, 0), (-10, 0), (0, 10), (0, -10))))
    f("boss/clone", f"""
        execute unless entity @a[scores={{s=4}},distance=..1.5] facing entity {near} feet run tp @s ^ ^ ^0.15 ~ ~
        scoreboard players add @s rt 1
        execute if score @s rt matches 40.. if entity @a[scores={{s=4}},distance=..2.2] run function {NS}:boss/clonehit
        """)
    f("boss/clonehit", f"""
        scoreboard players set @s rt 0
        swing @s mainhand
        execute as @a[scores={{s=4}},distance=..2.2] run damage @s 3 mob_attack
        """)
    f("boss/victory", f"""
        scoreboard players set #bs g 3
        scoreboard players set #bt g 0
        scoreboard players set #run g 2
        bossbar set {NS}:hero visible false
        execute at @e[tag=hero] run particle explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
        execute at @e[tag=hero] run particle end_rod ~ ~1 ~ 0.5 1 0.5 0.3 200 force
        kill @e[tag=tlaboss]
        stopsound @a[scores={{s=4}}] record
        title @a[scores={{s=4}}] times 10 80 20
        title @a[scores={{s=4}}] subtitle {T("for real this time", "gray")}
        title @a[scores={{s=4}}] title {T("Removed Herobrine", "white", bold=True)}
        playsound entity.ender_dragon.death master @a[scores={{s=4}}] {bx} {by} {bz} 4 1 1
        """)
    f("boss/outro", "\n".join(f"execute if score #bt g matches {t} run time set {18000+t*55}" for t in range(20, 101, 4)) + f"""
        execute if score #bt g matches 130.. run function {NS}:ending
        """)
    f("ending", f"""
        scoreboard players set #bs g 0
        scoreboard players set #end g 0
        time set 23600
        clear @a[scores={{s=4}}]
        execute as @a[scores={{s=4}}] run function {NS}:tohub
        execute as @a at @s run playsound minecraft:music_disc.wait record @s ~ ~ ~ 0.6 1 1
        scoreboard players operation #min g = #time g
        scoreboard players operation #min g /= #20 g
        scoreboard players operation #sec g = #min g
        scoreboard players operation #min g /= #60 g
        scoreboard players operation #sec g %= #60 g
        title @a times 10 90 30
        title @a subtitle {T("Thanks for playing", "gray")}
        title @a title {T("You beat the map!", "gold", bold=True)}
        tellraw @a {T(" ")}
        tellraw @a ["",{{"text":"THE LAST ADVENTURE ","color":"gold","bold":true}},{{"text":"finished in ","color":"gray"}},{{"score":{{"name":"#min","objective":"g"}},"color":"yellow"}},{{"text":" min ","color":"gray"}},{{"score":{{"name":"#sec","objective":"g"}},"color":"yellow"}},{{"text":" sec","color":"gray"}}]
        execute as @a run tellraw @a ["",{{"selector":"@s","color":"yellow"}},{{"text":":  ","color":"gray"}},{{"score":{{"name":"@s","objective":"splat"}},"color":"aqua"}},{{"text":" splats, ","color":"gray"}},{{"score":{{"name":"@s","objective":"bath"}},"color":"gold"}},{{"text":" lava baths, ","color":"gray"}},{{"score":{{"name":"@s","objective":"deaths"}},"color":"red"}},{{"text":" deaths","color":"gray"}}]
        tellraw @a {T("All doors stay open if you want a rematch.", "gray", italic=True)}
        schedule function {NS}:fireworks 20t
        """)
    f("fireworks", "scoreboard players add #end g 1\n" + "\n".join(
        f"""summon firework_rocket {x} 104 {z} {{LifeTime:{lt},FireworksItem:{{id:"minecraft:firework_rocket",components:{{"minecraft:fireworks":{{flight_duration:1b,explosions:[{{shape:"{sh}",colors:[I;{c1},{c2}],has_trail:true,has_twinkle:true}}]}}}}}}}}"""
        for x, z, lt, sh, c1, c2 in [(-12, -12, 25, "large_ball", 3949738, 16777215), (12, -12, 30, "star", 16351261, 16776960), (0, -20, 35, "burst", 8439583, 16777215), (-18, 10, 28, "creeper", 8439583, 65280)]) + f"""
        execute if score #end g matches ..14 run schedule function {NS}:fireworks 30t
        """)

    # ------------------------------------------------------------ one-time decoration entities
    def label(x, y, z, txt, yaw, size=3.0, extra=""):
        return f"""summon text_display {x} {y} {z} {{Tags:["deco"],Rotation:[{yaw}f,0f],text:{txt},background:0,shadow:1b,line_width:400,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{size}f,{size}f,{size}f]}}{extra}}}"""
    D = hub.DOOR
    f("setup", f"""
        kill @e[tag=deco]
        {label(D[0][0]+3.2, 111, D[0][1]+.5, T("THE DROPPER", "aqua", bold=True), -90, 4)}
        {label(D[1][0]+.5, 113.3, D[1][1]+2.5, T("THE FLOOR IS LAVA", "gold", bold=True), 0, 4)}
        {label(D[2][0]-2.2, 112.3, D[2][1]+.5, T("FIND THE BUTTON", "green", bold=True), 90, 4)}
        {label(-4.6, 101.1, 19, json.dumps([{"text": "RULES", "color": "gold", "bold": True}, {"text": chr(10) + "1. No breaking blocks" + chr(10) + "2. No cheating. Yes, you." + chr(10) + "3. Have fun", "color": "white", "bold": False}]), -25, 0.8)}
        {label(5.6, 101.1, 19, json.dumps([{"text": "HOW TO WIN", "color": "gold", "bold": True}, {"text": chr(10) + "Beat all 3 doors, in any order." + chr(10) + "Put the 3 wools on the monument." + chr(10) + "See what wakes up.", "color": "white", "bold": False}]), 25, 0.8)}
        summon item_display {GOAL[0]+.5} {GOAL[1]+1.2} {GOAL[2]+.5} {{Tags:["deco"],billboard:"vertical",Glowing:1b,item:{{id:"minecraft:orange_wool",count:1}}}}
        summon painting {buttons.X0+16} {buttons.Y0} {buttons.Z0+6} {{block_pos:[I;{buttons.X0+16},{buttons.Y0},{buttons.Z0+6}],facing:1b,variant:"minecraft:match"}}
        """ + "\n".join(label(x + .5, y + 1.6, z + .5, T(STAGE[k], MC[k]), 0, 1, ',billboard:"vertical"') for k, (x, y, z) in enumerate(hub.PED)))
