"""Boss: the Giant. He owns the bedroom from the first map, and he remembers you."""
import numpy as np
from kit import *
from core import *

X0, Y0, Z0, R = 0, 100, 2000, 28
GOOSE = [(-17, 7, -9), (17, 9, -9), (-17, 8, 11), (17, 6, 11)]


def build():
    v = Vol(X0 - 46, Y0 - 24, Z0 - 64, 93, 92, 112)
    d = np.hypot(v.X - X0, v.Z - Z0); th = np.arctan2(v.Z - Z0, v.X - X0); n = noise(v.s, 8, 12)
    cloud = {"white_wool": 3, "white_concrete": 3, "snow_block": 2}
    v.put((d <= 42) & (v.Y < Y0 - 7 + 3 * n) & (v.Y > Y0 - 20 * (1 - (d / 44) ** 2) - 4 * n), cloud)
    for k in range(16):
        a = k * .3927
        v.ball(X0 + np.cos(a) * 36, Y0 - 5 + 2 * np.sin(k * 2), Z0 + np.sin(a) * 36, 8, cloud, "empty", (1, .6, 1))
    # courtyard of giant-sized flagstones
    top = (d <= R) & (v.Y < Y0) & (v.Y >= Y0 - 4)
    v.put(top, "stone_bricks"); gx = np.floor((v.X - X0 + 100) / 7); gz = np.floor((v.Z - Z0 + 100 + (gx % 2) * 3) / 7)
    c = ((gx * 7 + gz * 13) % 4).astype(int)
    for k, m in enumerate(["polished_andesite", "andesite", "smooth_stone", "stone"]):
        v.put(top & (v.Y == Y0 - 1) & (c == k), m)
    v.put(top & (v.Y == Y0 - 1) & (((v.X - X0 + 100) % 7 == 0) | ((v.Z - Z0 + 100 + (gx % 2) * 3) % 7 == 0)), {"cobblestone": 2, "mossy_cobblestone": 1})
    # castle front with a door sized for its owner
    z = Z0 - 34
    v.box(X0 - 34, Y0 - 4, z - 10, X0 + 34, Y0 + 34, z, {"stone_bricks": 6, "cracked_stone_bricks": 1, "andesite": 1})
    v.put((abs(v.X - X0) <= 34) & (v.Y > Y0 + 34) & (v.Y <= Y0 + 38) & (v.Z >= z - 10) & (v.Z <= z) & ((v.X // 4) % 2 == 0), "stone_bricks")
    for s in (-1, 1):
        q = np.hypot(v.X - X0 - s * 34, v.Z - z + 4)
        v.put((q <= 8.5) & (v.Y >= Y0 - 4) & (v.Y <= Y0 + 46), {"stone_bricks": 6, "cracked_stone_bricks": 1, "mossy_stone_bricks": 1})
        v.put((q <= np.maximum(10 - (v.Y - Y0 - 47) * .8, 0)) & (v.Y > Y0 + 46) & (v.Y < Y0 + 60), {"dark_prismarine": 3, "cyan_terracotta": 1})
        for h in (16, 30):
            v.box(X0 + s * 34 - 1, Y0 + h, z + 2, X0 + s * 34 + 1, Y0 + h + 5, z + 6, "yellow_stained_glass", "solid")
        v.box(X0 + s * 20 - 2, Y0 + 16, z - 1, X0 + s * 20 + 2, Y0 + 26, z, "yellow_stained_glass"); v.box(X0 + s * 20, Y0 + 16, z, X0 + s * 20, Y0 + 26, z, "dark_oak_planks")
    door = (abs(v.X - X0) <= 7) & (v.Y >= Y0) & (v.Y <= Y0 + 14 + np.sqrt(np.maximum(49 - (v.X - X0) ** 2, 0))) & (v.Z <= z) & (v.Z >= z - 9)
    v.put((abs(v.X - X0) <= 9) & (v.Y >= Y0) & (v.Y <= Y0 + 16 + np.sqrt(np.maximum(81 - (v.X - X0) ** 2, 0))) & (v.Z == z), "polished_deepslate")
    v.put(door, "air"); v.put(door & (v.Z <= z - 8), "black_concrete")
    v.put((abs(v.X - X0) <= 7) & (v.Y == Y0 - 1) & (v.Z <= Z0 - R + 3) & (v.Z >= z - 9), "red_concrete"); v.put((abs(v.X - X0) <= 8) & (v.Y < Y0 - 1) & (v.Y > Y0 - 5) & (v.Z <= Z0 - R + 3) & (v.Z >= z - 9), "stone_bricks")
    # goose cages on pillars
    for x, h, zz in GOOSE:
        x, zz = X0 + x, Z0 + zz
        v.box(x - 1, Y0, zz - 1, x + 1, Y0 + h - 2, zz + 1, {"stone_bricks": 3, "mossy_stone_bricks": 1})
        v.box(x - 2, Y0 + h - 1, zz - 2, x + 2, Y0 + h - 1, zz + 2, "gold_block")
        for a in (-2, 2):
            for b in (-2, 2):
                v.box(x + a, Y0 + h, zz + b, x + a, Y0 + h + 3, zz + b, "iron_bars")
        v.put((abs(v.X - x) <= 2) & (abs(v.Z - zz) <= 2) & (v.Y == Y0 + h + 4), "gold_block")
        lad = 1 if x < X0 else -1
    v.put((abs(d - R + .5) < .8) & (v.Y == Y0) & (np.sin(th * 14) > -.1) & (v.Z > Z0 - R + 4), "stone_brick_wall", "empty")
    v.put((d > R + .6) & (d <= R + 2) & (v.Y >= Y0) & (v.Y < Y0 + 14), "barrier", "empty")
    v.put((v.X % 4 == 0) & (v.Z % 4 == 0) & (v.Y == Y0 + 2) & (d < R), "light[level=13]", "empty")
    return v


def logic(p: Pack):
    f = p.f
    from arena import armor
    near = "@p[scores={fin=0}]"
    OUT = 150
    f("boss/go", f"""
        scoreboard players set #st g {BOSS}
        scoreboard players set #stt g 0
        scoreboard players set #bs g 1
        scoreboard players set #bt g 0
        scoreboard players set #ph g 1
        time set 13200
        kill @e[tag=gb]
        fill {X0-2} {Y0} {Z0+23} {X0+2} {Y0+2} {Z0+27} air
        execute as @a run function {NS}:sync
        """)
    f("boss/stop", f"kill @e[tag=gb]\nbossbar set {NS}:giant visible false\nscoreboard players set #bs g 0\ntime set 1000\nfunction {NS}:boss/floor")
    f("load", f"""bossbar add {NS}:giant {T("THE GIANT", "gold", bold=True)}\nbossbar set {NS}:giant color yellow\nbossbar set {NS}:giant style notched_12""")
    f("boss/put", f"""
        tp @s {X0+.5} {Y0} {Z0+20.5} 180 -5
        spawnpoint @s {X0} {Y0} {Z0+20} 180 0
        function {NS}:boss/kit
        bossbar set {NS}:giant players @a
        """)
    f("boss/kit", f"""
        clear @s
        {armor("iron", "protection:1")}
        item replace entity @s weapon.offhand with shield[unbreakable={{}}]
        item replace entity @s hotbar.0 with diamond_sword[unbreakable={{}},enchantments={{sharpness:1}},custom_name={T("Giant Slayer", "gold", italic=False)}]
        item replace entity @s hotbar.1 with bow[unbreakable={{}},enchantments={{infinity:1,power:2}}]
        item replace entity @s hotbar.2 with golden_apple 3
        item replace entity @s hotbar.3 with cooked_beef 32
        item replace entity @s inventory.0 with arrow
        """)
    f("boss/tick", f"""
        scoreboard players add #bt g 1
        execute as @a at @s if entity @s[y=-200,dy={Y0+200-4}] run function {NS}:boss/fell
        execute as @a[scores={{dead=1..,fin=0}}] run function {NS}:died
        scoreboard players set @a dead 0
        execute if score #bs g matches 1 run return run function {NS}:boss/intro
        execute if score #bs g matches 2 run return run function {NS}:boss/fight
        execute if score #bs g matches 3 run function {NS}:boss/outro
        """)
    f("boss/fell", f"""
        tp @s {X0+.5} {Y0+1} {Z0+.5}
        execute if entity @s[gamemode=adventure] run damage @s 5 magic
        playsound entity.enderman.teleport player @s {X0} {Y0} {Z0} 2 1
        """)
    say = lambda t, s, c="white": f"execute if score #bt g matches {t} run tellraw @a [{{\"text\":\"Giant: \",\"color\":\"gold\",\"bold\":true}},{{\"text\":{json.dumps(s)},\"color\":\"{c}\",\"bold\":false}}]"
    f("boss/intro", f"""
        execute if score #bt g matches 30 run playsound entity.warden.heartbeat master @a {X0} {Y0} {Z0-30} 10 0.5 1
        execute if score #bt g matches 50 run playsound entity.ravager.step master @a {X0} {Y0} {Z0-30} 10 0.5 1
        execute if score #bt g matches 50 run function {NS}:boss/spawn
        {say(70, "Fee. Fi. Fo. Fum.")}
        {say(115, "YOU TWO. You jumped on my bed. You put LAVA on my carpet.")}
        {say(165, "And now you climb my beanstalk?")}
        execute if score #bt g matches 50..170 as @e[tag=giant] at @s run tp @s ~ ~ ~0.2 0 0
        execute if score #bt g matches 50..170 as @e[tag=giant] at @s if predicate {{type:"minecraft:random_chance",chance:0.06}} run playsound entity.ravager.step master @a ~ ~ ~ 5 0.5 1
        execute if score #bt g matches 185 run playsound entity.ravager.roar master @a {X0} {Y0} {Z0} 10 0.5 1
        execute if score #bt g matches 200.. run function {NS}:boss/begin
        """)
    f("boss/spawn", f"""
        kill @e[tag=gb]
        execute store result score #n g if entity @a
        execute if score #n g matches 3.. run scoreboard players set #n g 2
        scoreboard players set #max g 287
        scoreboard players operation #max g *= #n g
        scoreboard players add #max g 300
        scoreboard players operation #cap g = #max g
        scoreboard players add #cap g {OUT}
        summon giant {X0+.5} {Y0} {Z0-36.5} {{Tags:["giant","gb"],PersistenceRequired:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,DeathLootTable:"minecraft:empty",attributes:[{{id:"minecraft:knockback_resistance",base:1}}],equipment:{{head:{{id:"minecraft:golden_helmet",count:1}}}}}}
        effect give @e[tag=giant] resistance infinite 1 true
        execute store result storage {NS}:boss cap int 1 run scoreboard players get #cap g
        execute store result storage {NS}:boss max int 1 run scoreboard players get #max g
        function {NS}:boss/hp with storage {NS}:boss
        bossbar set {NS}:giant players @a
        bossbar set {NS}:giant visible true
        """)
    f("boss/hp", f"""
        $attribute @e[tag=giant,limit=1] max_health base set $(cap)
        $data merge entity @e[tag=giant,limit=1] {{Health:$(cap)f}}
        $bossbar set {NS}:giant max $(max)
        $bossbar set {NS}:giant value $(max)
        """)
    f("boss/begin", f"""
        scoreboard players set #bs g 2
        scoreboard players set #bt g 0
        data merge entity @e[tag=giant,limit=1] {{Invulnerable:0b}}
        execute as @a at @s run playsound minecraft:music_disc.otherside record @s ~ ~ ~ 0.5 1 1
        """)
    # ---- phases: 1 fight, 2 geese, 3 fight, 4 geese, 5 rage on a shrinking floor
    f("boss/fight", f"""
        execute unless entity @a[scores={{fin=0}}] run return run function {NS}:boss/lost
        execute as @a[scores={{fin=2}}] run function {NS}:boss/wait
        execute unless entity @e[tag=giant] run return 0
        execute store result score #h g run data get entity @e[tag=giant,limit=1] Health
        scoreboard players remove #h g {OUT}
        execute store result bossbar {NS}:giant value run scoreboard players get #h g
        execute if score #h g matches ..0 run return run function {NS}:boss/victory
        scoreboard players operation #f g = #h g
        scoreboard players operation #f g *= #100 g
        scoreboard players operation #f g /= #max g
        execute if score #ph g matches 1 if score #f g matches ..66 run function {NS}:boss/geese
        execute if score #ph g matches 3 if score #f g matches ..33 run function {NS}:boss/geese
        execute if score #ph g matches 2 run function {NS}:boss/p_geese
        execute if score #ph g matches 4 run function {NS}:boss/p_geese
        execute if score #ph g matches 1 run function {NS}:boss/p_fight
        execute if score #ph g matches 3 run function {NS}:boss/p_fight
        execute if score #ph g matches 5 run function {NS}:boss/p_fight
        execute as @e[tag=ring] at @s run function {NS}:boss/ring
        execute as @e[tag=rockm] at @s run function {NS}:boss/rock
        """)
    f("boss/wait", f"""
        scoreboard players add @s rt 1
        execute if score @s rt matches 400.. run function {NS}:boss/revive
        """)
    f("boss/revive", f"""
        scoreboard players set @s fin 0
        gamemode adventure @s
        tp @s {X0+.5} {Y0} {Z0+20.5} 180 0
        function {NS}:boss/kit
        effect give @s instant_health 1 4 true
        effect give @s resistance 3 4 true
        title @s actionbar {T("Back in the fight!", "green")}
        """)
    # one round, 410 ticks: he chases, jumps, chases and throws, jumps. After each landing he stands dizzy for 60 ticks, the opening to hit him.
    f("boss/p_fight", f"""
        scoreboard players operation #p g = #bt g
        scoreboard players set #k g 410
        scoreboard players operation #p g %= #k g
        execute if score #p g matches 0..99 as @e[tag=giant] at @s run function {NS}:boss/chase
        execute if score #p g matches 100 run function {NS}:boss/aim
        execute if score #p g matches 101..134 as @e[tag=giant] at @s run function {NS}:boss/leap
        execute if score #p g matches 135..194 as @e[tag=giant] at @s run function {NS}:boss/dizzy
        execute if score #p g matches 195..264 as @e[tag=giant] at @s run function {NS}:boss/chase
        execute if score #p g matches 205 run function {NS}:boss/throw
        execute if score #p g matches 225 run function {NS}:boss/throw
        execute if score #p g matches 245 run function {NS}:boss/throw
        execute if score #p g matches 265 run function {NS}:boss/call
        execute if score #p g matches 266..280 as @e[tag=giant] at @s run function {NS}:boss/chase
        execute if score #p g matches 281 run function {NS}:boss/aim
        execute if score #p g matches 282..315 as @e[tag=giant] at @s run function {NS}:boss/leap
        execute if score #p g matches 316..375 as @e[tag=giant] at @s run function {NS}:boss/dizzy
        execute if score #p g matches 376..409 as @e[tag=giant] at @s run function {NS}:boss/chase
        """)
    f("boss/dizzy", f"""
        particle crit ~ ~12.5 ~ 1.6 0.2 1.6 0.1 4 force
        execute if score #p g matches 150 run function {NS}:boss/open
        execute if score #p g matches 331 run function {NS}:boss/open
        """)
    f("boss/open", f"""
        playsound entity.ravager.stunned hostile @a ~ ~ ~ 4 0.6
        title @a[scores={{fin=0}}] actionbar {T("He is dizzy! Hit him now!", "green")}
        """)
    f("boss/chase", f"""
        execute unless entity @a[scores={{fin=0}},distance=..2.2] facing entity {near} feet rotated ~ 0 run tp @s ^ ^ ^0.17 ~ ~
        execute if score #ph g matches 5 unless entity @a[scores={{fin=0}},distance=..2.2] facing entity {near} feet rotated ~ 0 run tp @s ^ ^ ^0.23 ~ ~
        scoreboard players operation #q g = #bt g
        scoreboard players operation #q g %= #20 g
        execute if score #q g matches 0 run playsound entity.ravager.step hostile @a ~ ~ ~ 3 0.5
        execute if score #q g matches 10 if entity @a[scores={{fin=0}},distance=..4.6] run function {NS}:boss/kick
        """)
    f("boss/kick", f"""
        swing @s mainhand
        playsound entity.player.attack.knockback hostile @a ~ ~ ~ 2 0.5
        particle sweep_attack ~ ~1.5 ~ 2 0.5 2 0 12 force
        execute as @a[scores={{fin=0}},distance=..4.6] run damage @s 10 mob_attack by @e[tag=giant,limit=1]
        """)
    f("boss/aim", f"""
        kill @e[tag=tgt]
        execute as @r[scores={{fin=0}}] at @s run summon marker ~ {Y0} ~ {{Tags:["tgt","gb"]}}
        playsound entity.ravager.roar hostile @a {X0} {Y0} {Z0} 4 0.7 1
        title @a[scores={{fin=0}}] actionbar {T("He jumps! Get away, then jump over the shockwave!", "yellow")}
        """)
    f("boss/leap", f"""
        scoreboard players add @s rt 1
        execute at @e[tag=tgt,limit=1] run particle dust{{color:[1.0,0.1,0.1],scale:2.5}} ~ ~0.2 ~ 2.6 0 2.6 0 30 force
        execute if score @s rt matches ..22 run tp @s ~ ~0.75 ~
        execute at @s if score @s rt matches 4..22 unless entity @e[tag=tgt,distance=..1] positioned ~ {Y0} ~ unless entity @e[tag=tgt,distance=..1] facing entity @e[tag=tgt,limit=1] feet run function {NS}:boss/glide
        execute at @s if score @s rt matches 25..33 run tp @s ~ ~-1.83 ~
        execute at @s if score @s rt matches 34.. run function {NS}:boss/stomp
        """)
    f("boss/glide", "execute store result score #gy g run data get entity @s Pos[1] 100\ntp @s ^ ^ ^1.1 ~ 0\nexecute store result entity @s Pos[1] double 0.01 run scoreboard players get #gy g")
    f("boss/stomp", f"""
        scoreboard players set @s rt 0
        execute at @s run tp @s ~ {Y0} ~
        execute at @s run particle explosion_emitter ~ ~0.5 ~ 1.5 0 1.5 0 4 force
        execute at @s run particle block{{block_state:"minecraft:stone"}} ~ ~0.5 ~ 4 0.3 4 0.3 300 force
        execute at @s run playsound entity.generic.explode hostile @a ~ ~ ~ 4 0.6
        execute at @s as @a[scores={{fin=0}},distance=..4.5] run damage @s 16 mob_attack by @e[tag=giant,limit=1]
        execute at @s run summon marker ~ ~ ~ {{Tags:["ring","gb"]}}
        execute if score #ph g matches 5 at @s run summon marker ~ ~ ~ {{Tags:["ring","late","gb"]}}
        scoreboard players set @e[tag=ring,tag=!old] rt 30
        scoreboard players set @e[tag=late,tag=!old] rt -60
        tag @e[tag=ring] add old
        kill @e[tag=tgt]
        """)
    f("boss/ring", f"""
        scoreboard players add @s rt 4
        execute if score @s rt matches ..29 run return 0
        execute if score @s rt matches 420.. run return run kill @s
        execute store result storage {NS}:ring r double 0.1 run scoreboard players get @s rt
        scoreboard players operation #ra g = @s rt
        scoreboard players remove #ra g 6
        execute store result storage {NS}:ring a double 0.1 run scoreboard players get #ra g
        scoreboard players add #ra g 12
        execute store result storage {NS}:ring b double 0.1 run scoreboard players get #ra g
        function {NS}:boss/wave with storage {NS}:ring
        """)
    f("boss/wave", "\n".join(f"$execute rotated {a} 0 positioned ^ ^0.25 ^$(r) run particle dust{{color:[1.0,0.75,0.2],scale:2.2}} ~ ~ ~ 0.25 0.15 0.25 0 2 force" for a in range(0, 360, 6)) + f"""
        $execute as @a[scores={{fin=0}},distance=$(a)..$(b)] at @s if entity @s[y={Y0-1},dy=0.75] run function {NS}:boss/zap
        """)
    f("boss/zap", f"""
        execute if score @s cp matches 1.. run return 0
        damage @s 9 mob_attack
        effect give @s levitation 1 4 true
        playsound entity.player.hurt player @a ~ ~ ~ 1 1
        """)
    f("boss/throw", f"""
        execute as @a[scores={{fin=0}}] at @s run summon marker ~ {Y0} ~ {{Tags:["rockm","gb"]}}
        execute as @a[scores={{fin=0}}] at @s run summon block_display ~ {Y0+26} ~ {{Tags:["rockd","rnew","gb"],teleport_duration:24,block_state:{{id:"minecraft:cobblestone"}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-1.5f,0f,-1.5f],scale:[3f,3f,3f]}}}}
        execute as @e[tag=giant] run swing @s mainhand
        playsound entity.snowball.throw hostile @a {X0} {Y0} {Z0} 5 0.4 1
        """)
    f("boss/rock", f"""
        scoreboard players add @s rt 1
        execute if score @s rt matches 3 as @e[tag=rnew,distance=..30,limit=1,sort=nearest] at @s run tp @s ~ {Y0} ~
        execute if score @s rt matches 3 as @e[tag=rnew,distance=..30,limit=1,sort=nearest] run tag @s remove rnew
        particle dust{{color:[1.0,0.1,0.1],scale:1.8}} ~ ~0.2 ~ 1.3 0 1.3 0 14 force
        execute if score @s rt matches 27.. run function {NS}:boss/crash
        """)
    f("boss/crash", f"""
        particle block{{block_state:"minecraft:cobblestone"}} ~ ~0.5 ~ 1.4 0.4 1.4 0.2 120 force
        playsound entity.generic.explode hostile @a ~ ~ ~ 2 1.2
        execute as @a[scores={{fin=0}},distance=..2.7] run damage @s 9 mob_attack
        kill @e[tag=rockd,distance=..4]
        kill @s
        """)
    # at most 2 troops per player in the fight, and never more than 6
    f("boss/call", f"""
        execute store result score #kc g if entity @a[scores={{fin=0}}]
        scoreboard players operation #kc g *= #2 g
        execute if score #kc g matches 7.. run scoreboard players set #kc g 6
        execute store result score #m g if entity @e[tag=kid]
        execute if score #m g >= #kc g run return 0
        playsound entity.zombie.ambient hostile @a {X0} {Y0} {Z0} 5 0.5 1
        execute as @a[scores={{fin=0}}] at @s run function {NS}:boss/baby
        execute if score #ph g matches 3.. as @a[scores={{fin=0}}] run function {NS}:boss/archer
        """)
    f("boss/baby", f"""
        execute store result score #m g if entity @e[tag=kid]
        execute if score #m g >= #kc g run return 0
        summon zombie ~ {Y0} {Z0-24} {{Tags:["kid","gb"],IsBaby:1b,PersistenceRequired:1b,CustomName:{T("Giant Baby", "gold")},attributes:[{{id:"minecraft:scale",base:2.2}},{{id:"minecraft:follow_range",base:60}}],equipment:{{head:{{id:"minecraft:golden_helmet",count:1}}}}}}
        """)
    f("boss/archer", f"""
        execute store result score #m g if entity @e[tag=kid]
        execute if score #m g >= #kc g run return 0
        summon skeleton {X0+6} {Y0} {Z0-24} {{Tags:["kid","gb"],PersistenceRequired:1b,attributes:[{{id:"minecraft:follow_range",base:60}}],equipment:{{head:{{id:"minecraft:golden_helmet",count:1}},mainhand:{{id:"minecraft:bow",count:1}}}}}}
        """)
    f("boss/geese", f"""
        scoreboard players add #ph g 1
        scoreboard players set #bt g 0
        kill @e[tag=tgt]
        data merge entity @e[tag=giant,limit=1] {{Invulnerable:1b}}
        scoreboard players set @e[tag=giant] rt 0
        tp @e[tag=giant] {X0+.5} {Y0} {Z0-22.5} 0 0
        title @a times 5 60 15
        title @a subtitle {T("Shoot the four golden geese on the pillars", "yellow")}
        title @a title {T("He is healing!", "gold")}
        playsound entity.evoker.prepare_summon master @a {X0} {Y0} {Z0} 10 0.6 1
        """ + "\n".join(f"""summon chicken {X0+x+.5} {Y0+h} {Z0+z+.5} {{Tags:["goose","gb"],NoAI:1b,PersistenceRequired:1b,Glowing:1b,Health:16f,DeathLootTable:"minecraft:empty",CustomName:{T("Golden Goose", "yellow")},attributes:[{{id:"minecraft:scale",base:2}},{{id:"minecraft:max_health",base:16}}]}}""" for x, h, z in GOOSE) + "\nexecute as @e[tag=goose] run data merge entity @s {Health:16f}")
    f("boss/p_geese", f"""
        execute at @e[tag=goose] run particle end_rod ~ ~2 ~ 0.4 0.6 0.4 0.02 2 force
        execute as @e[tag=giant] at @s facing entity {near} feet rotated ~ 0 run tp @s ~ ~ ~ ~ ~
        scoreboard players operation #q g = #bt g
        scoreboard players set #k g 60
        scoreboard players operation #q g %= #k g
        execute if score #q g matches 0 run function {NS}:boss/throw
        execute if score #bt g matches 100 run function {NS}:boss/call
        execute if score #bt g matches 400 run function {NS}:boss/call
        execute if score #q g matches 10 run function {NS}:boss/heal
        execute unless entity @e[tag=goose] run function {NS}:boss/freed
        """)
    f("boss/heal", f"""
        execute store result score #gs g if entity @e[tag=goose]
        execute store result score #hh g run data get entity @e[tag=giant,limit=1] Health
        scoreboard players operation #hh g += #gs g
        execute if score #hh g <= #cap g store result entity @e[tag=giant,limit=1] Health float 1 run scoreboard players get #hh g
        """)
    f("boss/freed", f"""
        scoreboard players add #ph g 1
        scoreboard players set #bt g 0
        kill @e[tag=kid]
        data merge entity @e[tag=giant,limit=1] {{Invulnerable:0b}}
        playsound entity.ravager.stunned master @a {X0} {Y0} {Z0} 10 0.5 1
        title @a times 5 40 15
        title @a subtitle {T("Hit him!", "yellow")}
        title @a title {T("The geese are free", "gold")}
        execute as @a[scores={{fin=2}}] run function {NS}:boss/revive
        execute as @a run function {NS}:boss/kit
        effect give @a instant_health 1 4 true
        execute if score #ph g matches 5 run function {NS}:boss/shrink
        """)
    ring = [(r1, r2) for r1, r2 in ((24, 30), (20, 24))]
    f("boss/shrink", f"""
        tellraw @a [{{"text":"Giant: ","color":"gold","bold":true}},{{"text":"THEN WE ALL FALL!","color":"red","bold":false}}]
        playsound entity.generic.explode master @a {X0} {Y0} {Z0} 10 0.5 1
        """)
    import itertools
    cells = [(x, z) for x in range(-30, 31) for z in range(-30, 31) if 20 < np.hypot(x, z) <= 28.5 and not (abs(x) <= 8 and z < -24) and not any(abs(x - gx) <= 2 and abs(z - gz) <= 2 for gx, _, gz in GOOSE)]
    runs = []                                              # merge into x-strips so the edge can crumble with few commands
    for z in range(-30, 31):
        xs = sorted(x for x, q in cells if q == z)
        for _, g in itertools.groupby(enumerate(xs), lambda t: t[1] - t[0]):
            g = [t[1] for t in g]; runs.append((g[0], g[-1], z))
    f("boss/shrink", "\n".join(f"fill {X0+a} {Y0-4} {Z0+z} {X0+b} {Y0} {Z0+z} air" for a, b, z in runs))
    # put the edge back for the next attempt
    back = []
    v = build()
    for a, b, z in runs:
        back.append(f"fill {X0+a} {Y0-4} {Z0+z} {X0+b} {Y0-1} {Z0+z} stone_bricks")
        k = a
        while k <= b:
            m = v.get(X0 + k, Y0 - 1, Z0 + z); e = k
            while e < b and v.get(X0 + e + 1, Y0 - 1, Z0 + z) == m:
                e += 1
            if m and m != "air":
                back.append(f"fill {X0+k} {Y0-1} {Z0+z} {X0+e} {Y0-1} {Z0+z} {m}")
            k = e + 1
    f("boss/floor", "\n".join(back))
    f("boss/lost", f"""
        kill @e[tag=gb,tag=!giant]
        scoreboard players set @e[tag=giant] rt 0
        execute if score #ph g matches 2 run scoreboard players set #ph g 1
        execute if score #ph g matches 4 run scoreboard players set #ph g 3
        execute if score #ph g matches 5 run function {NS}:boss/floor
        execute if score #ph g matches 5 run scoreboard players set #ph g 3
        scoreboard players set #k g 100
        execute if score #ph g matches 3 run scoreboard players set #k g 66
        scoreboard players operation #hh g = #max g
        scoreboard players operation #hh g *= #k g
        scoreboard players operation #hh g /= #100 g
        scoreboard players add #hh g {OUT}
        execute store result entity @e[tag=giant,limit=1] Health float 1 run scoreboard players get #hh g
        data merge entity @e[tag=giant,limit=1] {{Invulnerable:0b}}
        tp @e[tag=giant] {X0+.5} {Y0} {Z0-22.5} 0 0
        scoreboard players set #bt g 0
        execute as @a run function {NS}:boss/revive
        title @a times 5 50 15
        title @a subtitle {T("The Giant laughs and heals up", "gray")}
        title @a title {T("Squashed", "red")}
        """)
    f("boss/victory", f"""
        scoreboard players set #bs g 3
        scoreboard players set #bt g 0
        execute unless score #t{BOSS} g matches 1.. run scoreboard players operation #t{BOSS} g = #stt g
        bossbar set {NS}:giant visible false
        kill @e[tag=gb,tag=!giant]
        execute as @e[tag=giant] at @s run tp @s ~ {Y0} ~
        effect clear @e[tag=giant]
        kill @e[tag=giant]
        stopsound @a record
        title @a times 10 80 20
        title @a subtitle {T("The bigger they are...", "gray")}
        title @a title {T("The Giant has fallen", "gold", bold=True)}
        playsound entity.ender_dragon.death master @a {X0} {Y0} {Z0} 10 0.8 1
        """)
    f("boss/outro", f"""
        execute if score #bt g matches 20 run particle explosion_emitter {X0} {Y0+2} {Z0} 8 2 8 0 20 force
        execute if score #bt g matches 130.. run function {NS}:hero/go
        """)
    f("ending", f"""
        execute if score #st g matches {HERO} unless score #t{HERO} g matches 1.. run function {NS}:hero/time
        function {NS}:leave
        scoreboard players set #end g 0
        execute as @a at @s run playsound minecraft:music_disc.wait record @s ~ ~ ~ 0.6 1 1
        {title("@a", "You beat the map!", "Thanks for playing", "gold", (10, 90, 30))}
        tellraw @a {T(" ")}
        scoreboard players operation #x g = #time g
        function {NS}:clock
        tellraw @a ["",{{"text":"THE LAST ADVENTURE ","color":"gold","bold":true}},{{"text":"finished in ","color":"gray"}},{{"score":{{"name":"#min","objective":"g"}},"color":"yellow"}},{{"text":" min ","color":"gray"}},{{"score":{{"name":"#sec","objective":"g"}},"color":"yellow"}},{{"text":" sec","color":"gray"}}]
        """ + "\n".join(f"""scoreboard players operation #x g = #t{k} g
        function {NS}:clock
        tellraw @a ["",{{"text":"  {n}: ","color":"{c}"}},{{"score":{{"name":"#min","objective":"g"}},"color":"white"}},{{"text":" min ","color":"gray"}},{{"score":{{"name":"#sec","objective":"g"}},"color":"white"}},{{"text":" sec","color":"gray"}}]""" for k, n, c in [(i + 1, s[1], s[2]) for i, s in enumerate(STAGES)] + [(BOSS, "The Giant", "gold"), (HERO, "Herobrine", "red")]) + f"""
        execute as @a run tellraw @a ["",{{"selector":"@s","color":"yellow"}},{{"text":":  ","color":"gray"}},{{"score":{{"name":"@s","objective":"splat"}},"color":"aqua"}},{{"text":" splats, ","color":"gray"}},{{"score":{{"name":"@s","objective":"fall"}},"color":"green"}},{{"text":" falls, ","color":"gray"}},{{"score":{{"name":"@s","objective":"boom"}},"color":"gold"}},{{"text":" mines, ","color":"gray"}},{{"score":{{"name":"@s","objective":"deaths"}},"color":"red"}},{{"text":" deaths","color":"gray"}}]
        give @a {EGG}
        schedule function {NS}:fireworks 20t
        """)
