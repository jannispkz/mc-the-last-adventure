"""Snowy village under the Giant's bell."""
import numpy as np
from kit import *
from core import *

CY, R = 100, 36
SPAWN = (0.5, CY, 27.5, 180)
DOOR = [(-28, 4, "x"), (-21, -17, "z"), (-7, -27, "z"), (21, -17, "z"), (28, 4, "x"), (7, -27, "z")]
LAMP = [(round(np.cos(a) * 8), round(np.sin(a) * 8)) for a in (np.arange(6) + .5) * np.pi / 3]


def house(v, x, z, w=4, h=4, col="spruce_planks", roof="dark_oak_planks"):
    v.box(x - w, CY, z - 3, x + w, CY + h - 1, z + 3, col); v.box(x - w + 1, CY, z - 2, x + w - 1, CY + h - 1, z + 2, "air")
    for a in (-w, w):
        for b in (-3, 3):
            v.box(x + a, CY, z + b, x + a, CY + h - 1, z + b, "stripped_spruce_log")
    for k in range(5):
        v.box(x - w - 1, CY + h + k - 1, z - 4 + k, x + w + 1, CY + h + k - 1, z + 4 - k, roof); v.box(x - w - 1, CY + h + k, z - 4 + k, x + w + 1, CY + h + k, z - 4 + k, "snow_block"); v.box(x - w - 1, CY + h + k, z + 4 - k, x + w + 1, CY + h + k, z + 4 - k, "snow_block")
    v.box(x - 2, CY + 1, z + 3, x - 1, CY + 2, z + 3, "yellow_stained_glass"); v.box(x + 1, CY, z + 3, x + 1, CY + 1, z + 3, "air")
    v.set(x, CY, z, "lantern"); v.box(x + 2, CY + h, z - 1, x + 3, CY + h + 5, z, "bricks"); v.set(x + 2, CY + h + 6, z - 1, "campfire[signal_fire=false]")


def spruce(v, x, z, h, lit=False):
    q = np.hypot(v.X - x, v.Z - z)
    rr = [(h - k) * .42 * (1 if k % 2 else .74) + .3 for k in range(h)]
    for k in range(2, h):
        v.put((q <= rr[k]) & (v.Y == CY + k), "spruce_leaves[persistent=true]", "empty")
    for k in range(2, h):
        v.put((q <= rr[k]) & (v.Y == CY + k + 1), "snow[layers=2]", "empty")
    v.box(x, CY, z, x, CY + h - 1, z, "spruce_log"); v.set(x, CY + h, z, "spruce_leaves[persistent=true]"); v.set(x, CY + h + 1, z, "snow[layers=2]")


