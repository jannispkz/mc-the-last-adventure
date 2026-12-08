# The Last Adventure

A vanilla Minecraft Java 26.3 adventure map for playing with friends, and the code that generated it.

You start in a snowy village on a floating island under a golden bell. Six doors lead to six challenges: a dropper, SkyBlock, a parkour beanstalk, a puzzle temple, a monster colosseum and a labyrinth with eight pages to find. Beat all six, ring the bell, and two boss fights follow.

Download it on CurseForge: https://www.curseforge.com/minecraft/worlds/the-last-adventure

## How it was made

The map was not built by hand. While my account was being routed to Claude Opus 5.6 / next to test what it could do, I asked it for a nostalgic adventure map to play with friends. It came up with the village, the six challenges and the ending on its own, and wrote everything in this repo in one shot: the world generators, the datapack logic and the tools it used to playtest. After that I played it with friends and had it fix the few things we ran into.

Nothing in the world was placed in the game. Every block comes from Python that builds the volumes with numpy, and every command comes from Python that writes the datapack functions.

## Playing it

The ready-to-play world is in `dist/The Last Adventure`. Copy that folder into your Minecraft `saves` folder, or put it next to a server jar and set `level-name=The Last Adventure` in `server.properties`.

`dist/The Last Adventure (first map)` is an earlier, much shorter map. Its Herobrine fight is the final boss of the main map.

## Layout

| Path | What it is |
| --- | --- |
| `src2/` | The main map: hub village (`hub2.py`), the six challenges, the Giant (`giant.py`), the party and stage flow (`core.py`), and `make.py`, which puts it all together |
| `src/` | The first map, with the shared toolkit `kit.py` (voxel volumes, block palette, datapack writer) |
| `src2/hero.py` | Carries the first map's Herobrine fight over unchanged by running the first map's own generators from the same seed |
| `tools/hero_check.py` | Proves the ported fight is identical to the one in the first map's shipped datapack |
| `tools/` | The rest is the scratch tooling used while building: a headless Minecraft client in Docker for screenshots and playtests, RCON helpers, physics checks for the parkour and the dropper, and world verifiers |
| `dist/` | The finished worlds and screenshots |
| `server/start.sh` | Starts a local test server on a copy of the map |

Many scripts in `tools/` still point at the scratch folder they ran from (`$S`, set in `tools/env.sh`), so they need their paths changed before they run anywhere else.

## Building

You need Python with numpy, scipy, nbtlib and pillow, plus a `blocks.json` from the 26.3 server jar's data generator:

```sh
java -DbundlerMainClass=net.minecraft.data.Main -jar server.jar --reports --output gen
export TLA_BLOCKS=gen/reports/blocks.json PYTHONPATH=src2:src
python -c "import make; make.all_().write('out', stages=['sky'])"
```

That writes the datapack and the structure files. Getting the structures into a world takes a running server; see `tools/fresh.py` and `tools/place.py` for how it was done.

## License

MIT, see [LICENSE](LICENSE). Minecraft is a trademark of Mojang. This project is not affiliated with Mojang or Microsoft.
