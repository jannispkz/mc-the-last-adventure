"""Find the Button: four rooms, one real button each."""
import numpy as np
from kit import *

X0, Y0, Z0, STEP = 0, 60, 1000, 60
NAMES = ["The Living Room", "The Forest", "One Of These Is Different", "This Is Not A Button"]
HINTS = ["Art is a lie.", "Birds put their houses up high.", "Birch people know what birch looks like.", "It is. But the real one is on top of it."]
SPAWN, BTN = [], []             # spawn (x,y,z,yaw), button (x,y,z)


def build():
    vols = []
    SPAWN.clear(); BTN.clear()
    for i in range(4):
        z = Z0 + i * STEP
        W, H, L = [(17, 8, 15), (25, 15, 25), (21, 9, 13), (25, 14, 21)][i]
        v = Vol(X0 - 2, Y0 - 3, z - 2, W + 8, H + 6, L + 4)
        b = lambda a1, b1, c1, a2, b2, c2, m, only=None: v.box(X0 + a1, Y0 + b1, z + c1, X0 + a2, Y0 + b2, z + c2, m, only)
        st = lambda a, h, c, m: v.set(X0 + a, Y0 + h, z + c, m)
        b(-1, -1, -1, W, H, L, ["white_terracotta", "light_blue_concrete", "dark_oak_planks", "light_blue_terracotta"][i])
        b(0, 0, 0, W - 1, H - 1, L - 1, "air")
        if i == 0:
            b(0, -1, 0, W - 1, -1, L - 1, "oak_planks"); b(-1, 0, -1, W, 0, L, "spruce_planks", "white_terracotta")
            b(4, -1, 4, 12, -1, 10, "red_wool"); b(5, -1, 5, 11, -1, 9, "white_wool")
            for a in range(4, 10):                                            # sofa
                st(a, 0, 11, "dark_oak_stairs[facing=south]")
            st(3, 0, 11, "dark_oak_stairs[facing=east]"); st(10, 0, 11, "dark_oak_stairs[facing=west]")
            for a in (6, 7, 8):
                st(a, 0, 7, "spruce_slab[type=top]")
            st(7, 1, 7, "potted_blue_orchid")
            b(5, 0, 0, 9, 0, 0, "spruce_planks"); b(5, 1, 0, 9, 3, 0, "black_concrete"); b(6, 2, 0, 8, 2, 0, "light_blue_concrete")
            b(0, 0, 2, 0, 3, 5, "bookshelf"); b(16, 0, 10, 16, 3, 12, "bookshelf"); st(16, 4, 11, "potted_fern"); st(0, 4, 4, "lantern")
            st(14, 0, 1, "furnace[facing=south]"); st(15, 0, 1, "crafting_table"); st(16, 0, 1, "barrel[facing=up]"); st(13, 0, 1, "cauldron")
            for a, c in ((3, 3), (13, 3), (3, 11), (13, 11)):
                st(a, H - 1, c, "lantern[hanging=true]")
            # hidden cubby behind a painting (signs hold the painting up, players walk straight through)
            b(W, -1, 4, W + 4, 4, 9, "white_terracotta"); b(W, 0, 6, W, 1, 7, "oak_sign[rotation=4]"); b(W + 1, 0, 6, W + 3, 1, 7, "air")
            st(W + 3, 1, 6, "stone_button[face=wall,facing=west]"); BTN.append((X0 + W + 3, Y0 + 1, z + 6))
            SPAWN.append((X0 + 2.5, Y0, z + 8.5, -90))
        if i == 1:
            b(0, -1, 0, W - 1, -1, L - 1, "grass_block")
            n = noise(v.s, 5, 4); v.put((n > .68) & (v.a == B("light_blue_concrete")) & (v.Y > Y0 + 8), "white_concrete")
            for k, (a, c, h) in enumerate([(5, 5, 7), (18, 6, 8), (6, 18, 8), (19, 18, 9), (12, 12, 10)]):
                tree(v, X0 + a, Y0, z + c, h, ["oak_log", "birch_log", "oak_log", "spruce_log", "oak_log"][k],
                     ["oak_leaves[persistent=true]", "birch_leaves[persistent=true]", "azalea_leaves[persistent=true]", "spruce_leaves[persistent=true]", "oak_leaves[persistent=true]"][k], 3.1, k + 2)
            gr = (v.Y == Y0) & (v.X >= X0) & (v.X < X0 + W) & (v.Z >= z) & (v.Z < z + L)
            v.put(gr, {"air": 8, "short_grass": 6, "fern": 2, "poppy": 1, "oxeye_daisy": 1, "cornflower": 1}, "empty")
            # climbable trunk + birdhouse with the button inside
            for h in range(0, 9):
                st(12, h, 12, "oak_log"); st(12, h, 13, "ladder[facing=south]")
            b(10, 10, 10, 14, 13, 14, "air"); b(10, 9, 10, 14, 9, 14, "spruce_planks"); st(12, 9, 13, "ladder[facing=south]"); st(12, 9, 12, "oak_log")
            b(11, 10, 10, 13, 12, 10, "birch_planks"); st(12, 11, 10, "black_concrete"); b(11, 13, 10, 13, 13, 11, "red_terracotta")
            st(12, 10, 11, "oak_button[face=wall,facing=south]"); BTN.append((X0 + 12, Y0 + 10, z + 11))
            b(13, 10, 13, 13, 10, 13, "air")
            SPAWN.append((X0 + 2.5, Y0, z + 12.5, -90))
        if i == 2:
            b(0, -1, 0, W - 1, -1, L - 1, "spruce_planks")
            r = np.random.default_rng(8)
            spots = []
            for h in range(0, 5):
                for a in range(0, W):
                    spots += [(a, h, 0, "south"), (a, h, L - 1, "north")]
                for c in range(1, L - 1):
                    spots += [(0, h, c, "east"), (W - 1, h, c, "west")]
            odd = next(k for k, s in enumerate(spots) if s[:3] == (14, 3, L - 1))
            for k, (a, h, c, f) in enumerate(spots):
                if k == odd or r.random() < .8:
                    st(a, h, c, f"{'birch' if k == odd else 'oak'}_button[face=wall,facing={f}]")
            BTN.append((X0 + 14, Y0 + 3, z + L - 1))
            for a in (5, 15):
                st(a, H - 1, 6, "lantern[hanging=true]")
            SPAWN.append((X0 + 10.5, Y0, z + 6.5, 180))
        if i == 3:
            b(0, -1, 0, W - 1, -1, L - 1, "light_gray_concrete")
            b(7, 4, 0, 17, 8, 2, "stone"); b(8, 5, 3, 16, 7, 3, "stone")
            st(12, 9, 1, "stone_button[face=floor,facing=south]"); BTN.append((X0 + 12, Y0 + 9, z + 1))
            for k, (a, h, c) in enumerate([(21, 0, 14), (22, 1, 11), (21, 2, 8), (22, 3, 5), (20, 4, 3), (19, 5, 1)]):
                b(a, h, c, a + 1, h, c + 1, "quartz_block")
            b(18, 6, 0, 18, 6, 1, "quartz_block"); b(18, 7, 0, 18, 7, 0, "quartz_block"); b(17, 8, 0, 17, 8, 2, "stone")
            SPAWN.append((X0 + 12.5, Y0, z + 17.5, 180))
        v.lights(2, [13, 15, 14, 15][i])
        vols.append(v)
    return vols
