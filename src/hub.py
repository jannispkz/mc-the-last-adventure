"""Floating hub island with the wool monument."""
import numpy as np
from kit import *

CX, CY, CZ, R = 0, 100, 0, 31      # players stand at y = CY
SPAWN = (0.5, CY, 25.5, 180)
PED = [(-5, CY + 1, 1), (0, CY + 1, -5), (5, CY + 1, 1)]      # where each wool goes (dropper, bedroom, buttons)
WOOL = ["blue", "orange", "lime"]
DOOR = [(-24, 0, "x"), (0, -24, "z"), (24, 0, "x")]           # portal centres


def build():
    v = Vol(CX - 42, CY - 36, CZ - 42, 85, 66, 85)
    X, Z = v.X - CX, v.Z - CZ
    d = np.hypot(X, Z); th = np.arctan2(Z, X)
    n = noise(v.s, 7, 5); n2 = noise((v.s[0], 1, v.s[2]), 9, 6)
    edge = R + 2.2 * np.sin(th * 5 + 1) + 1.5 * np.sin(th * 11)
    depth = 27 * (1 - np.clip(d / edge, 0, 1) ** 1.5) + 7 * n + 1.5
    isl = (d <= edge) & (v.Y < CY) & (v.Y >= CY - depth)
    v.put(isl, {"stone": 6, "andesite": 2, "cobblestone": 1, "mossy_cobblestone": .5, "coal_ore": .15, "iron_ore": .08, "diamond_ore": .03})
    v.put(isl & (v.Y >= CY - 4), "dirt"); v.put(isl & (v.Y == CY - 1), "grass_block")
    # paths
    path = ((abs(X) < 1.9 + n2) & (Z > 0)) | ((abs(Z) < 1.9 + n2) & (abs(X) < 23)) | ((abs(X) < 1.9 + n2) & (Z < 0) & (Z > -23))
    v.put(isl & (v.Y == CY - 1) & path & (d < R - 1), {"dirt_path": 3, "gravel": 1, "coarse_dirt": 1})
    # monument dais
    v.put((d <= 9.5) & (v.Y == CY - 1), {"stone_bricks": 5, "mossy_stone_bricks": 2, "cracked_stone_bricks": 1})
    v.put((abs(d - 9) < .7) & (v.Y == CY - 1), "polished_deepslate")
    v.put((d <= 2.9) & (v.Y < CY) , "air"); v.put((d <= 3.9) & (d > 2.9) & (v.Y < CY - 1) & (v.Y > CY - 34), "deepslate_tiles")
    v.put((d <= 2.9) & (v.Y == CY - 1), "tinted_glass"); v.put((abs(d - 3.4) < .55) & (v.Y == CY - 1), "chiseled_stone_bricks")
    for k, (x, y, z) in enumerate(PED):
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                v.set(x + dx, CY - 1, z + dz, "smooth_quartz")
        v.set(x, CY, z, "chiseled_quartz_block")
        for q in range(1, 5):      # wool-coloured trail running out to the door
            dx, dz = np.sign(DOOR[k][0]), np.sign(DOOR[k][1])
            px, pz = x + dx * (q + 1), z + dz * (q + 1)
            v.set(px, CY - 1, pz, f"{WOOL[k]}_terracotta")
    # broken ring of arches around the monument
    for k in range(8):
        a = k * np.pi / 4 + np.pi / 8
        x, z = round(np.cos(a) * 12), round(np.sin(a) * 12)
        h = [5, 7, 4, 7, 7, 3, 7, 6][k]
        v.box(x, CY, z, x, CY + h, z, {"stone_bricks": 4, "mossy_stone_bricks": 2, "cracked_stone_bricks": 1})
        v.set(x, CY + h + 1, z, "stone_brick_slab"); v.set(x, CY, z, "chiseled_stone_bricks")
        if h == 7:
            v.set(x, CY + h + 1, z, "lantern")
    # ---- doors: obsidian portal inside a themed frame
    for k, (px, pz, ax) in enumerate(DOOR):
        U = (Z - pz) if ax == "x" else (X - px)
        W = (X - px) if ax == "x" else (Z - pz)
        h = v.Y - CY
        out = -np.sign(px or pz)
        v.put((abs(U) <= 6) & (abs(W) <= 3) & (h == -1), "polished_andesite")
        if k == 0:      # giant donut
            q = np.hypot(U, h - 4)
            t = (q - 6.2) ** 2 + (W * 1.0) ** 2 <= 2.3 ** 2
            v.put(t & (h >= -1), "orange_terracotta")
            v.put(t & (h >= 0) & (np.sign(W) == out) , {"pink_concrete": 12, "white_concrete": 1, "yellow_concrete": 1, "light_blue_concrete": 1, "lime_concrete": 1})
            v.put((q < 5) & (abs(W) < 1) & (h >= 0), "pink_concrete")
        if k == 1:      # lego bricks and lava
            for s in (-1, 1):
                for q in range(5):
                    v.put((abs(U - s * 5) <= 1.5) & (abs(W) <= 1.5) & (h >= q * 2) & (h < q * 2 + 2), ["red_concrete", "yellow_concrete", "blue_concrete", "lime_concrete", "orange_concrete"][(q + (s > 0) * 2) % 5])
            v.put((abs(U) <= 7) & (abs(W) <= 1.5) & (h >= 10) & (h < 12), "orange_concrete"); v.put((abs(U) % 2 == 0) & (abs(U) <= 6) & (W == 0) & (h == 12), "orange_concrete")
            v.put((abs(U) <= 4) & (abs(W) < 1) & (h >= 0) & (h < 10), "magma_block")
        if k == 2:      # giant stone button
            v.put((abs(U) <= 7) & (abs(W) < 2) & (h >= 0) & (h <= 11) & (abs(U) + abs(h - 5.5) < 12), "smooth_stone")
            v.put((abs(U) <= 5) & (W == out * 2) & (h >= 0) & (h <= 9), "stone")
        # walkable portal opening, 3 wide x 4 high
        v.put((abs(U) <= 2) & (W == 0) & (h >= -1) & (h <= 4), "obsidian")
        v.put((abs(U) <= 1) & (abs(W) <= 4) & (W != 0) & (h >= 0) & (h <= 3), "air")
        v.put((abs(U) <= 1) & (W == 0) & (h >= 0) & (h <= 3), f"nether_portal[axis={'z' if ax == 'x' else 'x'}]")
    # trees, flowers, lamps
    r = np.random.default_rng(14)
    for k, (a, q) in enumerate([(.75, 23), (2.35, 25), (2.0, 26), (2.75, 24), (3.9, 22), (5.5, 23), (4.25, 25), (5.15, 26)]):
        x, z = round(np.cos(a) * q), round(np.sin(a) * q)
        c = k % 3 == 1
        tree(v, x, CY, z, r.integers(5, 8), "cherry_log" if c else "oak_log", "cherry_leaves[persistent=true]" if c else "oak_leaves[persistent=true]", 3.3, k)
    g = isl[:, CY - 1 - v.o[1], :]
    top = (v.Y == CY) & np.roll(v.a, 1, 1).__eq__(B("grass_block"))
    v.put(top, {"air": 12, "short_grass": 6, "poppy": .5, "dandelion": .5, "azure_bluet": .4, "pink_petals[flower_amount=4]": .6, "allium": .3}, "empty")
    for x, z in ((-4, 12), (4, 14), (-16, -4), (16, 4), (-16, 4), (16, -4), (-4, -16), (4, -16)):
        v.set(x, CY, z, "spruce_fence"); v.set(x, CY + 1, z, "spruce_fence"); v.set(x, CY + 2, z, "lantern")
    # bench + campfire at the start
    v.box(7, CY, 23, 9, CY, 23, "spruce_stairs[facing=south]"); v.set(8, CY, 20, "campfire[lit=true]")
    for x in (7, 9):
        v.set(x, CY, 20, "spruce_slab")
    # floating islets
    for _ in range(12):
        a, q, y = r.uniform(0, 6.28), r.uniform(36, 40), r.uniform(-12, 10); rr = r.uniform(1.2, 2.6)
        x, z = np.cos(a) * q, np.sin(a) * q
        v.ball(x, CY + y, z, rr, "stone", "empty", (1, 1.1, 1)); v.ball(x, CY + y + .9, z, rr, "grass_block", "empty", (1, .35, 1))
    return v
