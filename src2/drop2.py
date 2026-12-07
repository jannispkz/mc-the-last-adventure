"""Part 2 dropper: dense levels with one guaranteed, physically flyable route carved through them."""
import numpy as np
import dropper as D
from kit import *

D.NAMES = [("Down the Chimney", "red", 150), ("Tetris", "aqua", 180), ("The Aquarium", "blue", 190), ("Honeycomb", "gold", 200),
           ("Space", "light_purple", 210), ("Laser Grid", "green", 220), ("The Storm", "gray", 230), ("The Needle", "yellow", 245)]
D.POOL = [7, 6, 6, 5, 5, 5, 4, 4]
R = D.R
GAP = [3.0, 3.0, 2.8, 2.8, 3.0, 2.6, 2.6, 2.2]      # free radius around the route


def route(v, i, seed):
    """Fall with real physics while steering like a human (holding a direction for a while)."""
    best = None
    for s in range(400):
        r = np.random.default_rng(seed * 1000 + s)
        a = r.uniform(0, 6.28)
        x, z = np.cos(a) * 9.3, np.sin(a) * 9.3
        vx, vz = -np.cos(a) * .2, -np.sin(a) * .2
        y, vy, pts, t, hold, d = v.H + 1.0, 0.0, [], 0, 0, (0, 0)
        ok = True
        while y > D.FLOOR - 1:
            if hold <= 0:
                hold = r.integers(14, 26); k = r.uniform(0, 6.28); d = (np.cos(k), np.sin(k))
            hold -= 1
            vx += d[0] * .0196 * .85; vz += d[1] * .0196 * .85
            x += vx; z += vz; vx *= .91; vz *= .91
            vy = (vy - .08) * .98; y0 = y; y += vy
            for q in np.linspace(0, 1, 5):
                pts.append((x - vx * (1 - q), y0 + vy * q, z - vz * (1 - q)))
            if np.hypot(x, z) > R - 4.5:
                ok = False; break
        if not ok:
            continue
        p = np.array(pts); travel = np.hypot(np.diff(p[:, 0]), np.diff(p[:, 2])).sum()
        if best is None or travel > best[0]:
            best = (travel, p)
    return best[1]


def carve(v, i, pts, g):
    ys = v.Y.ravel()
    X, Z = v.X[:, 0, 0][:, None] - v.cx, v.Z[0, 0, :][None, :] - v.cz
    for j, y in enumerate(ys):
        if not D.FLOOR <= y < v.H - 2:
            continue
        near = pts[abs(pts[:, 1] - y) < 2.4]
        if len(near) == 0:
            continue
        m = np.zeros((v.s[0], v.s[2]), bool)
        for px, _, pz in near:
            m |= (X - px + .5) ** 2 + (Z - pz + .5) ** 2 <= g * g
        m &= (X ** 2 + Z ** 2 <= (R - .4) ** 2)
        v.a[:, j, :][m] = 1


def done(v, i, ledge, seed):
    v.put((v.d <= R) & (v.Y >= D.FLOOR) & (v.Y < 9), "air")       # breathing room above the pool
    pts = route(v, i, seed)
    carve(v, i, pts, GAP[i])
    end = pts[-1]
    r = D.POOL[i]
    e = np.array([end[0], end[2]]); n = np.hypot(*e)
    if n > R - r - 1:
        e *= (R - r - 1) / n
    ex, ez = v.cx + e[0], v.cz + e[1]
    q = np.hypot(v.X - ex, v.Z - ez)
    v.put((q <= r) & (v.Y >= D.FLOOR - 2) & (v.Y < D.FLOOR), "water")
    v.put((q > r) & (q <= r + 1.1) & (v.d <= R) & (v.Y == D.FLOOR - 1), "sea_lantern")
    v.put((v.d <= R) & (v.d > R - 6) & (v.Y == v.H), ledge)
    v.put((v.d <= R) & (v.Y > v.H) & (v.Y < v.H + 12), "air")
    v.lights(3, 15)
    v.pts = pts
    return v


