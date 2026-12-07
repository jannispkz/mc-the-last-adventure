"""SkyBlock: one island, one lava bucket, a grumpy trader and a fort full of archers."""
import numpy as np
from kit import *
from core import *

X0, Y0, Z0 = 0, 100, 1000            # players stand at Y0
SPAWN = (X0 + .5, Y0, Z0 + .5)
BOB = (X0 + 17, Y0, Z0 + 3)
FORT = (X0 + 20, Y0 + 2, Z0 + 46)
KEY = 'tripwire_hook[custom_data={key:1b},enchantment_glint_override=true,custom_name={text:"Fort Key",color:"gold",italic:false}]'


def build():
    v = Vol(X0 - 24, Y0 - 22, Z0 - 24, 72, 46, 94)
    for ox, oz in ((0, 0), (4, 0), (0, 4)):                           # the L-shaped island everybody remembers
        v.box(X0 - 2 + ox, Y0 - 3, Z0 - 2 + oz, X0 + 1 + ox, Y0 - 2, Z0 + 1 + oz, "dirt")
        v.box(X0 - 2 + ox, Y0 - 1, Z0 - 2 + oz, X0 + 1 + ox, Y0 - 1, Z0 + 1 + oz, "grass_block")
    v.set(X0, Y0 - 3, Z0, "bedrock")
    v.box(X0 - 1, Y0, Z0 + 6, X0 - 1, Y0 + 4, Z0 + 6, "oak_log")
    for dy, r in ((3, 2), (4, 2), (5, 1), (6, 1)):
        v.put((abs(v.X - X0 + 1) <= r) & (abs(v.Z - Z0 - 6) <= r) & (v.Y == Y0 + dy) & (abs(v.X - X0 + 1) + abs(v.Z - Z0 - 6) < 2 * r + (r == 2 and dy == 3)), "oak_leaves", "empty")
    v.set(X0 + 5, Y0, Z0 - 1, "chest[facing=west]")
    # Bob's island
    bx, by, bz = BOB
    d = np.hypot(v.X - bx, v.Z - bz); n = noise(v.s, 5, 3)
    v.put((d <= 4.6) & (v.Y < Y0) & (v.Y >= Y0 - 5 * (1 - (d / 5.2) ** 2) - 2 * n), {"sand": 1}); v.put((d <= 4.6) & (v.Y < Y0 - 1) & (v.Y >= Y0 - 5 * (1 - (d / 5.2) ** 2) - 2 * n), "sandstone")
    for a, c in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
        v.box(bx + a, Y0, bz + c, bx + a, Y0 + 3, bz + c, "spruce_fence")
    v.put((abs(v.X - bx) <= 3) & (abs(v.Z - bz) <= 3) & (v.Y == Y0 + 4), "white_wool"); v.put((abs(v.X - bx) <= 3) & (abs(v.Z - bz) <= 3) & (v.Y == Y0 + 4) & (v.X % 2 == 0), "red_wool")
    v.put((abs(v.X - bx) <= 2) & (abs(v.Z - bz) <= 2) & (v.Y == Y0 + 5), "white_wool"); v.set(bx, Y0 + 3, bz, "lantern[hanging=true]")
    v.set(bx + 2, Y0, bz, "barrel"); v.set(bx, Y0, bz + 3, "cactus")
    # the fort
    fx, fy, fz = FORT
    d = np.maximum(abs(v.X - fx), abs(v.Z - fz)); q = np.hypot(v.X - fx, v.Z - fz)
    v.put((q <= 11) & (v.Y < fy) & (v.Y >= fy - 12 * (1 - (q / 12) ** 2) - 3 * n - 1), {"stone": 4, "cobblestone": 2, "andesite": 1})
    v.put((d <= 8) & (v.Y == fy - 1), {"stone_bricks": 4, "mossy_stone_bricks": 1, "cracked_stone_bricks": 1})
    wall = (d == 8) & (v.Y >= fy) & (v.Y <= fy + 3)
    v.put(wall, {"stone_bricks": 5, "mossy_stone_bricks": 2, "cracked_stone_bricks": 1})
    v.put((d == 8) & (v.Y == fy + 4) & ((v.X + v.Z) % 2 == 0), "stone_bricks")
    v.put((d == 7) & (v.Y == fy + 2), "spruce_planks")                # archers' walkway
    v.box(fx - 1, fy, fz - 8, fx + 1, fy + 2, fz - 7, "air")
    for a in (-7, 7):
        for c in (-7, 7):
            v.box(fx + a - 1, fy, fz + c - 1, fx + a + 1, fy + 6, fz + c + 1, {"stone_bricks": 4, "mossy_stone_bricks": 1})
            v.box(fx + a, fy + 7, fz + c, fx + a, fy + 8, fz + c, "stone_brick_wall"); v.set(fx + a, fy + 9, fz + c, "lantern")
    v.box(fx - 7, fy, fz - 1, fx - 7, fy + 1, fz - 1, "spruce_planks")
    for k in range(3):
        v.set(fx - 6, fy + k, fz - 1, "ladder[facing=east]")
    v.put((d <= 2) & (v.Y == fy - 1), "gold_block"); v.put((d <= 1) & (v.Y == fy - 1), "iron_block"); v.set(fx, fy - 1, fz, "beacon")
    return v


