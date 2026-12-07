"""Voxel canvas + datapack writer. Volumes are exported as structure templates and placed by the real server."""
import gzip, json, os, shutil, struct
import numpy as np
from scipy.ndimage import zoom

DATA_VERSION = 5023
NS = "tla"
BLOCKS = json.load(open(os.environ["TLA_BLOCKS"]))
BLOCKS = {k[10:]: v for k, v in BLOCKS.items()}

PAL = [None, "air"]
PIDX = {"air": 1}


def B(s):
    """Validated block string -> palette id."""
    if s in PIDX:
        return PIDX[s]
    name, _, props = s.partition("[")
    info = BLOCKS.get(name)
    if info is None:
        raise ValueError(f"unknown block {name}")
    if props:
        for kv in props.rstrip("]").split(","):
            k, v = kv.split("=")
            if v not in info.get("properties", {}).get(k, []):
                raise ValueError(f"bad state {s}: {k}={v}")
    PAL.append(s)
    PIDX[s] = len(PAL) - 1
    return PIDX[s]


rng = np.random.default_rng(1337)


def noise(shape, scale, seed=0):
    """Smooth value noise in 0..1 for an array of the given shape."""
    r = np.random.default_rng(seed)
    small = [max(2, int(np.ceil(n / scale)) + 2) for n in shape]
    g = zoom(r.random(small), [(n + scale) / s for n, s in zip(shape, small)], order=1)
    g = g[tuple(slice(0, n) for n in shape)]
    pad = [(0, n - g.shape[i]) for i, n in enumerate(shape)]
    return np.pad(g, pad, mode="edge")


class Vol:
    def __init__(s, x0, y0, z0, sx, sy, sz):
        s.o = np.array([x0, y0, z0])
        s.s = (sx, sy, sz)
        s.a = np.zeros(s.s, np.uint16)
        s.X, s.Y, s.Z = np.ogrid[x0:x0 + sx, y0:y0 + sy, z0:z0 + sz]

    def _ids(s, mat, mask):
        n = int(mask.sum())
        if isinstance(mat, str):
            return B(mat)
        if isinstance(mat, (int, np.integer)):
            return mat
        if isinstance(mat, dict):
            ids = np.array([B(k) for k in mat], np.uint16)
            w = np.array(list(mat.values()), float)
            return rng.choice(ids, n, p=w / w.sum())
        if isinstance(mat, (list, tuple)):  # vertical gradient, bottom -> top, dithered
            ids = np.array([B(k) for k in mat], np.uint16)
            ys = np.nonzero(mask)[1].astype(float)
            lo, hi = ys.min(), max(ys.max(), ys.min() + 1)
            t = (ys - lo) / (hi - lo) * (len(ids) - 1) + rng.normal(0, .25, n)
            return ids[np.clip(np.round(t), 0, len(ids) - 1).astype(int)]
        return mat(mask)

    def put(s, cond, mat, only=None):
        """Set every cell where cond holds. only: 'empty' | 'solid' | block name."""
        m = np.broadcast_to(cond, s.s).copy()
        if only == "empty":
            m &= s.a <= 1
        elif only == "solid":
            m &= s.a > 1
        elif only:
            m &= s.a == B(only)
        if m.any():
            s.a[m] = s._ids(mat, m)

    def set(s, x, y, z, mat):
        i = (int(x) - s.o[0], int(y) - s.o[1], int(z) - s.o[2])
        if all(0 <= i[k] < s.s[k] for k in range(3)):
            if isinstance(mat, dict):
                ks = list(mat); w = np.array(list(mat.values()), float)
                mat = ks[rng.choice(len(ks), p=w / w.sum())]
            s.a[i] = B(mat)

    def get(s, x, y, z):
        i = (int(x) - s.o[0], int(y) - s.o[1], int(z) - s.o[2])
        if all(0 <= i[k] < s.s[k] for k in range(3)):
            return PAL[s.a[i]]

    def box(s, x1, y1, z1, x2, y2, z2, mat, only=None):
        x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2)); z1, z2 = sorted((z1, z2))
        s.put((s.X >= x1) & (s.X <= x2) & (s.Y >= y1) & (s.Y <= y2) & (s.Z >= z1) & (s.Z <= z2), mat, only)

    def shell(s, x1, y1, z1, x2, y2, z2, mat):
        x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2)); z1, z2 = sorted((z1, z2))
        i = (s.X >= x1) & (s.X <= x2) & (s.Y >= y1) & (s.Y <= y2) & (s.Z >= z1) & (s.Z <= z2)
        e = (s.X == x1) | (s.X == x2) | (s.Y == y1) | (s.Y == y2) | (s.Z == z1) | (s.Z == z2)
        s.put(i & e, mat)

    def ball(s, x, y, z, r, mat, only=None, sq=(1, 1, 1)):
        s.put(((s.X - x) / sq[0]) ** 2 + ((s.Y - y) / sq[1]) ** 2 + ((s.Z - z) / sq[2]) ** 2 <= r * r, mat, only)

    def cyl(s, x, z, y1, y2, r, mat, only=None, inner=-1):
        d = (s.X - x) ** 2 + (s.Z - z) ** 2
        s.put((d <= r * r) & (d > (inner * inner if inner >= 0 else -1)) & (s.Y >= y1) & (s.Y <= y2), mat, only)

    def line(s, p, q, r, mat, r2=None, only=None):
        """Thick (optionally tapering) line between two points."""
        p, q = np.array(p, float), np.array(q, float)
        d = q - p
        t = np.clip(((s.X - p[0]) * d[0] + (s.Y - p[1]) * d[1] + (s.Z - p[2]) * d[2]) / max(d @ d, 1e-6), 0, 1)
        dist = (s.X - p[0] - t * d[0]) ** 2 + (s.Y - p[1] - t * d[1]) ** 2 + (s.Z - p[2] - t * d[2]) ** 2
        rr = r if r2 is None else r + (r2 - r) * t
        s.put(dist <= rr * rr, mat, only)

    def lights(s, step=5, level=12, cond=True):
        """Invisible light blocks on a grid, only in open cells."""
        g = (s.X % step == 0) & (s.Y % step == 0) & (s.Z % step == 0)
        s.put(g & cond & (s.a <= 1), f"light[level={level}]")


