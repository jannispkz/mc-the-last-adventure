"""The Colosseum: eight waves. Die and you sit out until the wave is over. All dead = wave again."""
import numpy as np
from kit import *
from core import *

X0, Y0, Z0, R = 2000, 100, 0, 21


def build():
    v = Vol(X0 - 40, Y0 - 8, Z0 - 40, 81, 36, 81)
    d = np.hypot(v.X - X0, v.Z - Z0); th = np.arctan2(v.Z - Z0, v.X - X0); n = noise((v.s[0], 1, v.s[2]), 6, 4)
    v.put((d <= 38) & (v.Y < Y0) & (v.Y >= Y0 - 2 - 5 * (1 - d / 40)), {"sandstone": 3, "smooth_sandstone": 1})
    v.put((d <= R) & (v.Y == Y0 - 1), {"sand": 6, "packed_mud": 1, "red_sand": 1}); v.put((d <= R) & (v.Y == Y0 - 1) & (n > .72), "red_sand")
    tier = np.floor((d - R - 1) / 2)
    st = (d > R + 1) & (d <= 37)
    v.put((d > R) & (d <= R + 1.4) & (v.Y >= Y0 - 1) & (v.Y <= Y0 + 4), {"sandstone": 2, "cut_sandstone": 3})
    v.put(st & (d > R + 1.4) & (v.Y >= Y0 - 1) & (v.Y <= Y0 + 4 + tier), {"cut_sandstone": 3, "sandstone": 2})
    v.put(st & (d > R + 1.4) & (v.Y == Y0 + 4 + tier) & (np.floor(th * 18) % 9 == 0), "red_sandstone")
    ring = (d > 34.5) & (d <= 37.5)
    v.put(ring & (v.Y <= Y0 + 20) & (v.Y >= Y0), {"cut_sandstone": 3, "sandstone": 2})
    v.put(ring & (v.Y > Y0 + 13) & (v.Y < Y0 + 19) & (abs(np.sin(th * 14)) < .75) & (abs(np.sin(th * 14)) >= 0) & (np.sin(th * 28) > -.2), "air")
    v.put(ring & (v.Y > Y0 + 14) & (np.sin(th * 2.5 + 1) > .75), "air")                   # broken skyline
    for k in range(4):                                                                    # gates
        a = k * np.pi / 2 + np.pi / 4
        for q in np.arange(R - .5, R + 7, .4):
            v.put((np.hypot(v.X - X0 - np.cos(a) * q, v.Z - Z0 - np.sin(a) * q) <= 2.4) & (v.Y >= Y0) & (v.Y <= Y0 + 4), "air")
            v.put((np.hypot(v.X - X0 - np.cos(a) * q, v.Z - Z0 - np.sin(a) * q) <= 2.4) & (v.Y == Y0 - 1), "soul_soil")
        x, z = X0 + np.cos(a) * (R + 6.5), Z0 + np.sin(a) * (R + 6.5)
        v.put((np.hypot(v.X - x, v.Z - z) <= 3) & (v.Y >= Y0) & (v.Y <= Y0 + 4), "black_concrete")
    for k in range(6):                                                                    # cover
        a = k * np.pi / 3 + .2
        x, z = round(X0 + np.cos(a) * 11), round(Z0 + np.sin(a) * 11); h = [4, 1, 6, 2, 5, 1][k]
        v.box(x - 1, Y0, z - 1, x + 1, Y0 + h, z + 1, {"cut_sandstone": 3, "chiseled_sandstone": 1})
    for k in range(12):
        a = k * np.pi / 6
        x, z = round(X0 + np.cos(a) * (R + 2)), round(Z0 + np.sin(a) * (R + 2))
        v.set(x, Y0 + 5, z, "cut_sandstone"); v.set(x, Y0 + 6, z, "netherrack"); v.set(x, Y0 + 7, z, "fire")
        v.put((v.X == x) & (v.Z == z) & (v.Y == Y0 + 5), "cut_sandstone")
    v.put((d <= R + 1.4) & (d > R) & (v.Y > Y0 + 4) & (v.Y < Y0 + 14), "barrier", "empty"); v.put((d <= R + 1.4) & (v.Y == Y0 + 14), "barrier", "empty")
    v.put((v.X % 4 == 0) & (v.Z % 4 == 0) & (v.Y == Y0 + 3) & (d < R), "light[level=11]", "empty")
    v.put((v.X % 5 == 0) & (v.Z % 5 == 0) & (v.Y % 5 == 0) & (d > R + 2) & (d < 34) & (v.Y > Y0 + 5), "light[level=9]", "empty")
    return v


