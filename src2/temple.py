"""The Temple: invisible path, echo hall, minefield, riddle door, boulder run."""
import numpy as np
from kit import *
from core import *

X0, Y = 0, 60                        # players stand at y = Y
Z1, Z2, Z3, Z4, Z5 = -1000, -1100, -1200, -1300, -1400
SAND = {"sandstone": 5, "cut_sandstone": 2, "smooth_sandstone": 2}
DARK = {"deepslate_bricks": 5, "cracked_deepslate_bricks": 1, "deepslate_tiles": 2}


def hall(x1, z1, x2, z2, h, wall, floor, depth=3, roof=None):
    v = Vol(x1 - 2, Y - depth - 2, z1 - 2, x2 - x1 + 5, h + depth + 5, z2 - z1 + 5)
    v.put(True, wall)
    v.box(x1, Y, z1, x2, Y + h - 1, z2, "air")
    v.box(x1, Y - 1, z1, x2, Y - 1, z2, floor)
    if roof:
        v.box(x1, Y + h, z1, x2, Y + h, z2, roof)
    return v


# ---------------------------------------------------------------- room 1
C1, R1 = 7, 9


def paths(n=10, seed=5):
    r = np.random.default_rng(seed); out = []
    for _ in range(n):
        c, cells = int(r.integers(0, C1)), []
        last = None
        for row in range(R1):
            cells.append((c, row))
            if row == R1 - 1:
                break
            room = [d for d in (-5, -4, -3, -2, 2, 3, 4, 5) if 0 <= c + d < C1]
            if row % 2 == 1:                       # long sideways steps on every other row, so no shortcuts touch
                d = int(r.choice(room))
                for k in range(abs(d)):
                    c += np.sign(d); cells.append((int(c), row))
        out.append([(int(a), int(b)) for a, b in cells])
    return out


def room1():
    v = hall(X0 - 14, Z1 - 12, X0 + 20, Z1 + 39, 9, SAND, {"smooth_sandstone": 3, "cut_sandstone": 1}, 16)
    v.box(X0 - 14, Y, Z1 - 12, X0 - 1, Y + 8, Z1 + 39, SAND)                   # solid, then carve the two map rooms
    v.box(X0, Y - 15, Z1, X0 + 20, Y - 1, Z1 + 26, "air")
    v.box(X0, Y - 15, Z1, X0 + 20, Y - 14, Z1 + 26, "lava")
    for z in (Z1 - 12, Z1 + 30):
        v.box(X0 - 13, Y, z, X0 - 2, Y + 11 - 2, z + 9, "air")
        v.box(X0 - 13, Y - 1, z, X0 - 2, Y - 1, z + 9, "cut_sandstone")
        dz = z if z < Z1 else z + 8                                             # doorway tucked behind the corner
        v.box(X0 - 2, Y, dz, X0 - 1, Y + 2, dz + 1, "air")
        v.box(X0 - 14, Y, z, X0 - 14, Y + 9, z + 9, "chiseled_sandstone")
    tiles1(v)
    for x in (X0 + 2, X0 + 10, X0 + 18):
        for z in (Z1 - 8, Z1 + 33):
            v.box(x, Y, z, x, Y + 8, z, "cut_sandstone"); v.set(x, Y + 4, z - 1, "wall_torch[facing=north]")
    v.lights(4, 13)
    return v


def tiles1(v):
    cx, cz = (v.X - X0) // 3, (v.Z - Z1) // 3
    m = (v.X >= X0) & (v.X <= X0 + 20) & (v.Z >= Z1) & (v.Z <= Z1 + 26) & (v.Y == Y - 1)
    v.put(m, "smooth_red_sandstone"); v.put(m & ((cx + cz) % 2 == 0), "smooth_sandstone")


