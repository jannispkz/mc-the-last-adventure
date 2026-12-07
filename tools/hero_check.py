"""Proves the Herobrine fight in this map is the first map's fight, not a rewrite.

Run with PYTHONPATH=src2:src and TLA_BLOCKS set. Pass the folder of the first map's shipped datapack functions.
It puts the platform back at the first map's position, generates the fight, and compares every file with the
shipped one after applying hero.PORT to it. Any other difference fails.
"""
import os, sys
import hero
from kit import Pack

shipped = sys.argv[1]
hero.finale.CX, hero.finale.CY, hero.finale.CZ = 0, 100, 2000          # where the first map had it
p = Pack(); hero.logic(p)
glue = {"hero/go", "hero/put", "hero/stop", "hero/time"}
names = sorted(n for n in p.fn if n.startswith("hero/") and n not in glue)
old = sorted(f[:-11] for f in os.listdir(shipped + "/boss"))
assert [n[5:] for n in names] == old, (names, old)
lines = changed = 0
for n in names:
    was = open(f"{shipped}/boss/{n[5:]}.mcfunction").read().splitlines()
    now = p.fn[n]
    assert [hero.port(l) for l in was] == now, n
    lines += len(now); changed += sum(a != b for a, b in zip(was, now))
print(f"{len(names)} fight functions, {lines} lines: identical to the shipped first map apart from hero.PORT ({changed} lines touched by it)")
for a, b in hero.PORT:
    print(f"   {a!r} -> {b!r}")
print("new lines that connect it to this map:")
for n in sorted(glue):
    print(f"   {n}: " + " | ".join(p.fn[n]))