def _s(x):
    b = x.encode()
    return struct.pack(">H", len(b)) + b


def template(arr):
    """Binary structure NBT for a dense uint16 array (0 = leave as air)."""
    a = np.where(arr == 0, 1, arr)
    ids, inv = np.unique(a, return_inverse=True)
    inv = inv.reshape(a.shape)
    pal = b""
    for i in ids:
        name, _, props = PAL[i].partition("[")
        pal += b"\x08" + _s("id") + _s("minecraft:" + name)
        if props:
            pal += b"\x0a" + _s("properties")
            for kv in props.rstrip("]").split(","):
                k, v = kv.split("=")
                pal += b"\x08" + _s(k) + _s(v)
            pal += b"\0"
        pal += b"\0"
    n = a.size
    head = b"\x09" + _s("pos") + b"\x03" + struct.pack(">i", 3)
    mid = b"\x03" + _s("state")
    dt = np.dtype([("h", f"V{len(head)}"), ("p", ">i4", 3), ("m", f"V{len(mid)}"), ("s", ">i4"), ("e", "u1")])
    rec = np.zeros(n, dt)
    rec["h"] = np.void(head); rec["m"] = np.void(mid)
    rec["p"] = np.stack(np.unravel_index(np.arange(n), a.shape), 1)
    rec["s"] = inv.ravel()
    out = b"\x0a" + _s("") + b"\x03" + _s("DataVersion") + struct.pack(">i", DATA_VERSION)
    out += b"\x09" + _s("size") + b"\x03" + struct.pack(">iiii", 3, *a.shape)
    out += b"\x09" + _s("entities") + b"\x0a" + struct.pack(">i", 0)
    out += b"\x09" + _s("palette") + b"\x0a" + struct.pack(">i", len(ids)) + pal
    out += b"\x09" + _s("blocks") + b"\x0a" + struct.pack(">i", n) + rec.tobytes() + b"\0"
    return gzip.compress(out, 1)


