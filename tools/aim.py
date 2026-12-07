# aim.py x y z  tx ty tz : stand at xyz, look at target, right click
import os,sys,time,subprocess
sys.path.insert(0,os.environ['S']+'/tools')
from rcon import Rcon
r=Rcon(); a=sys.argv[1:]
r(f"execute in overworld run tp Tester {' '.join(a[:3])}"); time.sleep(.5); r(f"execute as Tester at @s anchored eyes facing {' '.join(a[3:6])} run tp @s ~ ~ ~ ~ ~")
subprocess.run([os.environ['S']+'/tools/key.sh','click 3']); time.sleep(1.4)
print(r('scoreboard players get Tester lv'), r('scoreboard players get Tester s'), r('data get entity Tester Pos'))