hat = 'equipment:{head:{id:"minecraft:%s",count:1}}'
W = [("Warm-up", [("zombie", 6, 3, "")]),
     ("Bone orchestra", [("skeleton", 4, 2, ""), ("zombie", 3, 1, hat % "iron_helmet")]),
     ("Eight legs each", [("spider", 5, 2, ""), ("cave_spider", 2, 2, "")]),
     ("Do not hug", [("creeper", 6, 4, ""), ("skeleton", 2, 1, "")]),
     ("The raid", [("pillager", 3, 2, 'equipment:{mainhand:{id:"minecraft:crossbow",count:1}}'), ("vindicator", 2, 2, 'equipment:{mainhand:{id:"minecraft:iron_axe",count:1}}')]),
     ("Too hot", [("blaze", 3, 2, ""), ("wither_skeleton", 3, 2, 'equipment:{mainhand:{id:"minecraft:stone_sword",count:1}}')]),
     ("Angry farm", [("hoglin", 2, 1, "IsImmuneToZombification:1b"), ("piglin_brute", 1, 1, 'IsImmuneToZombification:1b,equipment:{mainhand:{id:"minecraft:golden_axe",count:1}}'), ("zombie", 4, 2, "IsBaby:1b")]),
     ("The champions", [("ravager", 1, 0, ""), ("evoker", 1, 0, ""), ("vindicator", 2, 2, 'equipment:{mainhand:{id:"minecraft:iron_axe",count:1}}'), ("witch", 1, 1, "")])]


def armor(m, ench=""):
    e = f",enchantments={{{ench}}}" if ench else ""
    return "\n".join(f"item replace entity @s armor.{s} with {m}_{n}[unbreakable={{}}{e}]" for s, n in (("head", "helmet"), ("chest", "chestplate"), ("legs", "leggings"), ("feet", "boots")))


KIT = [(1, 2, "stone_sword", "", armor("leather"), "bow[unbreakable={},enchantments={infinity:1}]", 1),
       (3, 4, "iron_sword", "", armor("chainmail"), "bow[unbreakable={},enchantments={infinity:1}]", 1),
       (5, 6, "iron_sword", "sharpness:1", armor("iron"), "bow[unbreakable={},enchantments={infinity:1,power:1}]", 2),
       (7, 8, "diamond_sword", "sharpness:1", armor("iron", "protection:1"), "bow[unbreakable={},enchantments={infinity:1,power:2}]", 3)]


