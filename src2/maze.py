"""The Labyrinth: eight pages at midnight. He only moves while nobody is looking at him."""
import numpy as np
from kit import *
from core import *

X0, Y0, Z0, N, C = 3000, 80, 0, 13, 4            # N x N cells, 3 wide paths + 1 wall
MID = X0 + N * C // 2, Z0 + N * C // 2
HID = 6                                          # stage number


def carve(seed=11):
    r = np.random.default_rng(seed)
    open_ = set(); seen = {(6, 6)}; st = [(6, 6)]
    while st:
        c = st[-1]
        nb = [(c[0] + a, c[1] + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= c[0] + a < N and 0 <= c[1] + b < N and (c[0] + a, c[1] + b) not in seen]
        if not nb:
            st.pop(); continue
        n = nb[r.integers(len(nb))]
        open_.add(frozenset((c, n))); seen.add(n); st.append(n)
    deg = lambda c: sum(c in e for e in open_)
    dead = [(a, b) for a in range(N) for b in range(N) if deg((a, b)) == 1 and max(abs(a - 6), abs(b - 6)) >= 3]
    k = 0
    while k < 24:                                # extra openings so nobody gets cornered too easily
        a = (int(r.integers(N)), int(r.integers(N))); b = (a[0] + int(r.integers(2)), a[1]); b = b if b != a else (a[0], a[1] + 1)
        e = frozenset((a, b))
        if max(b) < N and e not in open_ and a not in dead and b not in dead:
            open_.add(e); k += 1
    pages = []
    while len(pages) < 8:                        # spread the pages out
        best = max(dead, key=lambda c: min([np.hypot(c[0] - q[0], c[1] - q[1]) for q in pages] + [np.hypot(c[0] - 6, c[1] - 6) * .6 + 2]) if c not in pages else -1)
        pages.append(best)
    return open_, pages


def centre(c):
    return X0 + c[0] * C + 2, Z0 + c[1] * C + 2


def build():
    S_ = N * C + 1
    v = Vol(X0 - 6, Y0 - 14, Z0 - 6, S_ + 12, 30, S_ + 12)
    op, pages = carve()
    d = np.maximum(abs(v.X - MID[0]), abs(v.Z - MID[1])); n = noise(v.s, 7, 2); n2 = noise((v.s[0], 1, v.s[2]), 5, 8)
    v.put((v.Y < Y0) & (v.Y >= Y0 - 3 - 8 * n * (1 - d / 40)) & (d <= 30 + 2 * n2), {"dirt": 3, "stone": 1, "coarse_dirt": 1})
    v.put((v.Y == Y0 - 1) & (d <= 30 + 2 * n2), {"podzol": 3, "coarse_dirt": 2, "grass_block": 2, "rooted_dirt": 1})
    inside = (v.X >= X0) & (v.X < X0 + S_) & (v.Z >= Z0) & (v.Z < Z0 + S_)
    hedge = {"dark_oak_leaves[persistent=true]": 5, "azalea_leaves[persistent=true]": 1, "mangrove_leaves[persistent=true]": 1}
    wall = inside & (((v.X - X0) % C == 0) | ((v.Z - Z0) % C == 0)) & (v.Y >= Y0)
    v.put(wall & (v.Y < Y0 + 5), hedge); v.put(wall & (v.Y == Y0 + 5) & (n2 > .5), hedge)
    v.put(wall & (v.Y < Y0 + 1), "mossy_stone_bricks")
    for e in op:
        a, b = tuple(e); ax, az = centre(a); bx, bz = centre(b)
        v.box(min(ax, bx) - 1, Y0, min(az, bz) - 1, max(ax, bx) + 1, Y0 + 6, max(az, bz) + 1, "air")
    v.put(inside & (v.Y >= Y0 + 5) & (v.Y < Y0 + 9), "barrier", "empty")
    # clearing with the exit in the middle
    q = np.hypot(v.X - MID[0], v.Z - MID[1])
    v.put((q <= 6) & (v.Y >= Y0) & (v.Y < Y0 + 10), "air"); v.put((q <= 6) & (v.Y == Y0 - 1), {"stone_bricks": 3, "mossy_stone_bricks": 2, "cracked_stone_bricks": 1}); v.put((q <= 1.6) & (v.Y == Y0 - 1), "obsidian")
    for k in range(6):
        a = k * np.pi / 3
        v.box(round(MID[0] + np.cos(a) * 5), Y0, round(MID[1] + np.sin(a) * 5), round(MID[0] + np.cos(a) * 5), Y0 + [3, 5, 2, 4, 5, 3][k], round(MID[1] + np.sin(a) * 5), "mossy_stone_bricks")
    v.set(MID[0] + 3, Y0, MID[1], "soul_campfire[lit=true]"); v.set(MID[0] - 3, Y0, MID[1], "soul_campfire[lit=true]")
    r = np.random.default_rng(1)
    for a in range(N):                           # sparse landmarks
        for b in range(N):
            x, z = centre((a, b))
            if max(abs(a - 6), abs(b - 6)) < 2 or (a, b) in pages:
                continue
            k = r.random()
            if k < .10: v.set(x, Y0, z - 0, "soul_lantern")
            elif k < .16: v.set(x + 1, Y0, z + 1, "jack_o_lantern[facing=south]")
            elif k < .21: v.set(x - 1, Y0, z - 1, "cobweb")
            elif k < .25: v.set(x + 1, Y0, z - 1, "skeleton_skull[rotation=%d]" % r.integers(16))
    v.put(inside & ((v.X - X0) % 4 == 2) & ((v.Z - Z0) % 4 == 2) & (v.Y == Y0 + 3), "light[level=5]", "empty")
    for x, z in map(centre, pages):
        v.set(x, Y0, z, "lectern[facing=south]" if False else "mossy_cobblestone_wall"); v.set(x, Y0 + 1, z, "candle[lit=true]")
    return v


def logic(p: Pack):
    f = p.f
    _, pages = carve()
    mx, mz = MID
    f("maze/init", f"""
        time set 18000
        scoreboard players set #pg g 0
        scoreboard players set #mt g 0
        scoreboard players set #ex g 0
        kill @e[tag=mz]
        """ + "\n".join(f"scoreboard players set #p{i} g 0" for i in range(8)) + f"\nfill {mx-1} {Y0-1} {mz-1} {mx+1} {Y0-1} {mz+1} obsidian")
    f("maze/stop", f"kill @e[tag=mz]\ntime set 1000\nfill {mx-1} {Y0-1} {mz-1} {mx+1} {Y0-1} {mz+1} obsidian\nexecute as @a at @s run stopsound @s ambient")
    f("maze/put", f"tp @s {mx+.5} {Y0} {mz+3.5} 180 0\nspawnpoint @s {mx} {Y0} {mz+3} 180 0")
    disp = lambda i: f"""summon item_display {centre(pages[i])[0]+.5} {Y0+1.9} {centre(pages[i])[1]+.5} {{Tags:["mz","page{i}"],billboard:"center",brightness:{{sky:15,block:15}},item:{{id:"minecraft:written_book",count:1}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}}}"""
    f("maze/begin", "\n".join(disp(i) for i in range(8)) + f"""
        summon enderman {X0+3} {Y0} {Z0+2.5} {{Tags:["mz","slim"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,NoGravity:1b}}
        tellraw @a {T("Find 8 pages. Then come back to the middle.", "gray", italic=True)}
        tellraw @a {T("He only moves while nobody is looking at him.", "red", italic=True)}
        """)
    f("maze/tick", f"""
        scoreboard players add #mt g 1
        execute if score #mt g matches 40 run function {NS}:maze/begin
        execute if score #mt g matches ..41 run return 0
        execute unless entity @a[scores={{fin=0}}] run return run function {NS}:maze/lost
        """ + "\n".join(f"execute if score #p{i} g matches 0 positioned {centre(q)[0]+.5} {Y0} {centre(q)[1]+.5} as @a[scores={{fin=0}},distance=..2,limit=1] run function {NS}:maze/get{i}" for i, q in enumerate(pages)) + f"""
        execute if score #mt g matches 160.. as @e[tag=slim] at @s run function {NS}:maze/slim
        execute if score #ex g matches 1 run function {NS}:maze/exit
        scoreboard players operation #q g = #mt g
        scoreboard players set #k g 60
        scoreboard players operation #q g %= #k g
        execute if score #q g matches 0 as @a[scores={{fin=0}}] at @s if entity @e[tag=slim,distance=..14] run playsound entity.warden.heartbeat ambient @s ~ ~ ~ 1 1
        execute if score #q g matches 30 as @a[scores={{fin=0}}] at @s if entity @e[tag=slim,distance=..8] run playsound entity.warden.heartbeat ambient @s ~ ~ ~ 1 1.2
        """)
    for i in range(8):
        f(f"maze/get{i}", f"""
            scoreboard players set #p{i} g 1
            scoreboard players add #pg g 1
            kill @e[tag=page{i}]
            playsound item.book.page_turn master @a ~ ~ ~ 1 0.8
            playsound ambient.cave ambient @a ~ ~ ~ 1 1
            title @a times 5 35 10
            title @a subtitle ["",{{"score":{{"name":"#pg","objective":"g"}},"color":"white"}},{{"text":" of 8 pages","color":"gray"}}]
            title @a title {T("")}
            execute as @a[scores={{fin=2}}] run function {NS}:maze/back
            execute if score #pg g matches 8.. run function {NS}:maze/open
            """)
        f(f"maze/drop{i}", f"scoreboard players set #p{i} g 0\nscoreboard players remove #pg g 1\nscoreboard players remove #rm g 1\n{disp(i)}")
    f("maze/back", f"scoreboard players set @s fin 0\ngamemode adventure @s\ntp @s {mx+.5} {Y0} {mz+3.5} 180 0\ntitle @s actionbar {T('You are back. Help your friend!', 'green')}")
    f("maze/open", f"""
        scoreboard players set #ex g 1
        fill {mx-1} {Y0-1} {mz-1} {mx+1} {Y0-1} {mz+1} sea_lantern
        title @a title {T("RUN TO THE MIDDLE", "red")}
        playsound entity.enderman.stare master @a {mx} {Y0} {mz} 50 0.7 1
        """)
    f("maze/exit", f"""
        particle end_rod {mx+.5} {Y0+4} {mz+.5} 0.4 5 0.4 0.02 10 force
        execute as @a[scores={{fin=0}},x={mx-1},y={Y0-1},z={mz-1},dx=2,dy=3,dz=2] run function {NS}:maze/safe
        execute unless entity @a[scores={{fin=0}}] if entity @a[scores={{fin=1}}] run function {NS}:won{HID}
        """)
    f("maze/safe", f"function {NS}:wait")
    # ---- him
    f("maze/slim", f"""
        scoreboard players set #seen g 0
        execute as @a[scores={{fin=0}},distance=..26] at @s facing entity @e[tag=slim,limit=1] feet positioned ^ ^ ^1 rotated as @s positioned ^ ^ ^-1 if entity @s[distance=..0.8] run function {NS}:maze/look
        execute if score #seen g matches 1 run return run scoreboard players add @s rt 1
        execute facing entity @p[scores={{fin=0}}] feet rotated ~ 0 run function {NS}:maze/step
        execute at @s as @a[scores={{fin=0}},distance=..1.5] run function {NS}:maze/caught
        scoreboard players operation #q g = #mt g
        scoreboard players set #k g 500
        scoreboard players operation #q g %= #k g
        execute if score #q g matches 0 unless entity @a[scores={{fin=0}},distance=..14] at @r[scores={{fin=0}}] run tp @s ~{C*3} {Y0} ~{C}
        """)
    f("maze/step", f"""
        execute if score #pg g matches 0..2 run tp @s ^ ^ ^0.11 ~ ~
        execute if score #pg g matches 3..5 run tp @s ^ ^ ^0.14 ~ ~
        execute if score #pg g matches 6..7 run tp @s ^ ^ ^0.17 ~ ~
        execute if score #pg g matches 8.. run tp @s ^ ^ ^0.21 ~ ~
        """)
    # line of sight: walk from the eyes towards him, stop at a hedge
    f("maze/look", f"""
        scoreboard players set #ray g 0
        execute at @s positioned ~ ~1.6 ~ facing entity @e[tag=slim,limit=1] eyes positioned ^ ^ ^0.5 run function {NS}:maze/ray
        """)
    f("maze/ray", f"""
        execute if entity @e[tag=slim,distance=..3.1] run return run scoreboard players set #seen g 1
        execute unless block ~ ~ ~ #air unless block ~ ~ ~ light run return 0
        scoreboard players add #ray g 1
        execute if score #ray g matches 60.. run return 0
        execute positioned ^ ^ ^0.5 run function {NS}:maze/ray
        """)
    f("maze/caught", f"""
        scoreboard players add @s deaths 1
        scoreboard players set @s fin 2
        playsound entity.enderman.scream master @s ~ ~ ~ 2 0.6
        playsound entity.enderman.stare master @a ~ ~ ~ 1 1
        effect give @s blindness 3 0 true
        title @s times 0 25 15
        title @s subtitle {T("Your friend must find a page to bring you back", "gray")}
        title @s title {T("He got you", "dark_red", bold=True)}
        gamemode spectator @s
        execute if entity @a[scores={{fin=0}}] run spectate @a[scores={{fin=0}},limit=1] @s
        execute as @e[tag=slim] run tp @s {X0+3} {Y0} {Z0+2.5}
        """)
    f("maze/lost", f"""
        execute if entity @a[scores={{fin=1}}] if score #ex g matches 1 run return run function {NS}:won{HID}
        scoreboard players set #rm g 2
        """ + "\n".join(f"execute if score #rm g matches 1.. if score #p{i} g matches 1 run function {NS}:maze/drop{i}" for i in range(8)) + f"""
        scoreboard players set #ex g 0
        fill {mx-1} {Y0-1} {mz-1} {mx+1} {Y0-1} {mz+1} obsidian
        execute as @a run function {NS}:maze/back
        scoreboard players set #mt g 41
        title @a times 5 50 15
        title @a subtitle {T("He took two pages back", "gray")}
        title @a title {T("Nobody left", "dark_red")}
        """)