def logic1(p):
    f = p.f
    PA = paths()
    disp = [(X0 - 14, Z1 - 12 + 1), (X0 - 14, Z1 + 30 + 1)]
    for i, path in enumerate(PA):
        b = f"fill {X0} {Y-2} {Z1} {X0+20} {Y-2} {Z1+26} coal_block\n"
        for c, r in path:
            b += f"fill {X0+3*c} {Y-2} {Z1+3*r} {X0+3*c+2} {Y-2} {Z1+3*r+2} gold_block\n"
        for x, z in disp:
            b += f"fill {x} {Y} {z} {x} {Y+8} {z+6} black_concrete\n"
            for c, r in path:
                b += f"setblock {x} {Y+r} {z+c} sea_lantern\n"
        f(f"temple/r1/v{i}", b)
    f("temple/r1/lay", "\n".join(f"fill {X0+3*c} {Y-1} {Z1+3*r} {X0+3*c+2} {Y-1} {Z1+3*r+2} {'smooth_sandstone' if (c+r) % 2 == 0 else 'smooth_red_sandstone'}" for c in range(C1) for r in range(R1)))
    f("temple/r1/roll", f"""
        execute store result score #v g run random value 0..{len(PA)-1}
        """ + "\n".join(f"execute if score #v g matches {i} run function {NS}:temple/r1/v{i}" for i in range(len(PA))))
    f("temple/r1/init", f"""
        kill @e[tag=tile]
        function {NS}:temple/r1/lay
        function {NS}:temple/r1/roll
        """ + "\n".join(f"""summon marker {X0+3*c+1.5} {Y} {Z1+3*r+1.5} {{Tags:["tile","tpl"]}}""" for c in range(C1) for r in range(R1)) + f"""
        tellraw @a {T("A map of the safe tiles hangs behind the corner. Somebody should read it out.", "gold", italic=True)}
        """)
    onfloor = f"x={X0},y={Y-1},z={Z1},dx=20,dy=6,dz=26"
    end = f"x={X0},y={Y-1},z={Z1+28},dx=20,dy=8,dz=12"
    # A wrong tile breaks as soon as a player is above it, also in mid-air: sprint jumping used to outrun a check that needed OnGround.
    # A player whose centre hangs over a hole also breaks the wrong tiles under their corners, so the seam between two columns holds nobody up.
    on = f"execute as @a[{onfloor},gamemode=!spectator] at @s"
    f("temple/r1/tick", f"""
        {on} positioned ~ {Y} ~ if block ~ ~-2 ~ coal_block run function {NS}:temple/r1/trap
        """ + "\n".join(f"{on} if block ~ {Y-1} ~ #air positioned ~{a} {Y} ~{b} if block ~ ~-2 ~ coal_block run function {NS}:temple/r1/trap" for a in (-.3, .3) for b in (-.3, .3)) + f"""
        execute as @a at @s if entity @s[y=-60,dy={Y+60-9}] run function {NS}:temple/r1/fell
        execute store result score #n g if entity @a
        execute store result score #m g if entity @a[x={X0-14},y={Y-1},z={Z1+28},dx=35,dy=10,dz=12]
        execute if score #m g = #n g run function {NS}:temple/next
        """)
    f("temple/r1/trap", f"""
        playsound entity.zombie.break_wooden_door block @a ~ ~ ~ 0.7 0.6
        execute as @e[tag=tile,distance=..2.6,limit=1,sort=nearest] at @s run fill ~-1 ~-2 ~-1 ~1 ~-1 ~1 air destroy
        kill @e[type=item]
        """)
    f("temple/r1/fell", f"""
        scoreboard players add @s fall 1
        function {NS}:temple/put
        function {NS}:temple/r1/lay
        execute at @s run playsound entity.generic.burn player @s ~ ~ ~ 1 1
        execute store result score #n g if entity @a
        execute if score #n g matches 1 run return run function {NS}:temple/r1/redo
        execute if entity @a[{onfloor}] run return run function {NS}:temple/r1/redo
        function {NS}:temple/r1/roll
        title @a actionbar {T("The path has changed!", "gold")}
        """)
    f("temple/r1/redo", "\n".join(f"execute if score #v g matches {i} run function {NS}:temple/r1/v{i}" for i in range(len(PA))))


# ---------------------------------------------------------------- room 2
PAD = [("red", -9, -9, .7), ("blue", 9, -9, .94), ("lime", -9, 9, 1.19), ("yellow", 9, 9, 1.41)]


def room2():
    v = hall(X0 - 13, Z2 - 13, X0 + 13, Z2 + 13, 10, DARK, {"polished_deepslate": 4, "deepslate_tiles": 1})
    v.put((np.hypot(v.X - X0, v.Z - Z2) <= 4) & (v.Y == Y - 1), "chiseled_deepslate"); v.put((np.hypot(v.X - X0, v.Z - Z2) <= 3) & (v.Y == Y - 1), "gold_block")
    for c, x, z, _ in PAD:
        v.box(X0 + x - 3, Y - 1, Z2 + z - 3, X0 + x + 3, Y - 1, Z2 + z + 3, f"{c}_concrete")
        v.box(X0 + x - 2, Y - 1, Z2 + z - 2, X0 + x + 2, Y - 1, Z2 + z + 2, "black_concrete")
        sx = np.sign(x) * 13
        v.box(X0 + sx + np.sign(x), Y, Z2 + z - 3, X0 + sx + np.sign(x), Y + 7, Z2 + z + 3, f"{c}_concrete")
    v.lights(3, 12)
    return v


