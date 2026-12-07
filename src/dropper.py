import numpy as np
from kit import *

CX, CZ0, GAP = 1000, 0, 80          # level i is centred on (CX, CZ0 + i*GAP)
R = 16
FLOOR = 0
NAMES = [("Sugar Rush", "#ff77bb", 135), ("Overdue Books", "gold", 165), ("The World Tree", "green", 185),
         ("Clockwork", "#e0884f", 200), ("Down the Hatch", "red", 215), ("Hypnosis", "white", 240)]
POOL = [R, 9, 8, 7, 7, 5]            # landing pool radius per level


def polar(v, cx, cz):
    return np.hypot(v.X - cx, v.Z - cz), np.arctan2(v.Z - cz, v.X - cx)


def shaft(i, wall, floor):
    H = NAMES[i][2]
    cx, cz = CX, CZ0 + i * GAP
    v = Vol(cx - R - 3, FLOOR - 3, cz - R - 3, 2 * R + 7, H + 16, 2 * R + 7)
    d, th = polar(v, cx, cz)
    v.d, v.th, v.cx, v.cz, v.H = d, th, cx, cz, H
    v.put((d <= R + 1.6) & (d > R) & (v.Y >= FLOOR - 3), wall)
    v.put((d <= R + .5) & (v.Y < FLOOR), floor)
    v.put((d <= R + .5) & (v.Y == H + 12), wall)
    return v


def finish(v, i, ledge, step=3, level=15):
    """Pool, jump ledge and invisible lighting."""
    H, r = v.H, POOL[i]
    v.put((v.d <= r) & (v.Y >= FLOOR - 2) & (v.Y < FLOOR), "water")
    v.put((v.d <= R) & (v.d > R - 6) & (v.Y == H), ledge)
    v.put((v.d <= R) & (v.Y > H) & (v.Y < H + 12), "air")
    v.lights(step, level)


def lv1(i):
    sw = ["pink_concrete", "white_concrete", "light_blue_concrete", "white_concrete", "yellow_concrete", "white_concrete"]
    v = shaft(i, "white_concrete", "pink_concrete")
    s = np.floor((v.th / (2 * np.pi) * 6 + v.Y / 22)).astype(int) % 6
    for k, b in enumerate(sw):
        v.put((s == k) & (v.d > R) & (v.d <= R + 1.6), b)
    # donuts you fall through
    for y, ox, oz, col in [(104, -3, 1, "pink"), (70, 1, 3, "brown"), (38, 1, 0, "magenta")]:
        rr = np.hypot(v.X - v.cx - ox, v.Z - v.cz - oz)
        tor = (rr - 8) ** 2 + (v.Y - y) ** 2 <= 3.1 ** 2
        v.put(tor, "orange_terracotta" if col != "brown" else "terracotta")
        v.put(tor & (v.Y >= y + 1 + (np.sin(v.th * 7) > .3)), {f"{col}_concrete": 14, "white_concrete": 1, "yellow_concrete": 1, "light_blue_concrete": 1, "lime_concrete": 1})
    # lollipops growing out of the wall
    for y, a, c in [(88, 2.2, "lime"), (56, -.8, "red"), (54, 2.6, "yellow"), (24, .6, "light_blue")]:
        px, pz = v.cx + np.cos(a) * 11, v.cz + np.sin(a) * 11
        v.line((v.cx + np.cos(a) * 17, y - 9, v.cz + np.sin(a) * 17), (px, y, pz), .7, "quartz_block")
        rr = np.sqrt((v.X - px) ** 2 + (v.Y - y) ** 2 + (v.Z - pz) ** 2)
        ang = np.arctan2(v.Y - y, (v.X - px) * -np.sin(a) + (v.Z - pz) * np.cos(a))
        v.put(rr <= 4.1, f"{c}_concrete")
        v.put((rr <= 4.1) & (np.sin(ang * 2 + rr * 1.6) > .25), "white_concrete")
    finish(v, i, "pink_concrete")
    return v


def book(v, c, yaw, pitch, roll, col, s=(5, 1.4, 4)):
    U, V, W = frame(v, c, yaw, pitch, roll)
    b = (abs(U) <= s[0]) & (abs(V) <= s[1]) & (abs(W) <= s[2])
    v.put(b, f"{col}_terracotta")
    v.put((abs(U) <= s[0] + .1) & (U > -s[0] + 1) & (abs(V) <= s[1] - .8) & (abs(W) <= s[2] + .1), "quartz_block")