def logic(p: Pack):
    f = p.f
    f("arena/init", "time set 18000\nscoreboard players set #lv g 1\nscoreboard players set #ws g 0\nscoreboard players set #wt g 0\nkill @e[tag=mob]")
    f("arena/stop", "kill @e[tag=mob]\nkill @e[type=vex]\ntime set 1000")
    f("arena/put", f"""
        tp @s {X0+.5} {Y0} {Z0+6.5} 180 0
        spawnpoint @s {X0} {Y0} {Z0} 180 0
        function {NS}:arena/kit
        """)
    f("arena/kit", "clear @s\n" + "\n".join(f"execute if score #lv g matches {a}..{b} run function {NS}:arena/kit{a}" for a, b, *_ in KIT))
    for a, b, sw, en, ar, bow, ap in KIT:
        f(f"arena/kit{a}", f"""
            {ar}
            item replace entity @s weapon.offhand with shield[unbreakable={{}}]
            item replace entity @s hotbar.0 with {sw}[unbreakable={{}}{',enchantments={' + en + '}' if en else ''}]
            item replace entity @s hotbar.1 with {bow}
            item replace entity @s hotbar.2 with golden_apple {ap}
            item replace entity @s hotbar.3 with cooked_beef 16
            item replace entity @s inventory.0 with arrow
            """)
    f("died", f"""
        scoreboard players set @s dead 0
        scoreboard players add @s deaths 1
        scoreboard players set @s fin 2
        scoreboard players set @s rt 0
        gamemode spectator @s
        execute if entity @a[scores={{fin=0}}] run spectate @a[scores={{fin=0}},limit=1] @s
        execute if entity @a[scores={{fin=0}}] run title @s actionbar {T("You are out. Your friend can still save this!", "red")}
        """)
    f("arena/tick", f"""
        scoreboard players add #wt g 1
        execute as @a[scores={{dead=1..,fin=0}}] run function {NS}:died
        scoreboard players set @a dead 0
        execute as @e[tag=mob] at @s if entity @s[y={Y0-60},dy=52] run kill @s
        execute if score #ws g matches 0 run return run function {NS}:arena/calm
        execute unless entity @a[scores={{fin=0}}] run return run function {NS}:arena/lost
        execute if score #wt g matches 1200 run effect give @e[tag=mob] glowing infinite 0 true
        execute if score #wt g matches 10.. unless entity @e[tag=mob] run function {NS}:arena/clear
        """)
    f("arena/calm", f"""
        execute if score #wt g matches 40 as @a at @s run playsound block.note_block.hat master @s ~ ~ ~ 1 1
        execute if score #wt g matches 60 as @a at @s run playsound block.note_block.hat master @s ~ ~ ~ 1 1
        execute if score #wt g matches 80 as @a at @s run playsound block.note_block.hat master @s ~ ~ ~ 1 1.3
        execute if score #wt g matches 20 run title @a times 5 45 15
        """ + "\n".join(f"execute if score #wt g matches 20 if score #lv g matches {i+1} run title @a subtitle {T(n, 'gray')}\nexecute if score #wt g matches 20 if score #lv g matches {i+1} run title @a title {T(f'Wave {i+1} of {len(W)}', 'red')}" for i, (n, _) in enumerate(W)) + f"""
        execute if score #wt g matches 100.. run function {NS}:arena/spawn
        """)
    f("arena/spawn", f"""
        scoreboard players set #ws g 1
        scoreboard players set #wt g 0
        execute store result score #n g if entity @a
        playsound event.raid.horn master @a {X0} {Y0+3} {Z0} 60 1 1
        """ + "\n".join(f"execute if score #lv g matches {i+1} run function {NS}:arena/w{i+1}" for i in range(len(W))))
    for i, (_, ms) in enumerate(W):
        k = 0; b = ""
        for m, n, ex, nbt in ms:
            for j in range(n + ex * 3):
                a = k * np.pi / 2 + np.pi / 4; q = R + 1 + (k // 4) % 3 * 1.2; k += 1
                x, z = X0 + .5 + np.cos(a) * q + (j % 3 - 1) * .7, Z0 + .5 + np.sin(a) * q + (j % 3 - 1) * .7
                cond = "" if j < n else f"execute if score #n g matches {2 + (j - n) // max(ex, 1)}.. run "
                eq = nbt
                if m == "skeleton" and "equipment" not in nbt:
                    eq = 'equipment:{mainhand:{id:"minecraft:bow",count:1}}'
                b += f"""{cond}summon {m} {x:.1f} {Y0} {z:.1f} {{Tags:["mob"],PersistenceRequired:1b{',' + eq if eq else ''},attributes:[{{id:"minecraft:follow_range",base:60}}]}}\n"""
        f(f"arena/w{i+1}", b)
    f("arena/revive", f"""
        execute as @a[scores={{fin=2}}] run function {NS}:arena/back
        scoreboard players set @a fin 0
        execute as @a run function {NS}:arena/kit
        effect give @a instant_health 1 4 true
        effect give @a saturation 2 4 true
        """)
    f("arena/back", f"gamemode adventure @s\ntp @s {X0+.5} {Y0} {Z0+.5}\nexecute at @s run function {NS}:apart")
    f("arena/clear", f"""
        kill @e[type=vex]
        scoreboard players add #lv g 1
        execute if score #lv g matches {len(W)+1}.. run return run function {NS}:won5
        scoreboard players set #ws g 0
        scoreboard players set #wt g 0
        execute as @a at @s run playsound entity.player.levelup master @s ~ ~ ~ 1 1
        title @a actionbar {T("Wave cleared! New gear.", "green")}
        function {NS}:arena/revive
        """)
    f("arena/lost", f"""
        kill @e[tag=mob]
        kill @e[type=vex]
        scoreboard players set #ws g 0
        scoreboard players set #wt g 0
        title @a actionbar {T("Everybody is down. Same wave again.", "red")}
        playsound entity.wither.death master @a {X0} {Y0} {Z0} 60 1.4 0.5
        function {NS}:arena/revive
        """)
