"""Builds every stage and collects it into one datapack."""
import dropper, bedroom, buttons, finale, hub, logic
from kit import Pack


def all_():
    p = Pack()
    for i, lv in enumerate(dropper.LEVELS):
        p.vol("dropper", lv(i))
    v, route, goal = bedroom.build()
    assert not bedroom.check(route), bedroom.check(route)
    p.vol("bedroom", v)
    for v in buttons.build():
        p.vol("buttons", v)
    p.vol("finale", finale.build())
    p.vol("hub", hub.build())
    logic.make(p, goal)
    return p
