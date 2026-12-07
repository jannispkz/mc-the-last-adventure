"""The Beanstalk: a hard spiral parkour. Every jump is checked against real sprint-jump physics."""
import numpy as np
from kit import *
from core import *

X0, Y0, Z0 = -1000, 62, 0          # foot of the stalk
PARTS = 5


THIN = [("end_rod[facing=up]", 1.0, .125), ("skeleton_skull", .5, .25), ("lantern", .5625, .1875), ("flower_pot", .375, .1875), ("decorated_pot", 1.0, .4375)]


def reach(dy, run=4):
    """Distance a player's centre travels in a sprint jump before falling below height dy (vanilla physics)."""
    v = 0.0
    for _ in range(run):
        v = (v + .1274) * .546
    x, y, vy, ground = 0.0, 0.0, .42, True
    for _ in range(60):
        if vy < 0 and y + vy < dy:
            return x
        v += .1274 + .2 if ground else .0255
        x += v; v *= .546 if ground else .91
        y += vy; vy = (vy - .08) * .98; ground = False
    return x


def gap(p, q):
    return np.hypot(max(abs(p[0] - q[0]) - p[3] - q[3], 0), max(abs(p[2] - q[2]) - p[3] - q[3], 0))


#            leaf thin blink ice  bean
MARGIN = [.85, .80, .80, .85, .32]      # spare reach per jump: smaller = harder
UP = [.78, .72, .74, .74, .62]
COUNT = [13, 13, 14, 13, 13]
RAD = 14.5


def plan(seed=4):
    """Platforms (x, top, z, half, kind, part, block) on a spiral, each reachable with a known spare margin."""
    r = np.random.default_rng(seed)
    cur = (X0 + .5, Y0 + 1.0, Z0 + .5 + 15, 1.9)
    out, cps, worst = [], [cur[:3]], 9
    by = Y0
    for part in range(PARTS):
        for j in range(COUNT[part] + 1):
            last = j == COUNT[part]
            up = int(r.choice([1, 0, -1], p=[UP[part], .94 - UP[part], .06]))
            if part == 0 and up < 0:
                up = 1
            blk, h, half = ("gold_block", 1.0, 1.9) if last else THIN[j % 5] if part == 1 else ("", 1.0, 1.0 if part == 2 else .5)
            by += up
            top = by + h
            if top - cur[1] > 1.0:
                by -= 1; top = by + h
            want = reach(top - cur[1]) + .6 - (MARGIN[part] if not last else .9) - r.uniform(0, .3)
            a0 = np.arctan2(cur[2] - Z0 - .5, cur[0] - X0 - .5)
            best = None
            for ix in range(int(cur[0]) - 9, int(cur[0]) + 10):
                for iz in range(int(cur[2]) - 9, int(cur[2]) + 10):
                    c = (ix + (0 if half == 1.0 else .5), top, iz + (0 if half == 1.0 else .5), half)
                    da = (np.arctan2(c[2] - Z0 - .5, c[0] - X0 - .5) - a0 + np.pi) % (2 * np.pi) - np.pi
                    if da <= 0:
                        continue
                    g = gap(cur, c); m = reach(top - cur[1]) + .6 - g
                    if m < MARGIN[part] - .1:
                        continue
                    rad = np.hypot(c[0] - X0 - .5, c[2] - Z0 - .5)
                    s = abs(g - want) * 2 + abs(rad - RAD - 1.6 * np.sin(len(out) * 1.3)) * .5
                    if best is None or s < best[0]:
                        best = (s, c, m)
            _, c, m = best
            worst = min(worst, m)
            kind = "cp" if last else ["leaf", "thin", "blinkA" if j % 2 else "blinkB", "ice", "bean"][part]
            out.append((*c, kind, part, blk, by))
            if last:
                cps.append(c[:3])
            cur = c
    plan.worst = worst
    return out, cps


