# -*- coding: utf-8 -*-
"""武技 · 长剑（类 1）。也是招式模块的样板：只用 arts_core 的原语，键名全局唯一（类名前缀）。

数值以策划书「七类武器的招式」表为准（倍率 = 武器面板伤害的倍数）。
"""

C = 1
STEEL = "minecraft:sweep_attack"
EDGE = "minecraft:enchanted_hit"
LIGHT = "minecraft:end_rod"


RIB = "execute if entity @a[tag=rpg.art.me,tag=rpg.h.michael_rib_tag1,limit=1] run function rpg:item/extra/michael_rib_hit"
TINT = "#E8F4FF"      # 长剑：钢白


def build(A):
    snd = A.sound
    sig = lambda pos, size=2.4, cross=False: A.fx_slash(pos=pos, color=TINT, size=size, cross=cross)
    # 1 踏影：前冲 5 格，穿过的敌人 0.8 倍
    A.skill(C, 1, [snd("minecraft:entity.player.attack.sweep", 1, 1.4), snd("minecraft:entity.breeze.wind_burst", 0.5, 1.6)] +
            A.dash("sw_k1", 5, 0.8, particle=STEEL))
    # 2 三连斩：扇形三斩，各 0.7 倍（0.2 秒一斩），第三斩带击退
    A.skill(C, 2, A.repeat("sw_k2", 3, 4, [snd("minecraft:entity.player.attack.sweep", 1, 1.1)] +
                           A.area("sw_k2", 2.3, 0.7, fwd=1.6, up=1, on_hit=A.push(0.6) + [RIB],
                                  fx=["particle %s ~ ~ ~ 0.7 0.2 0.7 0 2" % STEEL]) +
                           ["execute at @a[tag=rpg.art.me,limit=1] run " + l for l in sig("^ ^1.3 ^2.2", 2.2)]))
    # 3 挑空：把前方敌人挑飞 1 秒，0.8 倍
    A.skill(C, 3, [snd("minecraft:entity.player.attack.knockback", 1, 1.2)] +
            A.area("sw_k3", 2.2, 0.8, fwd=1.8, up=1, on_hit=A.lift(1.2) + A.stun(1),
                   fx=["particle minecraft:crit ~ ~ ~ 0.4 0.3 0.4 0.1 8"]))
    # 4 回身斩：周身 3 格，1.0 倍
    A.skill(C, 4, [snd("minecraft:entity.player.attack.sweep", 1, 0.8)] +
            A.area("sw_k4", 3, 1.0, up=1, fx=["particle %s ~ ~ ~ 1.6 0.2 1.6 0 10" % STEEL]))
    # 5 剑气：光刃飞出 8 格，1.0 倍（穿透）
    A.skill(C, 5, [snd("minecraft:item.trident.throw", 1, 1.5)] + sig("^ ^1.4 ^2.4", 2.6) + A.ray("sw_k5", 8, 1.0, width=1.2, particle=EDGE))

    # 高阶 · 正序 十字审判：两道光刃十字交叉（各 1.3 倍，都中就是 2.6 倍）
    A.high(C, 1, [snd("minecraft:block.beacon.power_select", 1, 1.6), snd("minecraft:entity.player.attack.sweep", 1, 0.6)] +
           sig("^ ^1.4 ^4", 5.0, cross=True) +
           ["execute rotated ~-22 ~ run " + l for l in A.ray("sw_h1a", 10, 1.3, width=1.4, particle=LIGHT, on_hit=[RIB, RIB])] +
           ["execute rotated ~22 ~ run " + l for l in A.ray("sw_h1b", 10, 1.3, width=1.4, particle=LIGHT, on_hit=[RIB, RIB])])
    # 高阶 · 逆序 剑冢：身周插下五把剑影，4 秒内靠近的敌人每秒 0.5 倍
    A.high(C, 2, [snd("minecraft:block.anvil.land", 0.8, 1.4), "particle %s ~ ~0.5 ~ 2 0.1 2 0 30" % EDGE] +
           ["execute positioned ^%s ^ ^%s run %s" % (x, z, l) for x, z in ((2, 1), (-2, 1), (0, 2.4), (1.6, -1.6), (-1.6, -1.6))
            for l in A.FX.glyph("spike", 1.6, TINT, pos="~ ~0.9 ~", kind="fadel", life=80, billboard="vertical")] +
           A.zone("sw_h2", 80, 20, ["particle %s ~ ~0.6 ~ 2.4 0.2 2.4 0 14" % EDGE,
                                     "particle minecraft:crit ~ ~1 ~ 2.4 0.4 2.4 0 10"] +
                  A.area("sw_h2z", 3.5, 0.5, up=0.8)))

    # 切手技（切入长剑；按上一招的定位）
    A.swap(C, 1, [snd("minecraft:item.armor.equip_iron", 1, 1.6), snd("minecraft:entity.player.attack.sweep", 1, 1.3)] +
           ["execute if entity @e[%s,distance=..8,limit=1] facing entity @e[%s,distance=..8,limit=1,sort=nearest] feet run %s"
            % (A.TGT, A.TGT, l) for l in A.dash("sw_s1", 6, 0.8, particle=STEEL)] +
           ["execute unless entity @e[%s,distance=..8,limit=1] run %s" % (A.TGT, l) for l in A.dash("sw_s1b", 3, None, particle=STEEL)])
    A.swap(C, 2, A.repeat("sw_s2", 2, 4, [snd("minecraft:entity.player.attack.sweep", 1, 1.2)] +
                          A.area("sw_s2", 2.3, 0.6, fwd=1.6, up=1, fx=["particle %s ~ ~ ~ 0.6 0.2 0.6 0 2" % STEEL])))
    A.swap(C, 3, [snd("minecraft:entity.player.attack.knockback", 1, 1.4)] +
           A.area("sw_s3", 3, 0.6, fwd=1.2, up=1, on_hit=A.lift(1.0) + [
               "execute if entity @s[tag=rpg.art.stun] run function rpg:arts/p/sw_s3x/go"],
               fx=["particle minecraft:crit ~ ~ ~ 0.5 0.3 0.5 0.1 8"]))
    # 挑剑对被控的敌人追加 0.4 倍
    A.fn("p/sw_s3x/go", A.dmg(0.4) + ["function rpg:arts/hit"])
    A.swap(C, 4, [snd("minecraft:entity.player.attack.sweep", 1, 0.9)] +
           A.area("sw_s4", 3, 0.8, up=1, fx=["particle %s ~ ~ ~ 1.5 0.2 1.5 0 8" % STEEL]))
    A.swap(C, 5, [snd("minecraft:item.trident.riptide_1", 0.8, 1.6)] + A.ray("sw_s5", 5, 0.9, width=1.2, particle=EDGE))