def lv2(i):
    v = shaft(i, "dark_oak_planks", {"spruce_planks": 3, "dark_oak_planks": 1})
    wall = (v.d > R) & (v.d <= R + 1.6)
    seg = np.abs(((v.th / (2 * np.pi) * 12) % 1) - .5)
    v.put(wall & (v.Y % 6 != 0) & (seg < .42), {"bookshelf": 10, "chiseled_bookshelf[facing=north,slot_0_occupied=true,slot_3_occupied=true,slot_4_occupied=true]": 1})
    v.put(wall & (seg >= .42), "stripped_dark_oak_log")
    # walkways across the shaft
    for y, a, off in [(138, .5, 5), (112, 2.1, -5), (84, 1.2, 6), (52, 2.8, -6), (24, .2, 7)]:
        u = (v.X - v.cx) * np.cos(a) + (v.Z - v.cz) * np.sin(a)
        w = -(v.X - v.cx) * np.sin(a) + (v.Z - v.cz) * np.cos(a) - off
        inside = v.d <= R
        v.put(inside & (abs(w) <= 2.5) & (v.Y == y), {"spruce_planks": 4, "dark_oak_planks": 1})
        v.put(inside & (abs(w) <= 1.2) & (v.Y == y + .0) , "red_wool")
        v.put(inside & (abs(abs(w) - 2.5) < .6) & (v.Y == y + 1), "dark_oak_fence")
        v.put(inside & (abs(abs(w) - 2.5) < .6) & (v.Y == y + 2) & (np.round(u) % 6 == 0), "lantern")
    # books that escaped the shelves
    cols = ["red", "blue", "green", "purple", "orange", "cyan"]
    r = np.random.default_rng(5)
    for k, (y, ox, oz) in enumerate([(126, -8, 4), (120, 8, 6), (98, 7, -5), (95, -8, 9), (70, -6, -7), (66, 8, -9), (40, 7, 6), (36, -8, 7), (12, 10, 8)]):
        book(v, (v.cx + ox, y, v.cz + oz), r.uniform(0, 360), r.uniform(-35, 35), r.uniform(-25, 25), cols[k % 6])
    finish(v, i, "dark_oak_planks")
    return v


def lv3(i):
    v = shaft(i, "light_blue_concrete", "grass_block")
    v.put((v.d > R) & (v.d <= R + 1.6), ["green_concrete", "lime_concrete", "cyan_concrete", "light_blue_concrete", "light_blue_concrete", "light_blue_concrete", "light_blue_concrete", "light_blue_concrete", "blue_concrete"])
    n = noise(v.s, 9, 3)
    v.put((v.d > R) & (v.d <= R + 1.6) & (n > .66) & (v.Y > 60), "white_concrete")
    bark = {"oak_wood": 5, "dark_oak_wood": 2, "stripped_oak_wood": 1}
    rad = 2.6 + np.clip((34 - v.Y) / 12, 0, 3) + .5 * np.sin(v.th * 5 + v.Y * .08)
    v.put((v.d <= rad) & (v.Y < v.H - 14) & (v.Y >= FLOOR + 13), bark)   # trunk ends on roots above the pond
    for k in range(6):
        a = k * np.pi / 3 + .3
        v.line((v.cx, 15, v.cz), (v.cx + np.cos(a) * 12, FLOOR - 1, v.cz + np.sin(a) * 12), 1.6, bark, .9)
    leaf = {"oak_leaves[persistent=true]": 5, "azalea_leaves[persistent=true]": 3, "flowering_azalea_leaves[persistent=true]": 1}
    r = np.random.default_rng(11)
    for k in range(17):
        y = v.H - 22 - k * 8.6
        a = k * 2.4
        tip = (v.cx + np.cos(a) * 12, y + 5, v.cz + np.sin(a) * 12)
        v.line((v.cx, y, v.cz), tip, 1.5, bark, .7)
        for _ in range(3):
            o = r.uniform(-2.5, 2.5, 3)
            v.ball(tip[0] + o[0], tip[1] + o[1] * .5, tip[2] + o[2], r.uniform(2, 3), leaf, "empty", (1, .7, 1))
    v.put((v.d <= R) & (v.d > POOL[i] + 1) & (v.Y == FLOOR), {"air": 6, "short_grass": 3, "poppy": 1, "dandelion": 1, "azure_bluet": 1}, "empty")
    finish(v, i, "oak_planks")
    return v


def gear(v, x, y, z, r, mat, rim, teeth=12, spokes=5, hub=2.2, ph=0, t=1, open_=True):
    d = np.hypot(v.X - x, v.Z - z); th = np.arctan2(v.Z - z, v.X - x) + ph
    body = d <= r + 1.5 * (np.sin(th * teeth) > 0)
    if open_:
        body &= (d >= r - 2.2) | (d <= hub) | (abs(np.sin(th * spokes / 2)) * d < 1.1)
    lay = (v.Y >= y) & (v.Y <= y + t) & (v.d <= R)
    v.put(body & lay, mat)
    v.put((d >= r - .8) & (d < r) & lay, rim)
    v.put((d <= hub) & (v.Y >= y - 2) & (v.Y <= y + t + 2) & (v.d <= R), rim)


