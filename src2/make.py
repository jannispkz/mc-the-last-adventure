"""The Last Adventure: builds every stage and collects it into one datapack."""
import core, drop2, bean, sky, temple, arena, maze, giant, hub2, hero
from kit import Pack


def all_():
    p = Pack()
    core.make(p); core.drop_logic(p)
    for i, lv in enumerate(drop2.LEVELS):
        p.vol("dropper", lv(i))
    p.vol("sky", sky.build()); sky.logic(p)
    v, out, cps, boxes = bean.build()
    p.vol("bean", v); bean.logic(p, out, cps, boxes)
    for v in temple.build():
        p.vol("temple", v)
    temple.logic(p)
    p.vol("arena", arena.build()); arena.logic(p)
    p.vol("maze", maze.build()); maze.logic(p)
    p.vol("boss", giant.build()); giant.logic(p)
    p.vol("hub", hub2.build()); hub2.logic(p)
    p.vol("hero", hero.build()); hero.logic(p)
    return p