def lv1(i):
    v = D.shaft(i, {"bricks": 8, "mud_bricks": 1, "granite": 1}, "gray_concrete")
    r = np.random.default_rng(31)
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall & (v.Y < 40), {"bricks": 4, "blackstone": 3, "coal_block": 1})
    col = ["red", "lime", "light_blue", "yellow", "magenta", "orange"]
    for k in range(26):                       # presents
        a, q, y = r.uniform(0, 6.28), r.uniform(0, 13), v.H - 14 - k * 5
        U, V, W = frame(v, (v.cx + np.cos(a) * q, y, v.cz + np.sin(a) * q), r.uniform(0, 90), r.uniform(-25, 25), 0)
        s = r.uniform(2.2, 3.8)
        b = (abs(U) <= s) & (abs(V) <= s * .8) & (abs(W) <= s) & (v.d <= R)
        c = k % 6
        v.put(b, f"{col[c]}_wool"); v.put(b & ((abs(U) < .8) | (abs(W) < .8)), f"{col[(c + 2) % 6] if c != 3 else 'red'}_concrete")
    for y in (104, 70, 34):                   # chimney grates
        v.put((v.d <= R) & (v.Y == y) & ((v.X % 4 == 0) | (v.Z % 4 == 0)), "polished_blackstone")
    for k in range(5):                        # candy canes sticking out of the wall
        a, y = r.uniform(0, 6.28), 124 - k * 22
        for t in np.linspace(0, 1, 40):
            v.ball(v.cx + np.cos(a) * (16 - 13 * t), y + 3 * np.sin(t * 3), v.cz + np.sin(a) * (16 - 13 * t), 1.1, "red_concrete" if int(t * 10) % 2 else "white_concrete")
    return done(v, i, "snow_block", 5)


def lv2(i):
    v = D.shaft(i, "black_concrete", "gray_concrete")
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall & (v.Y % 5 == 0), "gray_concrete"); v.put(wall & (abs(np.sin(v.th * 12)) < .1), "gray_concrete")
    P = {"cyan": [(0, 0), (1, 0), (2, 0), (3, 0)], "yellow": [(0, 0), (1, 0), (0, 1), (1, 1)], "purple": [(0, 0), (1, 0), (2, 0), (1, 1)],
         "lime": [(1, 0), (2, 0), (0, 1), (1, 1)], "red": [(0, 0), (1, 0), (1, 1), (2, 1)], "blue": [(0, 0), (0, 1), (1, 1), (2, 1)], "orange": [(2, 0), (0, 1), (1, 1), (2, 1)]}
    r = np.random.default_rng(12); names = list(P); S = 4
    for y in range(v.H - 22, 14, -17):
        for _ in range(9):
            n = names[r.integers(7)]; sh = P[n]; k = r.integers(4)
            ox, oz = r.integers(-5, 4), r.integers(-5, 4)
            for a, b in sh:
                for _k in range(k):
                    a, b = -b, a
                x, z = v.cx + (ox + a) * S, v.cz + (oz + b) * S
                cell = (v.X >= x) & (v.X < x + S) & (v.Z >= z) & (v.Z < z + S) & (v.Y >= y) & (v.Y < y + 2) & (v.d <= R)
                v.put(cell, f"{n}_concrete"); v.put(cell & ((v.X == x) | (v.Z == z)), f"{n}_wool")
    return done(v, i, "light_gray_concrete", 8)