def build():
    out, cps = plan()
    top = int(cps[-1][1])
    v = Vol(X0 - 30, Y0 - 24, Z0 - 30, 61, top - Y0 + 60, 61)
    X, Z = v.X - X0, v.Z - Z0
    # island at the foot
    d = np.hypot(X, Z); th = np.arctan2(Z, X); n = noise(v.s, 7, 9)
    isl = (d <= 9 + np.sin(th * 5)) & (v.Y <= Y0 - 2) & (v.Y > Y0 - 16 * (1 - (d / 11) ** 2) - 5 * n - 4)
    v.put(isl, {"stone": 5, "andesite": 1, "cobblestone": 1}); v.put(isl & (v.Y > Y0 - 6), "dirt"); v.put(isl & (v.Y == Y0 - 2), "moss_block")
    # three stems twisting round each other, thinning out towards the top
    H = top + 12
    for k in range(3):
        ph = v.Y * .075 + k * 2.094
        t = np.clip((v.Y - Y0) / (H - Y0), 0, 1)
        cx, cz = np.cos(ph) * (3.6 - 1.2 * t), np.sin(ph) * (3.6 - 1.2 * t)
        r_ = 2.9 - 1.0 * t
        m = ((X - cx) ** 2 + (Z - cz) ** 2 <= r_ ** 2) & (v.Y >= Y0 - 2) & (v.Y <= H)
        v.put(m, [{0: "green_terracotta", 1: "green_concrete", 2: "lime_terracotta"}[k], {0: "green_concrete", 1: "lime_terracotta", 2: "green_terracotta"}[k]])
    # cloud and castle gate at the top
    v.ball(X0, top + 12, Z0, 17, {"white_wool": 3, "white_concrete": 2, "snow_block": 2}, "empty", (1, .16, 1))
    for q in range(5):
        a = q * 1.256
        v.ball(X0 + np.cos(a) * 12, top + 12, Z0 + np.sin(a) * 12, 7, {"white_wool": 3, "white_concrete": 2, "snow_block": 2}, "empty", (1, .35, 1))
    v.put((np.hypot(X, Z) <= 26) & (v.Y > top + 14), "air")
    r = np.random.default_rng(2)
    path = np.array([(p[0], p[1], p[2]) for p in out] + cps)
    # decorative leaves, kept well away from every jump
    for y in range(Y0 + 6, top - 6, 4):
        for _ in range(3):
            a = r.uniform(0, 6.28); L = r.uniform(6, 10)
            c = np.array([X0 + np.cos(a) * L, y, Z0 + np.sin(a) * L])
            dd = np.hypot(path[:, 0] - c[0], path[:, 2] - c[2]); up = c[1] - path[:, 1]
            if ((dd < 7) & (up > -3) & (up < 6)).any():
                continue
            v.line((X0 + np.cos(a) * 3, y - 2, Z0 + np.sin(a) * 3), c, .8, "green_concrete", .5)
            v.ball(*c, r.uniform(1.8, 2.8), {"azalea_leaves[persistent=true]": 4, "flowering_azalea_leaves[persistent=true]": 1}, "empty", (1, .3, 1))
    boxes = []
    for (x, y, z, half, kind, part, blk, fy) in out:
        bx, bz = int(np.floor(x)), int(np.floor(z))
        if kind == "cp":
            q = np.maximum(abs(v.X + .5 - x), abs(v.Z + .5 - z))
            v.put((q <= 2) & (v.Y == fy), "moss_block"); v.put((q <= 2) & (q > 1) & (v.Y == fy), "lime_concrete"); v.set(bx, fy, bz, "gold_block")
        elif kind == "leaf":
            v.set(bx, fy, bz, "lime_concrete" if (bx + bz) % 2 else "green_concrete")
        elif kind == "thin":
            v.set(bx, fy, bz, blk)
            if blk == "lantern":                                      # falls off without something to stand on
                v.set(bx, fy - 1, bz, "iron_chain[axis=y]")
        elif kind == "ice":
            v.set(bx, fy, bz, "packed_ice")
        elif kind == "bean":
            v.set(bx, fy, bz, "gold_block" if (bx + bz) % 3 else "honeycomb_block")
        else:
            boxes.append((bx - 1, fy, bz - 1, kind))
            v.box(bx - 1, fy, bz - 1, bx, fy, bz, "red_stained_glass" if kind == "blinkA" else "air")
    v.put((v.X % 4 == 0) & (v.Z % 4 == 0) & (v.Y % 4 == 0) & (np.hypot(X, Z) < 9) & (v.Y > Y0) & (v.Y < top), "light[level=13]", "empty")
    # start pad
    sx, sy, sz = cps[0]
    v.put((np.maximum(abs(v.X + .5 - sx), abs(v.Z + .5 - sz)) <= 2) & (v.Y == Y0), "lime_concrete")
    v.line((X0, Y0 - 3, Z0 + 4), (X0, Y0 - 1, Z0 + 14), 1.1, "green_concrete", .8, "empty")
    return v, out, cps, boxes