def logic2(p):
    f = p.f
    f("temple/r2/init", f"""
        scoreboard players set #rd g 1
        function {NS}:temple/r2/new
        tellraw @a {T("The hall plays a tune. Walk over the pads to play it back. Six rounds.", "gold", italic=True)}
        """)
    LEN = [4, 5, 6, 7, 8, 5]
    f("temple/r2/new", "\n".join(f"execute if score #rd g matches {i+1} run scoreboard players set #len g {n}" for i, n in enumerate(LEN)) + f"""
        scoreboard players set #sm g 0
        scoreboard players set #sc g 0
        scoreboard players set #ix g 0
        execute store result score #q0 g run random value 0..3
        """ + "\n".join(f"execute store result score #q{i} g run random value 1..3\nscoreboard players operation #q{i} g += #q{i-1} g\nscoreboard players operation #q{i} g %= #4 g" for i in range(1, 8)) +
      "\n" + "\n".join(f"function {NS}:temple/r2/off{k}" for k in range(4)))
    f("temple/r2/pick", "\n".join(f"execute if score #ix g matches {i} run scoreboard players operation #cur g = #q{i} g" for i in range(8)))
    for k, (c, x, z, pitch) in enumerate(PAD):
        f(f"temple/r2/on{k}", f"""
            fill {X0+x-2} {Y-1} {Z2+z-2} {X0+x+2} {Y-1} {Z2+z+2} sea_lantern
            playsound block.note_block.bell master @a {X0+x} {Y+1} {Z2+z} 3 {pitch} 1
            particle dust{{color:[{dict(red='1.0,0.1,0.1',blue='0.2,0.3,1.0',lime='0.3,1.0,0.2',yellow='1.0,0.9,0.1')[c]}],scale:3}} {X0+x} {Y+3} {Z2+z} 1.5 2 1.5 0 80 force
            """)
        f(f"temple/r2/off{k}", f"fill {X0+x-2} {Y-1} {Z2+z-2} {X0+x+2} {Y-1} {Z2+z+2} black_concrete")
        f(f"temple/r2/press{k}", f"""
            function {NS}:temple/r2/on{k}
            scoreboard players set #sc g 0
            function {NS}:temple/r2/want
            execute unless score #cur g matches {k} run return run function {NS}:temple/r2/wrong
            scoreboard players add #ix g 1
            execute if score #ix g = #len g run function {NS}:temple/r2/right
            """)
    f("temple/r2/want", f"""
        scoreboard players operation #kp g = #ix g
        execute if score #rd g matches 6 run function {NS}:temple/r2/flip
        function {NS}:temple/r2/pick
        scoreboard players operation #ix g = #kp g
        """)
    f("temple/r2/flip", "scoreboard players operation #ix g *= #-1 g\nscoreboard players operation #ix g += #len g\nscoreboard players remove #ix g 1")
    f("load", "scoreboard players set #-1 g -1")
    f("temple/r2/wrong", f"""
        playsound block.note_block.bass master @a {X0} {Y} {Z2} 3 0.5 1
        playsound entity.elder_guardian.curse master @a {X0} {Y} {Z2} 0.6 1.4 0.6
        title @a actionbar {T("Wrong! New tune.", "red")}
        function {NS}:temple/r2/new
        """)
    f("temple/r2/right", f"""
        playsound entity.player.levelup master @a {X0} {Y} {Z2} 3 1.4 1
        scoreboard players add #rd g 1
        execute if score #rd g matches 7.. run return run function {NS}:temple/next
        title @a actionbar {T("Correct!", "green")}
        function {NS}:temple/r2/new
        """)
    body = "scoreboard players add #sc g 1\n"
    # state 0: breathe, announce
    body += f"""
        execute if score #sm g matches 0 if score #sc g matches 25 unless score #rd g matches 6 run title @a title {T("Watch", "gold")}
        execute if score #sm g matches 0 if score #sc g matches 25 if score #rd g matches 6 run title @a subtitle {T("Last round: play it BACKWARDS", "red")}
        execute if score #sm g matches 0 if score #sc g matches 25 if score #rd g matches 6 run title @a title {T("Watch", "gold")}
        execute if score #sm g matches 0 if score #sc g matches 70.. run function {NS}:temple/r2/show
        execute if score #sm g matches 1 run function {NS}:temple/r2/play
        execute if score #sm g matches 2 run function {NS}:temple/r2/input
        """
    f("temple/r2/tick", body)
    f("temple/r2/show", "scoreboard players set #sm g 1\nscoreboard players set #sc g 0\nscoreboard players set #ix g 0")
    f("temple/r2/play", f"""
        execute if score #sc g matches 1 run function {NS}:temple/r2/pick
        """ + "\n".join(f"execute if score #sc g matches 1 if score #cur g matches {k} run function {NS}:temple/r2/on{k}\nexecute if score #sc g matches 9 if score #cur g matches {k} run function {NS}:temple/r2/off{k}" for k in range(4)) + f"""
        execute if score #sc g matches 12.. run scoreboard players add #ix g 1
        execute if score #sc g matches 12.. run scoreboard players set #sc g 0
        execute if score #ix g >= #len g run function {NS}:temple/r2/go
        """)
    f("temple/r2/go", f"""
        scoreboard players set #sm g 2
        scoreboard players set #sc g 0
        scoreboard players set #ix g 0
        title @a title {T("Your turn", "green")}
        """ + "\n".join(f"scoreboard players set #on{k} g 1" for k in range(4)))
    b = ""
    for k, (c, x, z, _) in enumerate(PAD):
        reg = f"@a[x={X0+x-2},y={Y-1},z={Z2+z-2},dx=4,dy=2,dz=4]"
        b += f"""execute unless entity {reg} if score #on{k} g matches 1 run function {NS}:temple/r2/off{k}
            execute unless entity {reg} run scoreboard players set #on{k} g 0
            execute if score #sm g matches 2 if entity {reg} unless score #on{k} g matches 1 run function {NS}:temple/r2/step{k}
            """
        f(f"temple/r2/step{k}", f"scoreboard players set #on{k} g 1\nfunction {NS}:temple/r2/press{k}")
    f("temple/r2/input", b + f"execute if score #sm g matches 2 if score #sc g matches 160.. run function {NS}:temple/r2/wrong")