class Pack:
    """Collects functions / volumes for one map and writes the datapack."""
    def __init__(s):
        s.fn, s.vols, s.files = {}, {}, {}

    def f(s, name, body):
        lines = [l.strip() for l in body.strip().splitlines()]
        s.fn.setdefault(name, []).extend(l for l in lines if l)

    def vol(s, stage, v):
        s.vols.setdefault(stage, []).append(v)

    def write(s, root, stages=None):
        fdir = f"{root}/data/{NS}/function"
        shutil.rmtree(fdir, ignore_errors=True)
        os.makedirs(root, exist_ok=True)
        json.dump({"pack": {"description": "The Last Adventure", "min_format": [121, 0], "max_format": [200, 0]},
                   "filter": {"block": [{"namespace": "minecraft", "path": "advancement/.*"}]}},
                  open(root + "/pack.mcmeta", "w"))
        sdir = f"{root}/data/{NS}/structure"
        for st, vols in s.vols.items():
            if stages and st not in stages:
                continue
            shutil.rmtree(f"{sdir}/{st}", ignore_errors=True)
            os.makedirs(f"{sdir}/{st}")
            load, place, un = [], [], []
            k = 0
            for v in vols:
                for i in range(0, v.s[0], 48):
                    for l in range(0, v.s[2], 48):
                        x, z = v.o[0] + i, v.o[2] + l
                        x2, z2 = x + min(48, v.s[0] - i) - 1, z + min(48, v.s[2] - l) - 1
                        load.append(f"forceload add {x} {z} {x2} {z2}")
                        un.append(f"forceload remove {x} {z} {x2} {z2}")
                        for j in range(0, v.s[1], 48):
                            c = v.a[i:i + 48, j:j + 48, l:l + 48]
                            if not (c > 1).any():
                                continue
                            open(f"{sdir}/{st}/{k}.nbt", "wb").write(template(c))
                            place.append(f"place template {NS}:{st}/{k} {x} {v.o[1] + j} {z}")
                            k += 1
            s.fn[f"build/{st}/load"] = load
            s.fn[f"build/{st}/place"] = place
            s.fn[f"build/{st}/unload"] = un
        for name, lines in s.fn.items():
            p = f"{fdir}/{name}.mcfunction"
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write("\n".join(lines) + "\n")
        for name, data in s.files.items():
            p = f"{root}/data/{name}"
            os.makedirs(os.path.dirname(p), exist_ok=True)
            json.dump(data, open(p, "w"), indent=1)


FONT = {c: r.split("/") for c, r in {
    "A": "010/101/111/101/101", "B": "110/101/110/101/110", "C": "011/100/100/100/011", "D": "110/101/101/101/110",
    "E": "111/100/110/100/111", "F": "111/100/110/100/100", "G": "011/100/101/101/011", "H": "101/101/111/101/101",
    "I": "111/010/010/010/111", "J": "001/001/001/101/010", "K": "101/101/110/101/101", "L": "100/100/100/100/111",
    "M": "10001/11011/10101/10001/10001", "N": "1001/1101/1011/1001/1001", "O": "010/101/101/101/010",
    "P": "110/101/110/100/100", "Q": "010/101/101/110/011", "R": "110/101/110/101/101", "S": "011/100/010/001/110",
    "T": "111/010/010/010/010", "U": "101/101/101/101/111", "V": "101/101/101/101/010", "W": "10001/10001/10101/11011/10001",
    "X": "101/101/010/101/101", "Y": "101/101/010/010/010", "Z": "111/001/010/100/111", " ": "00/00/00/00/00",
    "1": "010/110/010/010/111", "2": "110/001/010/100/111", "3": "110/001/010/001/110", "!": "1/1/1/0/1", "?": "110/001/010/000/010"}.items()}


def text(v, s, x, y, z, dx, dz, mat):
    """Pixel text, top-left at x,y,z, running along (dx,dz)."""
    i = 0
    for ch in s.upper():
        g = FONT[ch]
        for r, row in enumerate(g):
            for c, on in enumerate(row):
                if on == "1":
                    v.set(x + dx * (i + c), y - r, z + dz * (i + c), mat)
        i += len(g[0]) + 1


def text_len(s):
    return sum(len(FONT[c][0]) + 1 for c in s.upper()) - 1


def tree(v, x, y, z, h=6, log="oak_log", leaf="oak_leaves[persistent=true]", r=3.2, seed=0):
    r_ = np.random.default_rng(seed)
    top = (x + r_.uniform(-1, 1), y + h, z + r_.uniform(-1, 1))
    for _ in range(4):
        o = r_.uniform(-r * .6, r * .6, 3) * (1, .5, 1)
        v.ball(top[0] + o[0], top[1] + o[1], top[2] + o[2], r * r_.uniform(.6, .9), leaf, "empty", (1, .75, 1))
    v.line((x, y, z), top, .6, log)


def rot(yaw=0, pitch=0, roll=0):
    y, p, r = np.radians([yaw, pitch, roll])
    Ry = np.array([[np.cos(y), 0, np.sin(y)], [0, 1, 0], [-np.sin(y), 0, np.cos(y)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(p), -np.sin(p)], [0, np.sin(p), np.cos(p)]])
    Rz = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
    return Ry @ Rx @ Rz


def frame(v, c, yaw=0, pitch=0, roll=0):
    """Local coordinates of every cell in a rotated frame centred at c."""
    M = rot(yaw, pitch, roll).T
    x, y, z = v.X - c[0], v.Y - c[1], v.Z - c[2]
    return [M[i, 0] * x + M[i, 1] * y + M[i, 2] * z for i in range(3)]