def lv4(i):
    v = shaft(i, {"deepslate_tiles": 4, "cracked_deepslate_tiles": 1, "polished_deepslate": 1}, "polished_deepslate")
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall & (v.Y % 16 < 2), "waxed_copper_block")
    v.put(wall & (abs(np.sin(v.th * 4)) > .985), "waxed_cut_copper")
    v.put(wall & (v.Y % 16 == 8) & (abs(np.sin(v.th * 4)) < .1), "waxed_copper_bulb[lit=true,powered=false]")
    C, E, W, O = "waxed_cut_copper", "waxed_exposed_copper", "waxed_weathered_copper", "waxed_oxidized_copper"
    gear(v, v.cx - 7, 172, v.cz + 3, 9, C, "gold_block", 14, 5)
    gear(v, v.cx + 8, 146, v.cz + 6, 8, E, "waxed_copper_block", 12, 4, ph=.4)
    gear(v, v.cx + 2, 144, v.cz - 11, 6, O, "gold_block", 10, 4, open_=False)
    gear(v, v.cx - 8, 118, v.cz - 5, 10, W, "waxed_copper_block", 16, 5, ph=.9)
    gear(v, v.cx + 9, 90, v.cz - 3, 10, C, "gold_block", 16, 5, ph=.2)
    gear(v, v.cx - 10, 88, v.cz + 8, 6, O, "waxed_copper_block", 10, 4, open_=False)
    gear(v, v.cx, 60, v.cz + 5, 12, E, "gold_block", 18, 4, ph=.7)
    gear(v, v.cx - 4, 32, v.cz - 6, 11, O, "gold_block", 16, 4, ph=.1)
    for a, y1, y2 in [(0.2, 20, 190), (2.4, 60, 190), (4.1, 10, 150)]:
        x, z = round(v.cx + np.cos(a) * 14), round(v.cz + np.sin(a) * 14)
        v.box(x, y1, z, x, y2, z, "iron_chain[axis=y]", "empty")
    finish(v, i, "waxed_cut_copper")
    return v


def lv5(i):
    flesh = {"pink_terracotta": 4, "pink_concrete": 2, "red_terracotta": 1}
    v = shaft(i, "red_concrete", {"lime_concrete": 2, "lime_terracotta": 1})
    H = v.H
    n = noise(v.s, 6, 9)
    wall = (v.d > R) & (v.d <= R + 1.6)
    v.put(wall, {"red_concrete": 3, "red_terracotta": 2, "netherrack": 1})
    v.put(wall & (v.Y > H - 14), "lime_concrete")           # outside of the monster: green face around the mouth
    bulge = R - 1.5 - 2.2 * n - 1.2 * np.sin(v.Y / 3.2)     # soft ribbed throat
    v.put((v.d <= R) & (v.d > bulge) & (v.Y < H - 24) & (v.Y > 46), flesh)
    # lips, teeth, tongue
    y = H - 15
    v.put((abs(v.d - 13.5) < 2.8) & (abs(v.Y - y) <= 1), "green_concrete")
    tooth = (np.sin(v.th * 9) > -.35) & (v.d > 10) & (v.d < 13.5)
    v.put(tooth & (v.Y <= y - 1) & (v.Y >= y - 4 - 2 * (np.sin(v.th * 9) > .6)), "quartz_block")
    U, V, W = frame(v, (v.cx - 7, H - 34, v.cz), 0, 0, -24)
    v.put((abs(W) <= 5.2 - .04 * (U - 3) ** 2) & (abs(V) <= 1.3) & (U > -11) & (U < 8) & (v.d <= R), {"magenta_terracotta": 1, "pink_concrete": 3})
    v.line((v.cx + 9, H - 46, v.cz), (v.cx + 5, H - 60, v.cz + 1), 1.4, "pink_concrete", 2.4)   # uvula
    # ribs
    for k, yy in enumerate(range(H - 80, 70, -19)):
        a0 = k * 2.2
        for s in (-1, 1):
            for t in np.linspace(0, 1, 26):
                a = a0 + s * t * 1.5
                rr = 15 - 4 * np.sin(t * np.pi * .9)
                v.ball(v.cx + np.cos(a) * rr, yy + 4 * t, v.cz + np.sin(a) * rr, 1.5, "bone_block")
    # heart hanging on veins
    hx, hy, hz = v.cx + 6, 72, v.cz + 5
    v.ball(hx - 2, hy + 2, hz, 4, {"red_nether_bricks": 1, "red_concrete": 4}); v.ball(hx + 3, hy + 2, hz, 3.6, {"red_concrete": 4, "red_wool": 1})
    v.ball(hx, hy - 2, hz, 4, {"red_concrete": 4, "red_wool": 1}, None, (1, 1.2, 1))
    v.line((hx, hy + 4, hz), (v.cx + 15, hy + 14, v.cz + 3), 1.2, "blue_terracotta")
    v.line((hx, hy + 4, hz), (v.cx + 3, hy + 13, v.cz + 15), 1.2, "red_terracotta")
    # stomach
    v.put((v.d <= R) & (v.d > 15 - 5 * np.clip((20 - v.Y) / 20, 0, 1) - 2 * n) & (v.Y >= FLOOR) & (v.Y < 22), {"magenta_terracotta": 2, "pink_terracotta": 3})
    v.line((v.cx - 12, 34, v.cz - 9), (v.cx - 3, 31, v.cz - 7), 2.2, {"lime_terracotta": 1, "green_terracotta": 1}, 1.6)
    finish(v, i, "green_concrete")
    return v