# ---------------------------------------------------------------- room 3
C3, R3 = 9, 13
CODE = ["quartz_block", "blue_wool", "lime_wool", "red_wool", "purple_wool", "orange_wool", "cyan_wool", "pink_wool", "brown_wool"]
NCOL = ["white", "#3355ff", "#118811", "#dd2222", "#7722aa", "#aa5500", "#118899", "black", "black"]


def fields(n=8, seed=3, density=.23):
    """Minesweeper boards where a safe way across can be worked out by pure logic."""
    r = np.random.default_rng(seed); out = []
    cells = [(c, q) for c in range(C3) for q in range(R3)]
    nb = {(c, q): [(c + a, q + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and 0 <= c + a < C3 and 0 <= q + b < R3] for c, q in cells}
    while len(out) < n:
        m = {x for x in cells if 0 < x[1] < R3 - 1 and r.random() < density}
        num = {x: sum(y in m for y in nb[x]) for x in cells}
        seen, mines, safe, sub = set(), set(), {(c, 0) for c in range(C3)}, 0

        def open_(x):
            st = [x]
            while st:
                y = st.pop()
                if y in seen:
                    continue
                seen.add(y)
                if num[y] == 0:
                    st += nb[y]
        while True:
            new = [x for x in safe if x not in seen and (x[1] == 0 or any((x[0] + a, x[1] + b) in seen for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))))]
            for x in new:
                open_(x)
            S = []
            for x in seen:
                u = frozenset(y for y in nb[x] if y not in seen and y not in mines and y not in safe)
                k = num[x] - sum(y in mines for y in nb[x])
                if u:
                    S.append((u, k))
            S = list(set(S)); ch = bool(new)
            for u, k in S:
                if k == 0:
                    safe |= u; ch = True
                elif k == len(u):
                    mines |= u; ch = True
            if not ch:
                for u, k in S:
                    for w, j in S:
                        if u < w:
                            d = w - u
                            if j - k == 0: safe |= d; ch = True; sub += 1
                            elif j - k == len(d): mines |= d; ch = True; sub += 1
                    if ch: break
            if not ch:
                break
        if any(q == R3 - 1 for _, q in seen) and sub >= 2 and len(m) >= 19:
            out.append((m, num))
    return out


def room3():
    v = hall(X0, Z3 - 8, X0 + 17, Z3 + 33, 9, {"mud_bricks": 4, "packed_mud": 2, "brown_terracotta": 1}, "packed_mud", 4)
    cover3(v)
    for z in range(Z3 - 6, Z3 + 34, 8):
        for x in (X0 - 1, X0 + 18):
            v.box(x, Y + 3, z, x, Y + 4, z, "shroomlight")
    v.lights(4, 13)
    return v