def lv3(i):
    v = D.shaft(i, "blue_concrete", "smooth_sandstone")
    v.put((v.d > R) & (v.d <= R + 1.6), ["blue_concrete", "blue_concrete", "cyan_concrete", "light_blue_concrete"])
    r = np.random.default_rng(44)
    fish = [("orange", "white"), ("yellow", "black"), ("red", "white"), ("lime", "yellow"), ("magenta", "pink")]
    for k in range(22):                       # fish
        a, q, y = r.uniform(0, 6.28), r.uniform(1, 12), v.H - 16 - k * 7.6
        U, V, W = frame(v, (v.cx + np.cos(a) * q, y, v.cz + np.sin(a) * q), r.uniform(0, 360), 0, r.uniform(-15, 15))
        c, s = fish[k % 5]; z = r.uniform(.8, 1.25)
        body = (U / (6 * z)) ** 2 + (V / (3 * z)) ** 2 + (W / (2 * z)) ** 2 <= 1
        tail = (U < -5 * z) & (U > -9 * z) & (abs(V) < (-U / z - 4.4) * .9) & (abs(W) < 1)
        v.put((body | tail) & (v.d <= R), f"{c}_concrete"); v.put(body & (np.floor(U / 2) % 3 == 0) & (v.d <= R), f"{s}_concrete")
        v.put(body & (abs(U - 4 * z) < .8) & (abs(V - 1) < .8) & (abs(W) > 1), "black_concrete")
    for k in range(14):                       # coral branches from the wall
        a, y = r.uniform(0, 6.28), 12 + k * 12
        c = ["tube", "brain", "bubble", "fire", "horn"][k % 5]
        for b in range(3):
            v.line((v.cx + np.cos(a) * 16, y, v.cz + np.sin(a) * 16), (v.cx + np.cos(a + r.uniform(-.5, .5)) * r.uniform(5, 9), y + r.uniform(-2, 7), v.cz + np.sin(a + r.uniform(-.5, .5)) * r.uniform(5, 9)), 1.3, {"tube": "blue_concrete_powder", "brain": "pink_concrete_powder", "bubble": "purple_concrete_powder", "fire": "red_concrete_powder", "horn": "yellow_concrete_powder"}[c].replace("_powder", ""), .8)
    return done(v, i, "prismarine_bricks", 3)


def lv4x(i):
    v = D.shaft(i, "orange_concrete", "honeycomb_block")
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall, {"honeycomb_block": 3, "orange_concrete": 1, "yellow_concrete": 1})
    r = np.random.default_rng(23)
    for k, y in enumerate(range(v.H - 18, 13, -13)):
        a, sz = r.uniform(0, 3.14), [6, 5, 5.5][k % 3]
        x = ((v.X - v.cx) * np.cos(a) + (v.Z - v.cz) * np.sin(a) + r.uniform(0, 6)) / sz; z = (-(v.X - v.cx) * np.sin(a) + (v.Z - v.cz) * np.cos(a)) / sz
        e = np.ones(np.broadcast(x, z).shape) * 9
        for ox, oz in ((0, 0), (.5, .866)):                 # distance to the nearest hexagon edge
            u = (x - ox + .5) % 1 - .5; w = (z - oz + .866) % 1.732 - .866
            h = np.maximum(abs(u), abs(u) * .5 + abs(w) * .866)
            e = np.minimum(e, h)
        edge = e > .34
        full = ((np.floor(x * 1.0) + np.floor(z * 1.15)) % 3 == k % 3)
        lay = (v.d <= R) & (v.Y == y)
        v.put(lay & full, "honey_block" if k % 2 else "yellow_concrete"); v.put(lay & edge, "honeycomb_block"); v.put(lay & edge & (e > .42), "orange_concrete")
    for k in range(6):                                      # bees
        a, q, y = k * 2.2, 8, v.H - 30 - k * 27
        U, V, W = frame(v, (v.cx + np.cos(a) * q, y, v.cz + np.sin(a) * q), k * 70, 0, 0)
        b = (abs(U) <= 4.5) & (abs(V) <= 2.5) & (abs(W) <= 2.5) & (v.d <= R)
        v.put(b, "yellow_concrete"); v.put(b & (np.floor(U / 2) % 2 == 0), "brown_concrete"); v.put(b & (U > 3.6), "yellow_concrete"); v.put(b & (U > 3.6) & (abs(abs(W) - 1.6) < .7) & (abs(V) < 1), "black_concrete")
        v.put((abs(U) <= 2.5) & (abs(V - 3.2) < .6) & (abs(W) <= 6) & (v.d <= R), "white_stained_glass")
    return done(v, i, "honeycomb_block", 3)


