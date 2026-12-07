"""The Floor Is Lava: parkour through a giant's bedroom."""
import numpy as np
from kit import *

X0, Y0, Z0 = -1000, 60, 0      # inner floor corner; room spans 72 x 44 x 64
W, HH, L = 72, 44, 64
CHECK = []                      # checkpoints: (x, y, z, yaw)


def build():
    v = Vol(X0 - 3, Y0 - 3, Z0 - 3, W + 6, HH + 6, L + 6)
    x, y, z = X0, Y0, Z0
    X, Y, Z = v.X - x, v.Y - y, v.Z - z          # room-local coordinates
    b = lambda a1, b1, c1, a2, b2, c2, m, only=None: v.box(x + a1, y + b1, z + c1, x + a2, y + b2, z + c2, m, only)
    # room: wallpaper, skirting, ceiling with glowing stars
    inside = (X >= 0) & (X < W) & (Y >= 0) & (Y < HH) & (Z >= 0) & (Z < L)
    wall = ((X == -1) | (X == W) | (Z == -1) | (Z == L)) & (Y >= -1) & (Y <= HH)
    v.put(wall & (X >= -1) & (X <= W) & (Z >= -1) & (Z <= L), "light_blue_concrete")
    v.put(wall & (((X + Z) // 4) % 2 == 0) & (X >= -1) & (X <= W) & (Z >= -1) & (Z <= L), "light_blue_terracotta")
    v.put(wall & (Y < 4) & (X >= -1) & (X <= W) & (Z >= -1) & (Z <= L), "white_concrete")
    v.put(wall & (Y > 22) & (Y < 25) & (X >= -1) & (X <= W) & (Z >= -1) & (Z <= L), "white_concrete")
    b(-1, HH, -1, W, HH, L, "white_concrete")
    b(-1, -2, -1, W, -2, L, "bedrock")
    n = noise(v.s, 7, 2)
    b(0, -1, 0, W - 1, -1, L - 1, "lava")
    r = np.random.default_rng(3)
    for _ in range(34):
        sx, sz = r.integers(2, W - 2), r.integers(2, L - 2)
        v.set(x + sx, y + HH, z + sz, "sea_lantern")
    # window with curtains
    b(W, 12, 22, W, 32, 42, "white_concrete")
    b(W, 13, 23, W, 31, 41, "light_blue_stained_glass")
    b(W, 13, 32, W, 31, 32, "white_concrete"); b(W, 22, 23, W, 22, 41, "white_concrete")
    v.put((X == W - 1) & (Y > 9) & (Y < 35) & (((Z > 16) & (Z < 23)) | ((Z > 41) & (Z < 48))) & (Z % 2 == 0), "red_wool")
    v.put((X == W - 2) & (Y > 9) & (Y < 35) & (((Z > 16) & (Z < 23)) | ((Z > 41) & (Z < 48))) & (Z % 2 == 1), "red_wool")
    b(W - 2, 35, 14, W - 2, 35, 50, "gold_block")
    # bed (far wall, z high)
    b(30, 1, 40, 60, 5, 62, "spruce_planks"); b(32, 0, 42, 33, 0, 43, "spruce_log"); b(57, 0, 42, 58, 0, 43, "spruce_log")
    b(31, 6, 41, 59, 8, 62, "white_wool")
    v.put((X >= 31) & (X <= 51) & (Z >= 40) & (Z <= 62) & (Y >= 5) & (Y <= 9) & ((Y >= 9) | (Z == 40)), "blue_wool")
    v.put((X >= 31) & (X <= 51) & (Z >= 40) & (Z <= 62) & (Y == 9) & (((X // 4) + (Z // 4)) % 2 == 0), "yellow_wool")
    b(53, 9, 44, 58, 10, 59, "white_wool"); b(60, 1, 40, 61, 17, 62, "spruce_planks")
    # desk (x low, z low)
    b(4, 12, 4, 30, 13, 18, "birch_planks")
    for lx, lz in ((5, 5), (28, 5), (5, 16), (28, 16)):
        b(lx, 0, lz, lx + 1, 11, lz + 1, "stripped_birch_log")
    b(21, 5, 5, 27, 11, 17, "stripped_birch_log"); b(23, 8, 18, 25, 8, 18, "gold_block")
    # desk things: monitor showing a creeper, mug of cocoa, lamp
    b(8, 15, 5, 20, 24, 6, "black_concrete"); b(9, 16, 7, 19, 23, 7, "lime_concrete"); b(13, 14, 5, 15, 14, 7, "gray_concrete")
    for px, py, pw, ph in ((10, 20, 3, 2), (16, 20, 3, 2), (13, 18, 3, 2), (12, 16, 2, 3), (15, 16, 2, 3)):
        b(px, py, 7, px + pw - 1, py + ph - 1, 7, "black_concrete")
    v.cyl(x + 26, z + 14, y + 14, y + 18, 2.6, "red_concrete"); v.cyl(x + 26, z + 14, y + 15, y + 18, 1.6, "brown_concrete_powder")
    v.cyl(x + 26, z + 14, y + 18, y + 18, 1.6, "air")
    # wardrobe (x low, z high), the goal sits on top
    b(1, 0, 38, 14, 30, 60, "dark_oak_planks"); b(15, 1, 39, 15, 29, 48, "stripped_dark_oak_log"); b(15, 1, 50, 15, 29, 59, "stripped_dark_oak_log")
    b(16, 14, 47, 16, 16, 47, "gold_block"); b(16, 14, 51, 16, 16, 51, "gold_block")
    b(0, 31, 37, 16, 31, 61, "dark_oak_planks")
    # toy chest, ball, posters
    v.ball(x + 63, y + 5, z + 10, 5.2, "red_concrete"); v.put(((X - 63) ** 2 + (Y - 5) ** 2 + (Z - 10) ** 2 <= 27) & (abs(Y - 5) < 1.5), "white_concrete")
    text(v, "THE FLOOR IS", x + 12, y + 36, z - 1, 1, 0, "orange_concrete")
    text(v, "LAVA", x + 24, y + 30, z - 1, 1, 0, "red_concrete")

    # ---- the route: (x, y, z, half-size, block). y is the block you stand on.
    P = []
    def s(a, h, c, m, w=1, d=1, stem=True):
        P.append((a, h, c, w, d))
        b(a, h, c, a + w - 1, h, c + d - 1, m)
        if stem and h > 0:
            b(a, -1, c, a + w - 1, h - 1, c + d - 1, m)
    start = (64, 1, 54)
    s(63, 1, 50, "oak_planks", 7, 9)                                                       # doormat
    CHECK.append((x + 66.5, y + 2, z + 54.5, 180))
    for k, (a, c, h) in enumerate([(64, 46, 1), (66, 42, 2), (63, 38, 2), (65, 34, 3), (61, 31, 3), (63, 27, 4)]):  # lego bricks
        s(a, h, c, ["red", "blue", "yellow", "lime", "orange", "purple"][k] + "_concrete", 2, 2)
    s(57, 4, 25, "white_concrete", 4, 4)                                                    # dice
    CHECK.append((x + 59, y + 5, z + 27, 90))
    for k, (a, c, h) in enumerate([(54, 26, 5), (51, 24, 6), (47, 25, 6), (44, 24, 7), (41, 22, 8)]):    # crayons standing up
        s(a, h, c, ["red", "orange", "yellow", "lime", "light_blue"][k] + "_wool")
    s(35, 8, 22, "red_terracotta", 4, 5); b(35, 7, 22, 38, 7, 26, "quartz_block"); b(35, 6, 22, 38, 6, 26, "red_terracotta")  # stack of books
    for a, h, c, m in [(36, 9, 19, "green"), (35, 10, 16, "blue"), (33, 11, 14, "yellow"), (32, 12, 11, "red")]:
        s(a, h, c, m + "_terracotta")
    P.append((24, 13, 8, 7, 6))                                                             # onto the desk
    CHECK.append((x + 28.5, y + 14, z + 10.5, 90))
    for a, h, c in [(21, 14, 12), (18, 15, 13), (15, 16, 13), (12, 17, 12), (9, 18, 13)]:                # floating sticky notes
        s(a, h, c, "yellow_concrete", 1, 1, False)
    s(6, 18, 14, "light_blue_concrete", 2, 2, False)
    s(5, 19, 18, "pink_concrete", 1, 1, False)
    # wall shelf along x low
    b(0, 20, 21, 4, 20, 34, "spruce_planks"); P.append((0, 20, 21, 5, 14))
    CHECK.append((x + 2.5, y + 21, z + 22.5, 0))
    for k, (c, h) in enumerate([(24, 21), (27, 21), (28, 22), (31, 21)]):                             # books on the shelf to hop over
        b(0, 21, c, 4, h, c, ["red", "green", "purple", "orange"][k] + "_terracotta")
    s(6, 21, 33, "white_wool", 1, 1, False)
    for a, h, c in [(9, 22, 33), (12, 23, 35), (15, 24, 36), (17, 25, 39), (18, 26, 42)]:    # paper planes
        s(a, h, c, "white_concrete", 1, 1, False)
        v.set(x + a, y + h - 1, z + c, "quartz_stairs[half=top,facing=north]")
    s(17, 27, 44, "white_wool", 3, 3, False)
    CHECK.append((x + 18.5, y + 28, z + 45.5, 0))
    for a, h, c in [(18, 28, 48), (18, 29, 51), (18, 30, 54)]:
        s(a, h, c, "white_concrete", 1, 1, False)
        v.set(x + a, y + h - 1, z + c, "quartz_stairs[half=top,facing=north]")
    P.append((0, 31, 50, 17, 11))
    GOAL = (x + 6, y + 32, z + 48)
    # plush sheep guarding the wool
    gx, gz = 6, 43
    b(gx - 2, 33, gz - 2, gx + 2, 36, gz + 2, "white_wool"); b(gx - 1, 35, gz + 3, gx + 1, 37, gz + 4, "pink_terracotta")
    b(gx - 1, 36, gz + 4, gx - 1, 36, gz + 4, "black_concrete"); b(gx + 1, 36, gz + 4, gx + 1, 36, gz + 4, "black_concrete")
    for q in (-2, 2):
        for w in (-2, 2):
            b(gx + q, 32, gz + w, gx + q, 32, gz + w, "pink_terracotta")
    # ceiling lamp
    v.cyl(x + 36, z + 30, y + 38, y + 39, 5, "yellow_stained_glass"); v.cyl(x + 36, z + 30, y + 39, y + 39, 4, "glowstone"); b(36, 40, 30, 36, 43, 30, "iron_chain[axis=y]")
    v.lights(2, 15, inside & (Y > 0))
    return v, P, GOAL


def check(P):
    """Every hop must be an easy sprint jump."""
    bad = []
    for p, q in zip(P, P[1:]):
        gx = max(q[0] - (p[0] + p[3]), p[0] - (q[0] + q[3]), 0)
        gz = max(q[2] - (p[2] + p[4]), p[2] - (q[2] + q[4]), 0)
        up = q[1] - p[1]
        lim = 3.05 if up <= 0 else 2.3 if up == 1 else 0
        if np.hypot(gx, gz) > lim:
            bad.append((p, q, round(float(np.hypot(gx, gz)), 2), up))
    return bad
