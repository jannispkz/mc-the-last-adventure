"""Herobrine's platform."""
import numpy as np
from kit import *

CX, CY, CZ, R = 0, 100, 2000, 26


def build():
    v = Vol(CX - 44, CY - 34, CZ - 60, 89, 90, 105)
    d = np.hypot(v.X - CX, v.Z - CZ); th = np.arctan2(v.Z - CZ, v.X - CX)
    n = noise(v.s, 8, 21)
    # floating rock
    depth = 26 * (1 - (d / (R + 2)) ** 1.6) + 6 * n
    v.put((d <= R + 1.5 * np.sin(th * 7)) & (v.Y < CY) & (v.Y > CY - np.maximum(depth, 2.5)), {"blackstone": 4, "netherrack": 3, "basalt": 1, "magma_block": .3})
    top = (d <= R) & (v.Y == CY - 1)
    v.put(top, {"polished_blackstone_bricks": 6, "cracked_polished_blackstone_bricks": 3, "gilded_blackstone": .4})
    v.put(top & (abs(d - 18) < .7), "red_nether_bricks"); v.put(top & (abs(d - 8) < .7), "red_nether_bricks")
    v.put(top & (d < 18) & (d > 8) & (abs(np.sin(th * 2.5 + .3)) * d < 1), "red_nether_bricks")
    # cover pillars
    for k in range(6):
        a = k * np.pi / 3
        x, z = round(CX + np.cos(a) * 14), round(CZ + np.sin(a) * 14)
        h = [6, 4, 7, 5, 3, 6][k]
        v.box(x - 1, CY, z - 1, x + 1, CY + h, z + 1, {"obsidian": 4, "crying_obsidian": 1})
        v.set(x, CY + h + 1, z, "soul_sand"); v.set(x, CY + h + 2, z, "soul_fire")
    # rim: low wall with gaps + soul lanterns
    v.put((abs(d - R + .5) < .8) & (v.Y == CY) & (np.sin(th * 12) > -.2), "polished_blackstone_brick_wall")
    v.put((abs(d - R + .5) < .8) & (v.Y == CY + 1) & (abs(np.sin(th * 6)) > .995), "soul_lantern")
    # giant Herobrine head watching from the north
    S = 3
    face = ["HHHHHHHH", "HHHHHHHH", "HSSSSSSH", "SSSSSSSS", "SWWSSWWS", "SSSNNSSS", "SSBBBBSS", "SSBBBBSS"]
    mat = {"H": {"brown_concrete": 3, "brown_terracotta": 1}, "S": {"terracotta": 1, "brown_terracotta": .0001, "orange_terracotta": .6}, "W": "sea_lantern", "N": "brown_terracotta", "B": {"brown_terracotta": 1, "brown_concrete": 1}}
    for r_, row in enumerate(face):
        for c, ch in enumerate(row):
            x = CX - 12 + c * S; y = CY + 22 - r_ * S
            v.box(x, y, CZ - 34, x + S - 1, y + S - 1, CZ - 32, mat[ch])
    v.box(CX - 12, CY + 1, CZ - 57, CX + 11, CY + 24, CZ - 35, {"brown_concrete": 3, "brown_terracotta": 1})
    v.box(CX - 10, CY + 3, CZ - 55, CX + 9, CY + 22, CZ - 36, "air")
    # floating debris
    r = np.random.default_rng(6)
    for _ in range(22):
        a, q, y = r.uniform(0, 6.28), r.uniform(31, 40), r.uniform(-14, 26)
        v.ball(CX + np.cos(a) * q, CY + y, CZ + np.sin(a) * q, r.uniform(1, 2.6), {"netherrack": 3, "blackstone": 3, "magma_block": 1}, "empty")
    g = (v.X % 4 == 0) & (v.Z % 4 == 0) & (v.Y == CY + 2) & (d < R)
    v.put(g, "light[level=13]", "empty")
    v.put((v.X % 3 == 0) & (v.Y % 3 == 0) & (v.Z == CZ - 30) & (abs(v.X - CX) < 14) & (v.Y > CY) & (v.Y < CY + 25), "light[level=14]", "empty")
    return v