def lv4(i):
    v = D.shaft(i, "black_concrete", "black_concrete")
    r = np.random.default_rng(70)
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall & (np.random.default_rng(1).random(v.s) < .035), "sea_lantern")
    v.put(wall & (noise(v.s, 12, 4) > .7), "purple_concrete"); v.put(wall & (noise(v.s, 9, 5) > .76), "blue_concrete")
    pl = [{"orange_concrete": 3, "yellow_concrete": 2}, {"blue_concrete": 3, "green_concrete": 2, "white_concrete": .5}, {"red_terracotta": 3, "red_concrete": 1}, {"light_blue_concrete": 1, "cyan_concrete": 1}, {"gray_concrete": 2, "light_gray_concrete": 2}]
    for k in range(13):
        a, q, y, s = k * 2.4, r.uniform(2, 11), v.H - 20 - k * 14, r.uniform(3.5, 6.5)
        x, z = v.cx + np.cos(a) * q, v.cz + np.sin(a) * q
        v.put(((v.X - x) ** 2 + (v.Y - y) ** 2 + (v.Z - z) ** 2 <= s * s) & (v.d <= R), pl[k % 5])
        if k % 3 == 0:                        # ringed planet
            U, V, W = frame(v, (x, y, z), r.uniform(0, 90), r.uniform(-20, 20), r.uniform(-20, 20))
            q2 = np.hypot(U, W); v.put((abs(V) < .7) & (q2 > s + 1.5) & (q2 < s + 6) & (v.d <= R), {"yellow_terracotta": 2, "white_terracotta": 2})
    for k in range(60):                       # asteroids
        a, q, y = r.uniform(0, 6.28), r.uniform(0, 15), r.uniform(14, v.H - 16)
        v.put(((v.X - v.cx - np.cos(a) * q) ** 2 + (v.Y - y) ** 2 + (v.Z - v.cz - np.sin(a) * q) ** 2 <= r.uniform(1, 2.3) ** 2) & (v.d <= R), {"stone": 2, "cobblestone": 1, "andesite": 1})
    return done(v, i, "iron_block", 9)


def lv5(i):
    v = D.shaft(i, "gray_concrete", "black_concrete")
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall & (v.Y % 8 == 0), "lime_concrete"); v.put(wall & (abs(np.sin(v.th * 4)) > .99), "lime_concrete")
    r = np.random.default_rng(90); c = ["lime", "red", "light_blue", "magenta", "yellow"]
    for k, y in enumerate(range(v.H - 18, 13, -13)):
        a = r.uniform(0, 3.14)
        u = (v.X - v.cx) * np.cos(a) + (v.Z - v.cz) * np.sin(a); w = -(v.X - v.cx) * np.sin(a) + (v.Z - v.cz) * np.cos(a)
        g = (np.round(u) % 5 == 0) | ((np.round(w) % 5 == 0) & (k % 2 == 0))
        v.put(g & (v.Y == y) & (v.d <= R), f"{c[k % 5]}_concrete")
        v.put(g & (v.Y == y - 1) & (v.d <= R) & (k % 3 == 0), f"{c[k % 5]}_stained_glass")
    return done(v, i, "lime_concrete", 2)


