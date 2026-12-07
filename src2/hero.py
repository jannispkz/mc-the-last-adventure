"""Herobrine, the true final boss: the fight from the first map, carried over as it was.

Nothing about the fight is written here. The arena comes out of the first map's finale.build() and the fight out of the
first map's logic.make(), both run unchanged with the platform moved to a free spot. PORT lists the only text changes
made to the fight, and tools/hero_check.py proves that nothing else differs from the map that was shipped.
"""
import base64, importlib.util, json, os
import numpy as np
import kit
from kit import NS, Pack
from core import HERO

AT = (0, 100, 3000)               # the first map had it at 0 100 2000, where the Giant's castle stands now
SEED = 1337                       # the first map's seed (kit.rng)


def _skin():
    """Herobrine's skin, the way the first map's build got it."""
    j = json.load(open(os.path.join(os.path.dirname(__file__), "..", "tools", "hero.json")))
    url = json.loads(base64.b64decode(j["properties"][0]["value"]))["textures"]["SKIN"]["url"]
    return base64.b64encode(json.dumps({"textures": {"SKIN": {"url": url}}}).encode()).decode()


os.environ.setdefault("TLA_HERO", _skin())            # the first map's logic reads it on import
import dropper, bedroom, buttons, finale, logic as first

finale.CX, finale.CY, finale.CZ = AT

PORT = [("boss/", "hero/"),                                                     # the Giant owns boss/ in this map
        ("scores={s=4", f"scores={{st={HERO}"),                                 # "is in the fight": the first map's stage score, then ours
        ("scoreboard players set @s s 4", f"scoreboard players set @s st {HERO}")]


def port(s):
    for a, b in PORT:
        s = s.replace(a, b)
    return s


def build():
    """The first map's arena. Its builders run in their old order from the old seed, so even the random mix of blocks repeats."""
    spec = importlib.util.spec_from_file_location("first_dropper", dropper.__file__)      # a private copy: drop2 rewrites dropper's level table for this map
    own = importlib.util.module_from_spec(spec); spec.loader.exec_module(own)
    keep = kit.rng.bit_generator.state
    kit.rng.bit_generator.state = np.random.default_rng(SEED).bit_generator.state
    for i, lv in enumerate(own.LEVELS):
        lv(i)
    bedroom.build(); buttons.build()
    v = finale.build()
    kit.rng.bit_generator.state = keep
    return v


def logic(p: Pack):
    old = Pack(); first.make(old, (0, 0, 0))
    for name, lines in old.fn.items():
        if name.startswith("boss/"):
            assert port(name) not in p.fn, name
            p.fn[port(name)] = [port(l) for l in lines]
    f = p.f
    f("load", "\n".join(l for l in old.fn["load"] if f"{NS}:hero" in l or "#400" in l))      # his boss bar, and a constant the fight divides by
    # ------------------------------------------------ the only new lines: how this map's party flow gets in and out of the fight
    f("hero/go", f"""
        function {NS}:boss/stop
        scoreboard players set #st g {HERO}
        scoreboard players set #stt g 0
        time set 18000
        execute as @a run function {NS}:sync
        """)
    f("hero/put", f"function {NS}:hero/enter")
    f("hero/stop", f"function {NS}:hero/reset\ntime set 1000")
    f("hero/time", f"""
        scoreboard players operation #t{HERO} g = #stt g
        scoreboard players remove #t{HERO} g 130
        """)                                             # the ending runs 130 ticks after he falls