def lv6(i):
    v = shaft(i, "black_concrete", "black_concrete")
    wall = (v.d > R) & (v.d <= R + 1.6)
    ck = (np.floor(v.th / (2 * np.pi) * 16 + np.sin(v.Y / 18) * 2).astype(int) + v.Y // 8) % 2 == 0
    v.put(wall & ck, "white_concrete")
    # discs with one round hole; the hole wanders like an eye
    holes = [(y, 5 * np.cos(.5 * k), 5 * np.sin(.5 * k), g) for k, (y, g) in enumerate([(212, 7), (184, 6.4), (156, 6), (128, 5.8), (98, 5.7), (68, 5.6), (36, 5.6)])]
    for k, (y, ox, oz, g) in enumerate(holes):
        d = np.hypot(v.X - v.cx - ox, v.Z - v.cz - oz)
        lay = (v.Y == y) & (v.d <= R) & (d > g)
        v.put(lay, "black_concrete")
        v.put(lay & (np.floor((d - g) / 2) % 2 == 1), "white_concrete")
        v.put(lay & (d <= g + 1.1), ["red_concrete", "orange_concrete", "yellow_concrete", "lime_concrete", "light_blue_concrete", "blue_concrete", "magenta_concrete"][k])
    finish(v, i, "white_concrete")
    v.put((v.d <= POOL[i] + 1.2) & (v.d > POOL[i]) & (v.Y == FLOOR - 1), "sea_lantern")
    return v


def simulate(v, i, slack=.25, speed=.75, seed=0):
    """Beam search over falling players. Wider body + weaker steering than a real player, so a pass means 'comfortable'."""
    H, o = v.H, v.o
    solid = np.array([not (p is None or p.split("[")[0] in ("air", "light", "water", "short_grass", "poppy", "dandelion", "azure_bluet")) for p in PAL])
    S = solid[v.a]
    wat = np.array([p == "water" for p in PAL])[v.a]
    a = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    st = np.stack([v.cx + .5 + np.cos(a) * (R - 6.7), v.cz + .5 + np.sin(a) * (R - 6.7), -.2 * np.cos(a), -.2 * np.sin(a)], 1)
    y, vy, t = H + 1.0, 0.0, 0
    hw = .3 + slack
    acc = .0196 * speed
    ins = [(0, 0)] + [(np.cos(k), np.sin(k)) for k in np.arange(8) * np.pi / 4]
    while True:
        vy = (vy - .08) * .98
        new = []
        for dx, dz in ins:
            n = st.copy()
            n[:, 2] = n[:, 2] + dx * acc; n[:, 3] = n[:, 3] + dz * acc
            n[:, 0] += n[:, 2]; n[:, 1] += n[:, 3]
            n[:, 2:] *= .91
            new.append(n)
        st = np.concatenate(new)
        y0, y = y, y + vy
        ok = np.ones(len(st), bool); done = np.zeros(len(st), bool)
        for yy in range(int(np.floor(y)), int(np.floor(y0 + 1.8)) + 1):
            j = yy - o[1]
            if not 0 <= j < v.s[1]:
                continue
            for cx in (-hw, 0, hw):
                for cz in (-hw, 0, hw):
                    xi = np.floor(st[:, 0] + cx).astype(int) - o[0]; zi = np.floor(st[:, 1] + cz).astype(int) - o[2]
                    if yy >= FLOOR:
                        ok &= ~S[xi, j, zi]
                    elif yy == FLOOR - 1 and cx == cz == 0:
                        done |= wat[xi, j, zi]
        st = st[ok] if y > FLOOR else st[ok & done]
        if len(st) == 0:
            return False, y
        if y <= FLOOR:
            return True, t
        key = np.round(np.c_[st[:, :2] * 3, st[:, 2:] * 40]).astype(int)
        _, ix = np.unique(key, axis=0, return_index=True)
        st = st[ix]
        if len(st) > 12000:
            st = st[rng.choice(len(st), 12000, replace=False)]
        t += 1


LEVELS = [lv1, lv2, lv3, lv4, lv5, lv6]