def logic(p: Pack):
    f = p.f
    fx, fy, fz = FORT
    f("sky/init", f"""
        time set 1000
        gamerule random_tick_speed 0
        kill @e[tag=sky]
        schedule function {NS}:sky/fill 30t
        """)
    trades = [("cobblestone", 24, None, "iron_pickaxe", 1, "enchantments:{efficiency:3,unbreaking:3}"),
              ("cobblestone", 24, None, "shield", 1, ""), ("cobblestone", 20, None, "bow", 1, "enchantments:{power:2,infinity:1}"),
              ("cobblestone", 4, None, "arrow", 8, ""), ("cobblestone", 8, None, "lava_bucket", 1, ""),
              ("cobblestone", 64, 32, "tripwire_hook", 1, 'custom_data:{key:1b},enchantment_glint_override:true,custom_name:{text:"Fort Key",color:"gold",italic:false}')]
    rec = ",".join(f"""{{buy:{{id:"minecraft:{b}",count:{n}}},""" + (f"""buyB:{{id:"minecraft:{b}",count:{n2}}},""" if n2 else "") +
                   f"""sell:{{id:"minecraft:{s}",count:{k},components:{{{c}}}}},maxUses:9999,rewardExp:0b,xp:0,priceMultiplier:0f}}""" for b, n, n2, s, k, c in trades)
    arch = [(-7 + 2, -7), (5, -7), (-2, -7), (2, -7), (0, 7), (-7, 0), (7, 0)]
    f("sky/fill", f"""
        execute unless score #st g matches 2 run return 0
        kill @e[tag=sky]
        item replace block {X0+5} {Y0} {Z0-1} container.11 with lava_bucket
        item replace block {X0+5} {Y0} {Z0-1} container.13 with ice 2
        item replace block {X0+5} {Y0} {Z0-1} container.15 with bread 16
        summon villager {BOB[0]+.5} {BOB[1]} {BOB[2]+.5} {{Tags:["sky"],NoAI:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],CustomName:{T("Bob the Trader", "gold")},CustomNameVisible:1b,VillagerData:{{profession:"minecraft:mason",level:5,type:"minecraft:desert"}},Xp:250,Offers:{{Recipes:[{rec}]}}}}
        """ + "\n".join(f"""summon skeleton {fx+a+.5} {fy+3} {fz+c+.5} {{Tags:["sky","archer"],PersistenceRequired:1b,attributes:[{{id:"minecraft:follow_range",base:48}},{{id:"minecraft:movement_speed",base:0.12}}],equipment:{{head:{{id:"minecraft:iron_helmet",count:1,components:{{unbreakable:{{}}}}}},mainhand:{{id:"minecraft:bow",count:1,components:{{enchantments:{{punch:1}}}}}}}}}}""" for a, c in arch) + f"""
        tellraw @a ["",{{"text":"Goal: ","color":"gold"}},{{"text":"build a bridge to Bob, buy the Fort Key, then storm the fort. Everybody must stand on the beacon.","color":"white"}}]
        tellraw @a ["",{{"text":"Lost your lava, water or tools? ","color":"gray"}},{{"text":"[Get new ones]","color":"yellow","click_event":{{"action":"run_command","command":"trigger lava set 1"}}}}]
        """)
    f("sky/stop", f"""
        kill @e[tag=sky]
        function {NS}:build/sky/place
        kill @e[type=item]
        """)
    f("sky/put", f"""
        gamemode survival @s
        tp @s {P(SPAWN)} 180 10
        spawnpoint @s {X0} {Y0} {Z0} 180 0
        scoreboard players set @s lava 0
        """)
    f("sky/tick", f"""
        scoreboard players enable @a lava
        execute as @a[scores={{lava=1..}}] run function {NS}:sky/lava
        execute as @a at @s if entity @s[y=-200,dy={Y0+200-24}] run function {NS}:sky/fell
        execute as @a[x={fx-2},y={fy},z={fz-2},dx=4,dy=3,dz=4] run function {NS}:sky/beacon
        """)
    f("sky/lava", f"""
        scoreboard players set @s lava 0
        execute unless entity @a[nbt={{Inventory:[{{id:"minecraft:lava_bucket"}}]}}] run give @s lava_bucket
        execute unless entity @a[nbt={{Inventory:[{{id:"minecraft:ice"}}]}}] run give @s ice 2
        execute unless items entity @s container.* #pickaxes run give @s wooden_pickaxe
        """)
    f("sky/fell", f"""
        scoreboard players add @s fall 1
        tp @s {P(SPAWN)} 180 10
        playsound entity.enderman.teleport player @s {P(SPAWN)} 1 1
        """)
    f("sky/beacon", f"""
        execute unless entity @a[nbt={{Inventory:[{{id:"minecraft:tripwire_hook"}}]}}] run return run title @s actionbar {T("You need the Fort Key from Bob", "red")}
        execute store result score #n g if entity @a
        execute store result score #m g if entity @a[x={fx-2},y={fy},z={fz-2},dx=4,dy=3,dz=4]
        execute if score #m g < #n g run return run title @s actionbar {T("Waiting for your friend", "yellow")}
        function {NS}:won2
        """)