def lv7x(i):
    v = D.shaft(i, "gray_concrete", "cyan_terracotta")
    v.put((v.d > R) & (v.d <= R + 1.6), ["black_concrete", "gray_concrete", "light_gray_concrete", "gray_concrete", "light_blue_terracotta"])
    r = np.random.default_rng(61)
    for k, y in enumerate(range(v.H - 16, 12, -12)):        # torn cloud sheets
        n = noise((v.s[0], 1, v.s[2]), 5.5, 200 + k)
        lay = (v.d <= R) & (v.Y >= y) & (v.Y <= y + 1 + (n > .62)) & (n > .40)
        v.put(lay, {"white_wool": 3, "white_concrete": 2, "light_gray_wool": 2} if k % 2 else {"gray_wool": 3, "light_gray_wool": 2})
    for k in range(7):                                      # lightning
        a, y = r.uniform(0, 6.28), v.H - 20 - k * 29
        p = np.array([v.cx + np.cos(a) * 12, y, v.cz + np.sin(a) * 12])
        for _ in range(6):
            q = p + (r.uniform(-5, 5), -4.5, r.uniform(-5, 5)); m = np.hypot(q[0] - v.cx, q[2] - v.cz)
            if m > 13: q[0], q[2] = v.cx + (q[0] - v.cx) * 13 / m, v.cz + (q[2] - v.cz) * 13 / m
            v.line(p, q, .8, {"yellow_concrete": 2, "sea_lantern": 1}); p = q
    return done(v, i, "light_gray_concrete", 17)


def lv6(i):
    v = D.shaft(i, "white_concrete", "gold_block")
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall, ["yellow_concrete", "orange_concrete", "red_concrete", "purple_concrete", "blue_concrete", "black_concrete"])
    v.put(wall & (np.floor(v.th * 5 + v.Y / 9) % 4 == 0), "white_concrete")
    for k, y in enumerate(range(v.H - 18, 13, -15)):
        lay = (v.d <= R) & (v.Y == y)
        v.put(lay, ["white_concrete", "black_concrete"][k % 2]); v.put(lay & (np.floor(v.d / 2) % 2 == 0), ["yellow_concrete", "gold_block"][k % 2])
    return done(v, i, "gold_block", 14)


LEVELS = [lv1, lv2, lv3, lv4x, lv4, lv5, lv7x, lv6]


def casual(v, floor_names=("water",), n=60000, seed=1):
    """Share of 'clueless' falls that survive. Lower = harder. Same measure for old and new levels."""
    r = np.random.default_rng(seed)
    solid = np.array([not (p is None or p.split("[")[0] in ("air", "light", "water", "short_grass", "poppy", "dandelion", "azure_bluet")) for p in PAL])
    S = solid[v.a]; wat = np.array([p == "water" for p in PAL])[v.a]; o = v.o
    a = r.uniform(0, 6.28, n)
    x, z = v.cx + .5 + np.cos(a) * 9.3, v.cz + .5 + np.sin(a) * 9.3
    vx, vz = -.2 * np.cos(a), -.2 * np.sin(a)
    y, vy, t = v.H + 1.0, 0.0, 0
    alive = np.ones(n, bool)
    while y > D.FLOOR:
        if t % 12 == 0:
            k = r.uniform(0, 6.28, n); on = r.random(n) < .75
            toc = r.random(n) < .35
            dx, dz = np.where(toc, v.cx + .5 - x, np.cos(k)), np.where(toc, v.cz + .5 - z, np.sin(k))
            L = np.maximum(np.hypot(dx, dz), 1); dx, dz = dx / L * on, dz / L * on
        vx += dx * .0196; vz += dz * .0196; x += vx; z += vz
        q = np.hypot(x - v.cx - .5, z - v.cz - .5); out = q > R - .4
        x = np.where(out, v.cx + .5 + (x - v.cx - .5) * (R - .4) / q, x); z = np.where(out, v.cz + .5 + (z - v.cz - .5) * (R - .4) / q, z)
        vx *= .91; vz *= .91; vy = (vy - .08) * .98; y0 = y; y += vy; t += 1
        for yy in range(int(np.floor(max(y, D.FLOOR))), int(np.floor(y0 + 1.8)) + 1):
            j = yy - o[1]
            if not 0 <= j < v.s[1]:
                continue
            for cx in (-.3, .3):
                for cz in (-.3, .3):
                    alive &= ~S[np.floor(x + cx).astype(int) - o[0], j, np.floor(z + cz).astype(int) - o[2]]
    alive &= wat[np.floor(x).astype(int) - o[0], D.FLOOR - 1 - o[1], np.floor(z).astype(int) - o[2]]
    return alive.mean()