def build():
    v = Vol(-48, CY - 36, -48, 97, 80, 97)
    d = np.hypot(v.X, v.Z); th = np.arctan2(v.Z, v.X); n = noise(v.s, 7, 5); n2 = noise((v.s[0], 1, v.s[2]), 8, 6)
    edge = R + 2.2 * np.sin(th * 5 + 1) + 1.5 * np.sin(th * 11)
    depth = 28 * (1 - np.clip(d / edge, 0, 1) ** 1.5) + 7 * n + 1.5
    isl = (d <= edge) & (v.Y < CY) & (v.Y >= CY - depth)
    v.put(isl, {"stone": 6, "andesite": 2, "packed_ice": .6, "blue_ice": .2}); v.put(isl & (v.Y >= CY - 4), "dirt"); v.put(isl & (v.Y == CY - 1), "snow_block")
    path = np.zeros(v.s, bool)
    for x, z, _ in DOOR:
        L = np.hypot(x, z); t = np.clip((v.X * x + v.Z * z) / L ** 2, 0, .95)
        path |= np.broadcast_to(np.hypot(v.X - t * x, v.Z - t * z) < 1.6 + n2 * .8, v.s)
    path |= np.broadcast_to((abs(v.X) < 1.8 + n2) & (v.Z > 0) & (v.Z < 31), v.s)
    v.put(isl & (v.Y == CY - 1) & path, {"packed_mud": 2, "gravel": 2, "dirt_path": 3, "cobblestone": 1})
    # houses, one of them stepped on
    house(v, -15, 20); house(v, 16, 21, 4, 4, "birch_planks", "spruce_planks"); house(v, -27, -6, 4, 4)
    for cx, cz, yw in ((-27, -6, .2), (-9, 14, .5), (10, -13, .3), (21, 11, .5)):                        # giant footprints
        a = (v.X - cx) * np.cos(yw) + (v.Z - cz) * np.sin(yw); b = -(v.X - cx) * np.sin(yw) + (v.Z - cz) * np.cos(yw)
        foot = ((a / 2.6) ** 2 + ((b + 1.5) / 4.4) ** 2 <= 1) | ((a / 2.1) ** 2 + ((b - 4) / 2) ** 2 <= 1)
        v.put(foot & (v.Y >= CY) & (v.Y < CY + 14), "air"); v.put(foot & (v.Y == CY - 1) & isl, "air"); v.put(foot & (v.Y == CY - 2) & isl, {"packed_mud": 2, "coarse_dirt": 2, "dirt": 1})
    r = np.random.default_rng(3)
    v.put((v.Y == CY) & (np.hypot(v.X + 27, v.Z + 6) < 7) & (r.random(v.s) < .12), {"spruce_planks": 2, "spruce_slab": 2, "bricks": 1}, "empty")
    for x, z, h in ((-22, 13, 8), (-8, 24, 7), (9, 26, 9), (24, 16, 10), (-30, 14, 9), (33, 6, 8), (0, -32, 8), (-30, -18, 9), (31, -18, 9), (-33, 2, 7), (5, 33, 6), (-5, 34, 7)):
        spruce(v, x, z, h)
    # bell tower: big golden bell under a timber frame
    v.put((d <= 6.5) & (v.Y == CY - 1), {"stone_bricks": 4, "mossy_stone_bricks": 1, "polished_andesite": 1}); v.put((d <= 2.2) & (v.Y == CY - 1), "gold_block")
    for a in (-5, 5):
        for b in (-5, 5):
            v.line((a, CY, b), (a * .6, CY + 17, b * .6), .7, "stripped_dark_oak_log")
    v.box(-4, CY + 17, -4, 4, CY + 17, 4, "dark_oak_planks")
    for k in range(6):
        v.box(-5 + k, CY + 18 + k, -5 + k, 5 - k, CY + 18 + k, 5 - k, "deepslate_tiles"); v.put((np.maximum(abs(v.X), abs(v.Z)) == 5 - k) & (v.Y == CY + 19 + k), "snow[layers=3]", "empty")
    for k, q in enumerate([4.3, 3.5, 3.2, 3.2, 3.2, 2.9, 2.3]):
        v.put((d <= q) & (v.Y == CY + 7 + k), "gold_block"); v.put((d <= q - 1.1) & (v.Y == CY + 7 + k) & (k < 6), "air")
    v.put((d <= 1.4) & (v.Y == CY + 14), "gold_block"); v.box(0, CY + 15, 0, 0, CY + 16, 0, "iron_block"); v.box(0, CY + 7, 0, 0, CY + 13, 0, "iron_bars"); v.ball(0, CY + 6, 0, 1.2, "iron_block")
    for k, (x, z) in enumerate(LAMP):
        v.box(x, CY, z, x, CY + 1, z, "polished_deepslate"); v.set(x, CY + 2, z, "redstone_lamp[lit=false]"); v.set(x, CY + 3, z, "stone_brick_slab")
    # doors
    for k, (px, pz, ax) in enumerate(DOOR):
        U = (v.Z - pz) if ax == "x" else (v.X - px); Wd = (v.X - px) if ax == "x" else (v.Z - pz); h = v.Y - CY
        v.put((abs(U) <= 6) & (abs(Wd) <= 3) & (h == -1) & (d < R + 2), "stone_bricks")
        if k == 0:         # brick chimney
            v.put((abs(U) <= 4) & (abs(Wd) <= 2) & (h >= 0) & (h <= 14), {"bricks": 6, "mud_bricks": 1}); v.put((abs(U) <= 5) & (abs(Wd) <= 3) & (h == 13), "bricks"); v.put((abs(U) <= 5) & (abs(Wd) <= 3) & (h == 14), "snow_block"); v.put((abs(U) <= 2) & (abs(Wd) <= 1) & (h >= 12), "air")
        if k == 1:         # a chunk of SkyBlock
            q = np.hypot(U, h - 2)
            v.put((q <= 6.5) & (q > 3.5) & (abs(Wd) <= 1) & (h >= -1), "dirt"); v.put((q <= 6.5) & (q > 5.5) & (abs(Wd) <= 1) & (h >= 2), "grass_block"); tree(v, px + 2, CY + 8, pz, 5, seed=4)
        if k == 2:         # beanstalk arch
            for s in (0, 1, 2):
                ang = np.linspace(0, np.pi, 70)
                for t in ang:
                    v.ball(px + np.cos(t) * 5.5 + np.cos(t * 7 + s * 2.1) * .9, CY - .5 + np.sin(t) * 9, pz + np.sin(t * 7 + s * 2.1) * .9, .95, ["green_concrete", "lime_terracotta", "green_terracotta"][s])
            v.put((abs(U) <= 2) & (h >= 0) & (h <= 5) & (Wd == 0), "green_terracotta")
        if k == 3:         # little temple
            for q in range(5):
                v.put((abs(U) <= 7 - q) & (abs(Wd) <= 2) & (h == 6 + q), "sandstone" if q % 2 else "cut_sandstone")
            v.put((abs(U) <= 7) & (abs(Wd) <= 2) & (h >= 0) & (h < 6), {"sandstone": 3, "smooth_sandstone": 1}); v.put((abs(abs(U) - 5) < 1) & (Wd == 2) & (h >= 0) & (h < 6), "chiseled_sandstone"); v.put((abs(U) <= 1) & (Wd == 2) & (h == 8), "gold_block")
        if k == 4:         # colosseum gate
            v.put((abs(U) <= 6) & (abs(Wd) <= 2) & (h >= 0) & (h <= 10), {"cut_sandstone": 2, "sandstone": 2, "red_sandstone": 1}); v.put((abs(U) <= 6) & (abs(Wd) <= 2) & (h > 10) & (h <= 12) & (U % 2 == 0), "red_sandstone")
            v.put((abs(abs(U) - 5) < .5) & (Wd == -3) & (h >= 3) & (h <= 8), "red_wool"); v.put((abs(U) <= 4) & (abs(U) > 2) & (abs(Wd) <= 1) & (h == 11), "magma_block")
        if k == 5:         # hedge gate
            v.put((abs(U) <= 5) & (abs(Wd) <= 1) & (h >= 0) & (h <= 7), {"dark_oak_leaves[persistent=true]": 5, "mangrove_leaves[persistent=true]": 1}); v.put((abs(abs(U) - 5) < .5) & (Wd == 2) & (h >= 0) & (h <= 2), "mossy_stone_bricks"); v.put((abs(abs(U) - 5) < .5) & (Wd == 2) & (h == 3), "soul_lantern")
        v.put((abs(U) <= 2) & (Wd == 0) & (h >= -1) & (h <= 4), "obsidian"); v.put((abs(U) <= 1) & (abs(Wd) <= 4) & (Wd != 0) & (h >= 0) & (h <= 3), "air")
        v.put((abs(U) <= 1) & (Wd == 0) & (h >= 0) & (h <= 3), f"nether_portal[axis={'z' if ax == 'x' else 'x'}]")
    for x, z in ((-3, 11), (3, 14), (-3, 17), (-12, 3), (12, 3), (-12, -8), (12, -8), (0, -14)):
        if v.get(x, CY - 1, z) not in (None, "air"):
            v.box(x, CY, z, x, CY + 1, z, "spruce_fence"); v.set(x, CY + 2, z, "lantern")
    v.box(-7, CY, 28, -5, CY, 28, "spruce_stairs[facing=south]"); v.set(-6, CY, 25, "campfire[lit=true]")
    for q, y, rr in ((8, 0, 2.3), (8, 2.9, 1.75), (8, 5, 1.3)):
        v.ball(q, CY + y + .6, 13, rr, "snow_block", "empty")
    v.set(6, CY + 5, 13, "orange_concrete"); v.box(7, CY + 7, 12, 9, CY + 7, 14, "black_concrete"); v.set(8, CY + 8, 13, "black_concrete")
    flat = (v.Y == CY) & np.roll(v.a, 1, 1).__eq__(B("snow_block")) & (d < R)
    v.put(flat & (n2 > .55), "snow[layers=1]", "empty"); v.put(flat & (n2 > .72), "snow[layers=2]", "snow[layers=1]")
    return v