def cover3(v):
    m = (v.X >= X0) & (v.X <= X0 + 17) & (v.Z >= Z3) & (v.Z <= Z3 + 25) & (v.Y == Y - 1)
    c = ((v.X - X0) // 2 + (v.Z - Z3) // 2) % 2 == 0
    v.put(m, "gray_concrete"); v.put(m & c, "light_gray_concrete")


def logic3(p):
    f = p.f
    F = fields()
    f("temple/r3/cover", "\n".join(f"fill {X0+2*c} {Y-1} {Z3+2*q} {X0+2*c+1} {Y-1} {Z3+2*q+1} {'light_gray_concrete' if (c+q) % 2 == 0 else 'gray_concrete'}" for c in range(C3) for q in range(R3)))
    for i, (m, num) in enumerate(F):
        f(f"temple/r3/v{i}", "\n".join(f"fill {X0+2*c} {Y-2} {Z3+2*q} {X0+2*c+1} {Y-2} {Z3+2*q+1} {'tnt' if (c, q) in m else CODE[num[c, q]]}" for c in range(C3) for q in range(R3)))
    f("temple/r3/new", f"""
        function {NS}:temple/r3/cover
        tag @e[tag=cell] remove open
        execute as @e[tag=cell] run data merge entity @s {{text:""}}
        execute store result score #v g run random value 0..{len(F)-1}
        """ + "\n".join(f"execute if score #v g matches {i} run function {NS}:temple/r3/v{i}" for i in range(len(F))) +
      f"\nexecute as @e[tag=first] at @s run function {NS}:temple/r3/open")
    f("temple/r3/init", "kill @e[tag=cell]\n" + "\n".join(
        label(X0 + 2 * c + 1, Y + .02, Z3 + 2 * q + .25, '""', 180, 6, "cell", f',Tags:["cell","tpl"{",\"first\"" if q == 0 else ""}]', -90).replace('Tags:["cell"],', '') for c in range(C3) for q in range(R3)) + f"""
        function {NS}:temple/r3/new
        tellraw @a {T("Minesweeper. You are the mouse. The numbers count the mines around a tile.", "gold", italic=True)}
        """)
    f("temple/r3/open", f"""
        execute if entity @s[tag=open] run return 0
        tag @s add open
        fill ~-1 {Y-1} ~-0.25 ~0 {Y-1} ~0.75 smooth_quartz
        """ + "\n".join(f"""execute if block ~-0.5 {Y-2} ~0.25 {CODE[k]} run return run data merge entity @s {{text:{{text:"{k}",color:"{NCOL[k]}",bold:true}}}}""" for k in range(1, 9)) + f"""
        execute as @e[tag=cell,tag=!open,distance=..2.95] at @s run function {NS}:temple/r3/open
        """)
    reg = f"x={X0},y={Y-1},z={Z3},dx=17,dy=5,dz=25"
    f("temple/r3/tick", f"""
        execute as @a[{reg},nbt={{OnGround:1b}}] at @s positioned ~ {Y+.02} ~-0.75 as @e[tag=cell,tag=!open,distance=..1.45,limit=1,sort=nearest] at @s run function {NS}:temple/r3/step
        execute store result score #n g if entity @a
        execute store result score #m g if entity @a[x={X0},y={Y-1},z={Z3+27},dx=17,dy=8,dz=8]
        execute if score #m g = #n g run function {NS}:temple/next
        """)
    f("temple/r3/step", f"""
        execute if block ~-0.5 {Y-2} ~0.25 tnt run return run function {NS}:temple/r3/boom
        playsound block.stone_button.click_on block @a ~ ~ ~ 1 1.3
        function {NS}:temple/r3/open
        """)
    f("temple/r3/boom", f"""
        particle explosion_emitter ~ ~1 ~0.75 0 0 0 0 1 force
        playsound entity.generic.explode master @a ~ ~ ~ 2 0.9 1
        scoreboard players add @p boom 1
        execute as @a run function {NS}:temple/put
        title @a actionbar {T("BOOM! New minefield.", "red")}
        function {NS}:temple/r3/new
        """)


# ---------------------------------------------------------------- room 4
DIAL = [("Zombie", "dark_green", "zombie_head", 5), ("Enderman", "dark_purple", "ender", 4), ("Creeper", "green", "creeper_head", 2), ("Skeleton", "white", "skeleton_skull", 7)]


def room4():
    v = hall(X0 - 17, Z4 - 17, X0 + 17, Z4 + 17, 12, {"stone_bricks": 5, "mossy_stone_bricks": 2, "cracked_stone_bricks": 1}, {"polished_andesite": 3, "stone_bricks": 2})
    for x in (-10, 0, 10):
        for z in (-8, 4):
            if x or z > 0:
                v.box(X0 + x - 1, Y, Z4 + z - 1, X0 + x + 1, Y + 11, Z4 + z + 1, {"mossy_cobblestone": 2, "stone_bricks": 3})
    lit = [(-16, 0, -16), (9, 0, 14), (16, 0, 2), (-3, 0, 12), (-12, 3, 0), (12, 2, -12), (3, 4, 6)]      # 7 burning
    off = [(15, 0, -15), (-14, 0, 9), (6, 0, -3), (-7, 0, -14)]
    for x, y, z in lit + off:
        for k in range(y):
            v.set(X0 + x, Y + k, Z4 + z, "dark_oak_log")
        v.set(X0 + x, Y + y, Z4 + z, f"red_candle[lit={'true' if (x, y, z) in lit else 'false'}]")
    pk = [(-15, 0, 15), (14, 0, 16), (16, 0, -9), (-16, 0, -5), (2, 0, 16), (-8, 5, 16), (8, 0, 8), (-5, 0, -9), (13, 4, 4)]           # 9 pumpkins
    ml = [(-9, 0, 12), (16, 0, 10), (5, 0, -10), (-13, 0, -12), (0, 0, 8)]                                            # 5 melons
    for (x, y, z), b in [(q, "pumpkin") for q in pk] + [(q, "melon") for q in ml]:
        if y:
            v.box(X0 + x, Y, Z4 + z, X0 + x, Y + y - 1, Z4 + z, "dark_oak_log")
        v.set(X0 + x, Y + y, Z4 + z, b)
    for k in range(4):                                         # dials on the north wall
        x = X0 - 6 + k * 4
        v.box(x - 1, Y, Z4 - 17, x + 1, Y + 4, Z4 - 17, "polished_blackstone"); v.set(x, Y + 1, Z4 - 16, "stone_button[face=wall,facing=south]")
        v.set(x, Y + 3, Z4 - 17, "black_concrete")
    v.box(X0 + 10, Y, Z4 - 17, X0 + 12, Y + 3, Z4 - 17, "gold_block"); v.set(X0 + 11, Y + 1, Z4 - 16, "polished_blackstone_button[face=wall,facing=south]")
    for x in (-12, 0, 12):
        for z in (-11, 1, 12):
            if v.get(X0 + x, Y + 8, Z4 + z) == "air":
                v.box(X0 + x, Y + 9, Z4 + z, X0 + x, Y + 11, Z4 + z, "iron_chain" if "iron_chain" in BLOCKS else "chain"); v.set(X0 + x, Y + 8, Z4 + z, "lantern[hanging=true]")
    v.lights(3, 12)
    return v


CLUES = [(-16.4, 8, -90, "A Creeper and a Zombie together\nare worth one Skeleton."), (17.4, 5, 90, "The Skeleton counts the candles\nthat still burn in this hall."),
         (0.5, 17.4, 180, "Take two Creepers and add one.\nNow you have a Zombie."), (-11, 17.4, 180, "The Enderman stole every pumpkin\nand paid one melon for each melon here.\nPumpkins minus melons.")]


def logic4(p):
    f = p.f
    s = lambda x, y, z, t, yaw, sz, tag="tpl", col="white", **k: label(x, y, z, json.dumps({"text": t, "color": col, **k}), yaw, sz, tag)
    f("temple/r4/init", "kill @e[tag=r4]\n" + "\n".join(f"scoreboard players set #d{k} g 1" for k in range(4)) + "\nscoreboard players set #lk g 0\n" +
      "\n".join(s(X0 + x, Y + 3, Z4 + z, t, yaw, 1.0, "r4", "#ffe9a8") for x, z, yaw, t in CLUES) + "\n" +
      "\n".join(s(X0 - 5.5 + k * 4, Y + 4.1, Z4 - 15.9, n, 0, 1.0, "r4", c, bold=True) for k, (n, c, _, _) in enumerate(DIAL)) + "\n" +
      "\n".join(label(X0 - 5.5 + k * 4, Y + 2.7, Z4 - 15.9, T("1", "gold", bold=True), 0, 3.5, "r4", f',Tags:["r4","tpl","dial{k}"]').replace('Tags:["r4"],', "") for k in range(4)) + "\n" +
      s(X0 + 11.5, Y + 2.6, Z4 - 15.9, "OPEN", 0, 1.6, "r4", "green", bold=True) + f"\ntellraw @a {T('Four monsters, four numbers. The walls know.', 'gold', italic=True)}")
    body = "execute if score #lk g matches 1.. run scoreboard players remove #lk g 1\n"
    for k in range(4):
        x = X0 - 6 + k * 4
        body += f"execute if block {x} {Y+1} {Z4-16} stone_button[powered=true] run function {NS}:temple/r4/press{k}\n"
        f(f"temple/r4/press{k}", f"""
            setblock {x} {Y+1} {Z4-16} stone_button[face=wall,facing=south]
            scoreboard players add #d{k} g 1
            execute if score #d{k} g matches 10.. run scoreboard players set #d{k} g 1
            playsound ui.button.click master @a {x} {Y+1} {Z4-16} 1 1.4
            """ + "\n".join(f"execute if score #d{k} g matches {n} as @e[tag=dial{k}] run data merge entity @s {{text:{{text:\"{n}\",color:\"gold\",bold:true}}}}" for n in range(1, 10)))
    body += f"execute if block {X0+11} {Y+1} {Z4-16} polished_blackstone_button[powered=true] run function {NS}:temple/r4/try"
    f("temple/r4/tick", body)
    ok = " ".join(f"if score #d{k} g matches {d[3]}" for k, d in enumerate(DIAL))
    f("temple/r4/try", f"""
        setblock {X0+11} {Y+1} {Z4-16} polished_blackstone_button[face=wall,facing=south]
        execute if score #lk g matches 1.. run return run title @a actionbar {T("The door is still angry. Wait.", "red")}
        execute {ok} run return run function {NS}:temple/next
        scoreboard players set #lk g 300
        playsound entity.elder_guardian.curse master @a {X0} {Y} {Z4} 2 1 1
        effect give @a darkness 4 0 true
        title @a actionbar {T("Wrong. The door locks itself for 15 seconds.", "red")}
        """)


# ---------------------------------------------------------------- room 5
L5 = 132


def room5():
    v = hall(X0 - 16, Z5 - 3, X0 + L5 + 12, Z5 + 3, 8, {"stone_bricks": 4, "mossy_stone_bricks": 3, "cracked_stone_bricks": 1, "cobblestone": 1}, {"cobblestone": 2, "mossy_cobblestone": 2, "stone": 1}, 4)
    r = np.random.default_rng(8)
    x, k = X0 + 12, 0
    while x < X0 + L5 - 6:
        t = [0, 1, 0, 2, 3, 0, 1, 4][k % 8]; k += 1
        if t == 0:                                  # lava trench
            w = 2 + (k > 6) + (k % 3 == 0)
            v.box(x, Y - 3, Z5 - 3, x + w - 1, Y - 1, Z5 + 3, "air"); v.box(x, Y - 3, Z5 - 3, x + w - 1, Y - 3, Z5 + 3, "lava"); x += w + 6
        elif t == 1:                                # hurdle
            v.box(x, Y, Z5 - 3, x, Y, Z5 + 3, "mossy_stone_bricks"); x += 6
        elif t == 2:                                # slalom walls
            for s in (1, -1, 1):
                v.box(x, Y, Z5 + 3 * s, x, Y + 4, Z5 - s, "chiseled_stone_bricks"); x += 6
        elif t == 3:                                # stepping stones over a long trench
            v.box(x, Y - 3, Z5 - 3, x + 9, Y - 1, Z5 + 3, "air"); v.box(x, Y - 3, Z5 - 3, x + 9, Y - 3, Z5 + 3, "lava")
            v.box(x + 2, Y - 1, Z5 - 1, x + 3, Y - 1, Z5 + 1, "mossy_cobblestone"); v.box(x + 6, Y - 1, Z5, x + 7, Y - 1, Z5 + 2, "mossy_cobblestone"); x += 15
        else:                                       # gates
            v.box(x, Y, Z5 - 3, x, Y + 7, Z5 + 3, "mossy_stone_bricks"); v.box(x, Y, Z5 - 2, x, Y + 2, Z5 - 1, "air"); x += 6
            v.box(x, Y, Z5 - 3, x, Y + 7, Z5 + 3, "mossy_stone_bricks"); v.box(x, Y, Z5 + 1, x, Y + 2, Z5 + 2, "air"); x += 7
    v.box(X0 + L5, Y - 1, Z5 - 3, X0 + L5 + 12, Y - 1, Z5 + 3, "gold_block")
    v.put((v.X == X0) & (v.Y == Y - 1) & (abs(v.Z - Z5) <= 3), "red_concrete")
    for x in range(X0 - 14, X0 + L5 + 10, 8):
        for s in (-1, 1):
            if v.get(x, Y + 4, Z5 + 3 * s) == "air":
                v.set(x, Y + 4, Z5 + 3 * s, f"wall_torch[facing={'south' if s < 0 else 'north'}]")
    v.lights(3, 13)
    return v


def logic5(p):
    f = p.f
    SP = 27                                         # boulder speed, hundredths of a block per tick
    f("temple/r5/init", f"""
        scoreboard players set #bz g -1600
        scoreboard players set #rl g 0
        kill @e[tag=rock]
        tag @a remove run
        """ + "\n".join(f"""summon block_display {X0-14} {Y+3.4} {Z5+.5} {{Tags:["rock","tpl"],teleport_duration:2,block_state:{{id:"minecraft:{b}"}},transformation:{{left_rotation:{{angle:{a}f,axis:[0f,0f,1f]}},right_rotation:[0f,0f,0f,1f],translation:[{-3.1*(np.cos(a)-np.sin(a)):.4f}f,{-3.1*(np.sin(a)+np.cos(a)):.4f}f,-3.3f],scale:[6.2f,6.2f,6.6f]}}}}""" for a, b in ((0, "cobblestone"), (.5236, "mossy_cobblestone"), (1.0472, "cobblestone"))) + f"""
        tellraw @a {T("Step over the red line when everybody is ready. Then run.", "gold", italic=True)}
        """)
    f("temple/r5/tick", f"""
        execute if score #rl g matches 0 if entity @a[scores={{fin=0}},x={X0+1},y={Y-4},z={Z5-4},dx={L5-2},dy=12,dz=8] run function {NS}:temple/r5/start
        execute if score #rl g matches 1 run function {NS}:temple/r5/roll
        execute as @a[scores={{fin=0}},x={X0+L5},y={Y-1},z={Z5-4},dx=14,dy=10,dz=8] run function {NS}:temple/r5/safe
        execute unless entity @a[scores={{fin=0}}] run function {NS}:temple/next
        """)
    f("temple/r5/start", f"""
        scoreboard players set #rl g 1
        scoreboard players set #bz g -1600
        tag @a[scores={{fin=0}}] add run
        title @a[scores={{fin=0}}] title {T("RUN!", "red", bold=True)}
        playsound entity.ravager.roar master @a {X0} {Y} {Z5} 3 0.6 1
        """)
    f("temple/r5/roll", f"""
        scoreboard players add #bz g {SP}
        execute store result storage {NS}:rock x double 0.01 run scoreboard players get #bz g
        function {NS}:temple/r5/move with storage {NS}:rock
        scoreboard players operation #q g = #bz g
        scoreboard players operation #q g %= #20 g
        execute if score #q g matches ..3 at @e[tag=rock,limit=1] run playsound block.grindstone.use master @a ~ ~ ~ 2 0.5
        execute if score #bz g matches {(L5+6)*100}.. run function {NS}:temple/r5/reset
        execute unless entity @a[tag=run] run function {NS}:temple/r5/reset
        """)
    f("temple/r5/move", f"""
        $execute positioned $(x) {Y+3.4} {Z5+.5} as @e[tag=rock] run tp @s ~ ~ ~
        $execute positioned $(x) {Y-4} {Z5-4} positioned ~-30 ~ ~ as @a[tag=run,dx=32,dy=12,dz=9] run function {NS}:temple/r5/crush
        execute as @a[tag=run] at @s if entity @s[y={Y-10},dy=8.4] run function {NS}:temple/r5/crush
        """)
    f("temple/r5/crush", f"""
        tag @s remove run
        scoreboard players add @s splat 1
        function {NS}:temple/put
        execute at @s run playsound entity.player.big_fall player @s ~ ~ ~ 1 0.6
        title @s actionbar {T("Squashed!", "red")}
        """)
    f("temple/r5/safe", f"""
        tag @s remove run
        playsound entity.player.levelup player @a ~ ~ ~ 1 1
        function {NS}:wait
        """)
    f("temple/r5/reset", f"""
        execute as @a[tag=run] run function {NS}:temple/r5/crush
        scoreboard players set #rl g 0
        execute as @e[tag=rock] run tp @s {X0-14} {Y+3.4} {Z5+.5}
        """)


ROOM = [("The Invisible Path", (X0 + 10.5, Y, Z1 - 5.5, 0)), ("The Echo Hall", (X0 + .5, Y, Z2 + .5, 0)), ("The Minefield", (X0 + 9, Y, Z3 - 4, 0)),
        ("The Riddle Door", (X0 + .5, Y, Z4 + 1.5, 180)), ("The Boulder", (X0 - 5, Y, Z5 + .5, -90))]


def build():
    return [room1(), room2(), room3(), room4(), room5()]


def logic(p: Pack):
    f = p.f
    f("temple/init", f"scoreboard players set #lv g 1\nscoreboard players set #tw g 0")
    f("temple/stop", "kill @e[tag=tpl]\nkill @e[tag=r4]\nkill @e[tag=rock]\ntag @a remove run")
    f("temple/put", "\n".join(f"execute if score #lv g matches {i+1} in overworld run tp @s {P(q)} 5" for i, (_, q) in enumerate(ROOM)) + f"\nexecute at @s run function {NS}:apart")
    f("temple/tick", f"""
        scoreboard players add #tw g 1
        execute if score #tw g matches ..30 run return 0
        """ + "\n".join(f"execute if score #tw g matches 31 if score #lv g matches {i+1} run function {NS}:temple/r{i+1}/init" for i in range(5)) + "\n" +
      "execute if score #tw g matches 31 run return 0\n" + "\n".join(f"execute if score #lv g matches {i+1} run return run function {NS}:temple/r{i+1}/tick" for i in range(5)))
    f("temple/next", f"""
        function {NS}:temple/stop
        scoreboard players add #lv g 1
        scoreboard players set #tw g 0
        execute if score #lv g matches 6.. run return run function {NS}:won4
        scoreboard players set @a fin 0
        gamemode adventure @a
        execute as @a run function {NS}:temple/put
        execute as @a at @s run playsound entity.player.levelup player @s ~ ~ ~ 0.7 1.2
        title @a times 5 45 15
        """ + "\n".join(f"execute if score #lv g matches {i+1} run title @a subtitle {T(n, 'gray')}\nexecute if score #lv g matches {i+1} run title @a title {T(f'Room {i+1} of 5', 'gold')}" for i, (n, _) in enumerate(ROOM)))
    for g in (logic1, logic2, logic3, logic4, logic5):
        g(p)