def logic(p: Pack, out, cps, boxes):
    f = p.f
    bA = [b for b in boxes if b[3] == "blinkA"]; bB = [b for b in boxes if b[3] == "blinkB"]
    fill = lambda bs, m: "\n".join(f"fill {x} {y} {z} {x+1} {y} {z+1} {m}" for x, y, z, _ in bs)
    f("bean/init", f"scoreboard players set #bl g 0\nkill @e[tag=blinky]\nschedule function {NS}:bean/ghosts 30t")
    f("bean/ghosts", "kill @e[tag=blinky]\n" + "\n".join(
        f"""summon block_display {x+1} {y+.5} {z+1} {{Tags:["blinky"],block_state:{{id:"minecraft:{'red' if k == 'blinkA' else 'blue'}_concrete"}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.15f,-0.15f,-0.15f],scale:[0.3f,0.3f,0.3f]}}}}""" for x, y, z, k in boxes))
    f("bean/stop", "kill @e[tag=blinky]")
    def yaw(i, x, z):
        q = next(o for o in out if o[5] == i)
        return np.degrees(np.arctan2(-(q[0] - x), q[2] - z))
    f("bean/put", "\n".join(f"execute if score @s cp matches {i} in overworld run tp @s {x} {y+.05} {z} {yaw(i, x, z):.0f} 8" for i, (x, y, z) in enumerate(cps[:-1])) +
      f"\nexecute at @s run function {NS}:apart")
    f("bean/tick", f"""
        scoreboard players add #bl g 1
        execute if score #bl g matches 30 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1
        execute if score #bl g matches 35 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1.2
        execute if score #bl g matches 40 run function {NS}:bean/blue
        execute if score #bl g matches 70 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1
        execute if score #bl g matches 75 as @a at @s run playsound block.note_block.hat record @s ~ ~ ~ 0.6 1.2
        execute if score #bl g matches 80.. run function {NS}:bean/red
        execute as @a[scores={{fin=0}}] at @s run function {NS}:bean/player
        execute unless entity @a[scores={{fin=0}}] run function {NS}:won3
        """)
    f("bean/blue", fill(bA, "air") + "\n" + fill(bB, "blue_stained_glass") + "\nexecute as @a[scores={cp=2}] at @s run playsound block.note_block.pling record @s ~ ~ ~ 0.5 0.8")
    f("bean/red", "scoreboard players set #bl g 0\n" + fill(bB, "air") + "\n" + fill(bA, "red_stained_glass") + "\nexecute as @a[scores={cp=2}] at @s run playsound block.note_block.pling record @s ~ ~ ~ 0.5 1.2")
    body = ""
    for i, (x, y, z) in enumerate(cps):
        if i:
            body += f"execute if score @s cp matches {i-1} positioned {x} {y} {z} if entity @s[distance=..2.7,nbt={{OnGround:1b}}] run function {NS}:bean/cp{i}\n"
        if i < len(cps) - 1:
            body += f"execute if score @s cp matches {i} if entity @s[y=-60,dy={int(min(q[1] for q in out if q[5] == i)) + 60 - 4}] run return run function {NS}:bean/fall\n"
    f("bean/player", body)
    for i in range(1, len(cps)):
        f(f"bean/cp{i}", f"scoreboard players set @s cp {i}\n" + (f"""
            playsound block.note_block.pling player @s ~ ~ ~ 1 1.5
            title @s actionbar {T(f"Checkpoint {i} of {PARTS}", "green")}""" if i < len(cps) - 1 else f"""
            playsound entity.player.levelup player @a ~ ~ ~ 1 1
            function {NS}:wait"""))
    f("bean/fall", f"""
        scoreboard players add @s fall 1
        function {NS}:bean/put
        execute at @s run playsound entity.enderman.teleport player @s ~ ~ ~ 0.7 1
        title @s actionbar ["",{{"text":"Fall #","color":"gold"}},{{"score":{{"name":"@s","objective":"fall"}},"color":"gold"}}]
        """)