def logic(p: Pack):
    f = p.f
    f("hub/put", f"""
        execute in overworld run tp @s {P(SPAWN)} 0
        execute in overworld run spawnpoint @s 0 {CY} 27 180 0
        execute if score #run g matches 1.. run return 0
        {title("@s", "The Last Adventure", "He has heard you coming", "gold", (10, 70, 20))}
        execute at @s run playsound minecraft:music_disc.cat record @s ~ ~ ~ 0.5 1 1
        """)
    doors = ""
    for k, (px, pz, ax) in enumerate(DOOR):
        box = f"x={px},y={CY},z={pz-1},dx=0,dy=3,dz=2" if ax == "x" else f"x={px-1},y={CY},z={pz},dx=2,dy=3,dz=0"
        doors += f"execute if entity @a[{box}] run return run function {NS}:go{k+1}\n"
    # Lamps are lit here, not in won*: that runs while the village chunks are still unloaded, so a setblock there does nothing.
    lamps = "".join(f"execute if score #done{k+1} g matches 1 if block {x} {CY+2} {z} redstone_lamp run function {NS}:hub/glow{k+1}\n" for k, (x, z) in enumerate(LAMP))
    f("hub/tick", lamps + doors + f"""
        execute as @a at @s if entity @s[y=-200,dy={CY+200-14}] run tp @s {P(SPAWN)} 0
        execute if score #bell g matches 1.. run return run function {NS}:hub/ring
        execute if score #done g matches 6.. if entity @a[x=-2,y={CY-1},z=-2,dx=4,dy=3,dz=4] run scoreboard players set #bell g 1
        """)
    f("hub/ring", f"""
        scoreboard players add #bell g 1
        execute if score #bell g matches 2 run title @a times 10 60 20
        execute if score #bell g matches 2 run title @a subtitle {T("It can be heard above the clouds", "gray")}
        execute if score #bell g matches 2 run title @a title {T("The bell rings", "gold")}
        execute if score #bell g matches 2 run playsound block.bell.use master @a 0 {CY+8} 0 10 0.5 1
        execute if score #bell g matches 32 run playsound block.bell.use master @a 0 {CY+8} 0 10 0.5 1
        execute if score #bell g matches 62 run playsound block.bell.use master @a 0 {CY+8} 0 10 0.5 1
        execute if score #bell g matches 80 run playsound entity.ravager.roar master @a 0 {CY+8} 0 10 0.5 1
        execute if score #bell g matches 60.. run particle cloud 0 {CY} 0 8 1 8 0.2 40 force
        execute if score #bell g matches 110.. run function {NS}:boss/go
        execute if score #bell g matches 110.. run scoreboard players set #bell g 0
        """)
    for k, (x, z) in enumerate(LAMP):
        f(f"hub/glow{k+1}", f"""
            setblock {x} {CY+2} {z} shroomlight
            particle end_rod {x} {CY+3} {z} 0.3 1 0.3 0.1 80 force
            playsound block.bell.use master @a 0 {CY+8} 0 5 0.7 1
            """)
        f(f"hub/lit{k+1}", f"""
            execute if score #done g matches 1..5 run tellraw @a ["",{{"text":"Lights on: ","color":"gray"}},{{"score":{{"name":"#done","objective":"g"}},"color":"yellow"}},{{"text":" of 6","color":"gray"}}]
            execute if score #done g matches 6 run time set 12800
            execute if score #done g matches 6 run tellraw @a {T("All six lights burn. Stand under the great bell to ring it.", "gold")}
            """)
    f("fireworks", "scoreboard players add #end g 1\n" + "\n".join(
        f"""summon firework_rocket {x} 106 {z} {{LifeTime:{lt},FireworksItem:{{id:"minecraft:firework_rocket",components:{{"minecraft:fireworks":{{flight_duration:1b,explosions:[{{shape:"{sh}",colors:[I;{c1},{c2}],has_trail:true,has_twinkle:true}}]}}}}}}}}"""
        for x, z, lt, sh, c1, c2 in [(-12, -12, 25, "large_ball", 3949738, 16777215), (12, -12, 30, "star", 16351261, 16776960), (0, -20, 35, "burst", 8439583, 16777215), (-18, 10, 28, "creeper", 8439583, 65280)]) + f"""
        execute if score #end g matches ..14 run schedule function {NS}:fireworks 30t
        """)
    hh = [17, 14, 11.5, 13, 15]
    f("setup", "kill @e[tag=deco]\n" + "\n".join(
        label(px + (.5 if ax == "z" else (3.6 if px < 0 else -2.6)), CY + [9, 8.6, 10.3, 11.6, 9, 8.6][k], pz + (3.6 if ax == "z" else .5), T(STAGES[k][1].upper(), STAGES[k][2], bold=True), 0 if ax == "z" else (-90 if px < 0 else 90), 3.2)
        for k, (px, pz, ax) in enumerate(DOOR)) + "\n" +
      label(-5.2, CY + 1.2, 21, json.dumps([{"text": "HOW TO WIN", "color": "gold", "bold": True}, {"text": "\nBeat all 6 doors, in any order.\nEvery win lights a lamp at the bell.\nThen ring it.", "color": "white", "bold": False}]), -25, 0.8) + "\n" +
      label(6.2, CY + 1.2, 21, json.dumps([{"text": "RULES", "color": "gold", "bold": True}, {"text": "\n1. You go everywhere together.\n2. Everybody has to make it.\n3. He has heard you coming.", "color": "white", "bold": False}]), 25, 0.8) + f"""
        scoreboard players set #st g 0
        """)
