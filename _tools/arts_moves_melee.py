# -*- coding: utf-8 -*-
"""武技 · 短刀（类 2）、战斧（类 3）、重锤（类 4）。写法照 arts_moves_sword：只用 arts_core 的原语，
键名全局唯一（dg_ / ax_ / mc_ 前缀）；原语里没有的，在下面的小帮手里用 A.fn 拼。

数值以策划书「七类武器的招式」表为准（倍率 = 武器面板伤害的倍数）。

几条约定（和框架的执行环境有关）：
* 位移（dash / charge / tp）之后，同一条函数里后面的命令仍在出招点执行；要在落点出招，用 `positioned as @s`。
* 目标挨一下之后有 10 刻无敌：本模块自己定节奏的多段一律隔 ≥10 刻（或合成一下、其余只做特效）；
  延后的伤害（回旋斧回程、千影、碎山、天坠）用一次性 zone 计时，不占玩家唯一的 repeat 槽。
* 限时属性修饰（狂战、不动、碾甲）记到期刻 + 每 10 刻巡检一次（schedule），到期就摘；修饰 id 都是 rpg:arts_*。
"""

C_DG, C_AX, C_MC = 2, 3, 4
P = "rpg:arts"
O = "rpg_art"
PASS = "#rpg:arts/pass"

STEEL = "minecraft:sweep_attack"
CRIT = "minecraft:crit"
SHADOW = "minecraft:large_smoke"
BLOOD = "minecraft:dust{color:[0.55,0.04,0.06],scale:1.0}"
RAGE = "minecraft:dust{color:[0.80,0.12,0.08],scale:1.2}"
STONE = 'minecraft:block{block_state:{Name:"minecraft:stone"}}'
IRON = 'minecraft:block{block_state:{Name:"minecraft:iron_block"}}'
ME_AT = "execute as @a[tag=rpg.art.me,limit=1] at @s run "
AT_ME = "execute at @a[tag=rpg.art.me,limit=1] run "
# 每类自己的贴图色（招牌贴图用；原语自带的冲击环 / 拖尾仍是公用白金）
T_DG = "#D8364A"      # 短刀：血红
T_AX = "#FF7A2E"      # 战斧：余烬橙
T_MC = "#FFC94A"      # 重锤：金


# ---------------------------------------------------------------------------- 小帮手
def ring(r, particle, n=8, y=0.2, count=1, d=0.1, speed=0):
    """以当前点为圆心、半径 r 的一圈粒子（n 个点）"""
    return ["execute rotated %d 0 positioned ^ ^%s ^%s run particle %s ~ ~ ~ %s 0.05 %s %s %d"
            % (int(i * 360 / n), y, r, particle, d, d, speed, count) for i in range(n)]


def quiet_zone(A, key, life, period, lines):
    """A.zone 去掉自带的地面法阵：只当计时器 / 轮询用的（回程、延后结算、自身增益）不画法阵，招牌贴图自己加"""
    z = A.zone(key, life, period, lines)
    return z[next(i for i, l in enumerate(z) if l.startswith("summon minecraft:marker")):]


def trail(A, key, length, lines, step=0.5):
    """沿当前朝向每 step 格执行 lines（只做特效），碰方块停"""
    A.fn("p/%s/go" % key, ["scoreboard players set #mx_t %s %d" % (O, int(length / step)),
                           "execute positioned ^ ^ ^%s run function %s/p/%s/step" % (step, P, key)])
    A.fn("p/%s/step" % key, list(lines) + [
        "scoreboard players remove #mx_t %s 1" % O,
        "execute unless block ~ ~ ~ %s run return 0" % PASS,
        "execute if score #mx_t %s matches ..0 run return 0" % O,
        "execute positioned ^ ^ ^%s run function %s/p/%s/step" % (step, P, key)])
    return ["function %s/p/%s/go" % (P, key)]


def charge(A, key, dist, end, particle="minecraft:cloud", flat=True):
    """冲锋：每步 0.5 格，遇墙停、贴到敌人（1.6 格内）也停；停下后在落点执行 end（朝向沿用出招时）。
    flat：地面上压平 pitch（不往天上冲），空中保留下压 35°。"""
    A.fn("p/%s/go" % key, ["scoreboard players set #r %s %d" % (O, int(dist * 2))] + (
        ["execute if score #air %s matches 1 run function %s/p/%s/step" % (O, P, key),
         "execute unless score #air %s matches 1 rotated ~ 0 run function %s/p/%s/step" % (O, P, key)] if flat else
        ["function %s/p/%s/step" % (P, key)]) + [
        "execute positioned as @s run function %s/p/%s/end" % (P, key)])
    A.fn("p/%s/step" % key, [
        "execute if entity @e[%s,distance=..1.6,limit=1] run return 0" % A.TGT,
        "execute positioned ^ ^ ^0.5 if block ~ ~ ~ %s if block ~ ~1 ~ %s run function %s/p/%s/move" % (PASS, PASS, P, key)])
    A.fn("p/%s/move" % key, [
        "tp %s ~ ~ ~" % A.ME,
        "particle %s ~ ~1 ~ 0.1 0.2 0.1 0 1" % particle,
        "scoreboard players remove #r %s 1" % O,
        "execute if score #r %s matches 1.. run function %s/p/%s/step" % (O, P, key)])
    A.fn("p/%s/end" % key, list(end))
    return ["function %s/p/%s/go" % (P, key)]


def behind(A, key, radius, m_front, m_back, fx=(), tint=T_DG):
    """闪到 radius 格内最近敌人的身后（按它自己的朝向），面朝它刺一刀：背后得手 m_back，绕不到背后 m_front。
    身后被堵就退一步落到「离施放者远的那一侧」（不算背刺）；两边都堵且够不着就不打。
    返回的行执行后 #mx_go = 1 表示找到了目标。"""
    A.fn("p/%s/go" % key, [
        "scoreboard players set #mx_go %s 0" % O,
        "execute as @e[%s,distance=..%s,limit=1,sort=nearest] at @s run function %s/p/%s/t" % (A.TGT, radius, P, key),
        "tag @e[tag=rpg.art.hit] remove rpg.art.hit"])
    A.fn("p/%s/t" % key, [
        "scoreboard players set #mx_go %s 1" % O,
        "scoreboard players set #mx_bk %s 0" % O,
        "execute rotated as @s rotated ~ 0 positioned ^ ^ ^-1.3 if block ~ ~ ~ %s if block ~ ~1 ~ %s run function %s/p/%s/tpb"
        % (PASS, PASS, P, key),
        "execute if score #mx_bk %s matches 0 facing entity %s feet rotated ~ 0 positioned ^ ^ ^-1.3 if block ~ ~ ~ %s if block ~ ~1 ~ %s run function %s/p/%s/tpf"
        % (O, A.ME, PASS, PASS, P, key),
        "execute if score #mx_bk %s matches 0 unless entity @a[tag=rpg.art.me,distance=..3] run return 0" % O,
        "tag @s add rpg.art.hit",
        "execute if score #mx_bk %s matches 1 run function %s/p/%s/hb" % (O, P, key),
        "execute unless score #mx_bk %s matches 1 run function %s/p/%s/hf" % (O, P, key)])
    # 残影留在出发点（施放者马上闪走，不会糊在自己脸上）
    leave = [AT_ME + l for l in A.fx_after(pos="~ ~1 ~", color=tint)]
    land = ["particle %s ~ ~1 ~ 0.3 0.5 0.3 0.02 8" % SHADOW]
    A.fn("p/%s/tpb" % key, leave + ["tp %s ~ ~ ~ facing entity @s eyes" % A.ME, "scoreboard players set #mx_bk %s 1" % O] + land)
    A.fn("p/%s/tpf" % key, leave + ["tp %s ~ ~ ~ facing entity @s eyes" % A.ME, "scoreboard players set #mx_bk %s 2" % O] + land)
    A.fn("p/%s/hb" % key, A.dmg(m_back) + ["function %s/hit" % P] + A.fx_spark() + A.fx_slash(pos="~ ~1 ~", color=tint, size=2.0, cross=True) + [
                                            "particle minecraft:enchanted_hit ~ ~1 ~ 0.3 0.4 0.3 0.2 12",
                                            "particle %s ~ ~1 ~ 0.2 0.3 0.2 0 6" % BLOOD,
                                            A.sound("minecraft:entity.player.attack.crit", 1, 1.3)] + list(fx))
    A.fn("p/%s/hf" % key, A.dmg(m_front) + ["function %s/hit" % P] + A.fx_spark() + A.fx_slash(pos="~ ~1 ~", color=tint, size=1.8) + [
                                             "particle %s ~ ~1 ~ 0.3 0.4 0.3 0.1 6" % CRIT] + list(fx))
    return ["function %s/p/%s/go" % (P, key)]


def homing(A, key, length, mult, width=1.2, particle=CRIT):
    """回程：从当前点朝施放者眼睛飞回（每步重新瞄准），途经的敌人各打一下，碰到施放者 / 方块 / 走满就停"""
    A.fn("p/%s/go" % key, [
        "scoreboard players set #r %s %d" % (O, int(length * 2)),
        "execute facing entity %s eyes positioned ^ ^ ^0.5 run function %s/p/%s/step" % (A.ME, P, key),
        "tag @e[tag=rpg.art.hit] remove rpg.art.hit"])
    A.fn("p/%s/step" % key, [
        "particle %s ~ ~ ~ 0.05 0.05 0.05 0 2" % particle,
        "execute as @e[%s,distance=..%s] at @s run function %s/p/%s/hit" % (A.TGT, width, P, key),
        "scoreboard players remove #r %s 1" % O,
        "execute if entity @a[tag=rpg.art.me,distance=..2] run return 0",
        "execute unless block ~ ~ ~ %s run return 0" % PASS,
        "execute if score #r %s matches ..0 run return 0" % O,
        "execute facing entity %s eyes positioned ^ ^ ^0.5 run function %s/p/%s/step" % (A.ME, P, key)])
    A.fn("p/%s/hit" % key, A.hit_lines(mult, [A.sound("minecraft:item.trident.hit", 0.6, 1.2)]))
    return ["function %s/p/%s/go" % (P, key)]


def boomerang(A, key, out_len, mult_out, mult_back, delay=12, width=1.2, particle=CRIT):
    """飞出去穿透一路（mult_out），delay 刻后从终点飞回施放者（mult_back）。回程隔 ≥10 刻，躲开无敌帧。"""
    back = homing(A, key + "r", out_len + 3, mult_back, width=width, particle=particle)
    zone = quiet_zone(A, key + "z", delay, delay, [A.sound("minecraft:item.trident.return", 0.8, 1.2)] + back)
    end = ["particle %s ~ ~ ~ 0.1 0.1 0.1 0 4" % CRIT] + ["execute positioned ^ ^ ^-0.5 run " + l for l in zone]
    return A.ray(key, out_len, mult_out, width=width, particle=particle, on_end=end)


def face_zone():
    """把刚放下的 zone marker 转到施放者的水平朝向（zone 执行时 at @s 就带上这个朝向）"""
    return ["execute rotated ~ 0 as @e[type=minecraft:marker,tag=rpg.art.zone,distance=..0.01,limit=1,sort=nearest] run tp @s ~ ~ ~ ~ ~"]


def timed(A, key, obj, mods, ticks):
    """限时属性修饰（as 实体）：先摘旧的再挂，记到期刻到 obj（首次用时建计分板），每 10 刻巡检，到期摘掉。
    mods = [(属性, 数值, 运算)]；修饰 id 一律 rpg:arts_<key>。返回一行（as 实体执行）。"""
    rm = ["attribute @s minecraft:%s modifier remove rpg:arts_%s" % (a, key) for a, _v, _o in mods]
    tag = "rpg.art.t_" + key
    A.fn("p/%s/off" % key, rm + ["tag @s remove %s" % tag])
    A.fn("p/%s/sweep" % key, [
        "execute as @e[tag=%s] if score @s %s <= #now %s run function %s/p/%s/off" % (tag, obj, O, P, key),
        "execute if entity @e[tag=%s,limit=1] run schedule function %s/p/%s/sweep 10t replace" % (tag, P, key)])
    A.fn("p/%s/on" % key, ["scoreboard objectives add %s dummy" % obj] + rm + [
        "attribute @s minecraft:%s modifier add rpg:arts_%s %s %s" % (a, key, v, o) for a, v, o in mods] + [
        "tag @s add %s" % tag,
        "scoreboard players operation @s %s = #now %s" % (obj, O),
        "scoreboard players add @s %s %d" % (obj, ticks),
        "schedule function %s/p/%s/sweep 10t replace" % (P, key)])
    return "function %s/p/%s/on" % (P, key)


# ---------------------------------------------------------------------------- 短刀
def dagger(A):
    C = C_DG
    snd = A.sound
    sig = lambda pos, size=2.0, cross=False: [AT_ME + l for l in A.fx_slash(pos=pos, color=T_DG, size=size, cross=cross)]
    # 1 影步：闪到 6 格内最近敌人身后，0.6 倍；背刺 ×1.5 = 0.9 倍。附近没人就向前小闪 3 格
    A.skill(C, 1, [snd("minecraft:entity.enderman.teleport", 0.6, 1.6), snd("minecraft:entity.player.attack.sweep", 0.8, 1.6)] +
            behind(A, "dg_k1", 6, 0.6, 0.9) +
            ["execute if score #mx_go %s matches 0 run %s" % (O, l) for l in A.dash("dg_k1b", 3, None, particle=SHADOW)])
    # 2 乱刃：1 秒内六刀（4 刻一刀），各 0.3 倍
    A.skill(C, 2, A.repeat("dg_k2", 6, 4, [snd("minecraft:entity.player.attack.sweep", 0.7, 1.7)] +
                           A.area("dg_k2", 2.0, 0.3, fwd=1.4, up=1,
                                  fx=["particle %s ~ ~ ~ 0.4 0.2 0.4 0 1" % STEEL, "particle %s ~ ~ ~ 0.4 0.3 0.4 0.1 3" % CRIT]) +
                           sig("^ ^1.2 ^2", 1.8)))
    # 3 割腱：贴地一刀 0.3 倍，流血（凋零）并缓慢 3 秒，算「被控」
    A.skill(C, 3, [snd("minecraft:entity.player.attack.strong", 0.9, 1.5), snd("minecraft:entity.player.hurt_sweet_berry_bush", 0.6, 1.2)] +
            sig("^ ^0.5 ^2", 2.2) +
            A.area("dg_k3", 2.2, 0.3, fwd=1.6, up=0.5,
                   on_hit=A.bleed(3) + A.slow(3, 1) + ["tag @s add rpg.art.stun", "particle %s ~ ~0.3 ~ 0.3 0.1 0.3 0 6" % BLOOD],
                   fx=["particle %s ~ ~ ~ 0.5 0.1 0.5 0 2" % STEEL]))
    # 4 刃舞：周身 2.5 格旋刃，0.25 倍 ×4（半秒一圈，隔开无敌帧）
    A.skill(C, 4, A.repeat("dg_k4", 4, 10, [snd("minecraft:entity.player.attack.sweep", 0.8, 1.5)] +
                           A.area("dg_k4", 2.5, 0.25, up=1, fx=ring(1.8, STEEL, n=6, y=0))))
    # 5 飞刀：扇形三把（±15°），各 0.5 倍，各打第一个碰到的
    A.skill(C, 5, [snd("minecraft:item.trident.throw", 0.8, 1.8)] + sig("^ ^1.4 ^2.2", 1.6) +
            ["execute rotated ~%d ~ run %s" % (yaw, l) for yaw, k in ((-15, "a"), (0, "b"), (15, "c"))
             for l in A.ray("dg_k5" + k, 10, 0.5, width=1.0, pierce=False, particle=CRIT)])

    # 高阶 · 正序 千影：三个影子同时刺向 5 格内所有敌人（0.6 ×3 合成一下 1.8 倍，避开无敌帧）。
    # 第 2 刻每个敌人身边冒出影子，粒子聚 0.4 秒，第 10 刻三向齐刺。
    A.fn("p/dg_h1v", ["particle %s ~ ~1 ~ 0.5 0.6 0.5 0.01 4" % SHADOW])
    A.fn("p/dg_h1s", A.FX.glyph("trail", 1.8, T_DG, pos="~ ~1 ~", kind="atrail"))
    A.high(C, 1, [snd("minecraft:entity.illusioner.mirror_move", 1, 1.2), snd("minecraft:entity.enderman.teleport", 0.5, 1.4),
                  "particle %s ~ ~1 ~ 2.5 0.4 2.5 0.02 24" % SHADOW] +
           A.fx_circle(10, color=T_DG, life=14) +
           quiet_zone(A, "dg_h1", 10, 2, [
               "execute if score @s rpg_art_zl matches 8 as @e[%s,distance=..5] at @s run function %s/p/dg_h1s" % (A.TGT, P),
               "execute if score @s rpg_art_zl matches 1.. as @e[%s,distance=..5] at @s run function %s/p/dg_h1v" % (A.TGT, P)] +
               ["execute if score @s rpg_art_zl matches 0 run " + l for l in
                [snd("minecraft:entity.player.attack.sweep", 1, 1.4), snd("minecraft:entity.player.attack.crit", 1, 1.2)] +
                A.area("dg_h1x", 5, 1.8, up=0, on_hit=[
                    "execute rotated %d 0 positioned ^ ^1 ^0.9 run particle %s ~ ~ ~ 0 0 0 0 1" % (yaw, STEEL) for yaw in (0, 120, 240)] +
                    A.fx_slash(pos="~ ~1 ~", color=T_DG, size=2.2, cross=True) + [
                    "particle %s ~ ~1 ~ 0.3 0.4 0.3 0.2 8" % CRIT, "particle %s ~ ~1 ~ 0.2 0.3 0.2 0 4" % BLOOD])]))
    # 高阶 · 逆序 血契：3 秒内普攻吸血 30%（伤害统计每满 13.3 点回 4 点）+ 再生 II 3 秒（武技伤害不进统计，用再生补）
    A.fn("p/dg_h2/tick", ["particle %s ~ ~1 ~ 0.3 0.5 0.3 0 2" % BLOOD,
                          "execute if score @s rpg_art_md matches 133.. run function %s/p/dg_h2/heal" % P])
    A.fn("p/dg_h2/heal", ["effect give @s minecraft:instant_health 1 0 true",
                          "scoreboard players remove @s rpg_art_md 133",
                          "particle minecraft:heart ~ ~1.9 ~ 0.3 0.2 0.3 0 1",
                          snd("minecraft:entity.vex.charge", 0.5, 1.6)])
    A.high(C, 2, [snd("minecraft:entity.vex.charge", 0.9, 0.7), snd("minecraft:entity.player.hurt_sweet_berry_bush", 0.7, 0.8),
                  "particle %s ~ ~1 ~ 0.5 0.7 0.5 0 16" % BLOOD,
                  "effect give @s minecraft:regeneration 3 1 true",
                  "scoreboard objectives add rpg_art_md minecraft.custom:minecraft.damage_dealt",
                  "scoreboard players set @s rpg_art_md 0"] +
           A.fx_seal(4, color=T_DG, life=40) +
           quiet_zone(A, "dg_h2", 60, 5, [ME_AT + "function %s/p/dg_h2/tick" % P]))

    # 切手技（切入短刀；按上一招的定位）
    # 1 缠身：闪到 8 格内目标身后，0.5 倍（背刺 0.75）
    A.swap(C, 1, [snd("minecraft:item.armor.equip_chain", 1, 1.6), snd("minecraft:entity.enderman.teleport", 0.5, 1.8)] +
           behind(A, "dg_s1", 8, 0.5, 0.75) +
           ["execute if score #mx_go %s matches 0 run %s" % (O, l) for l in A.dash("dg_s1b", 3, None, particle=SHADOW)])
    # 2 决断：三刀快斩 —— 第一刀就结算 0.9 倍，后两刀只有刀光和声（避免被无敌帧吞）
    A.swap(C, 2, [snd("minecraft:entity.player.attack.sweep", 1, 1.6)] + sig("^ ^1.3 ^2", 2.0, cross=True) +
           A.area("dg_s2", 2.3, 0.9, fwd=1.5, up=1, fx=["particle %s ~ ~ ~ 0.4 0.2 0.4 0 1" % STEEL, "particle %s ~ ~ ~ 0.4 0.3 0.4 0.1 4" % CRIT]) +
           quiet_zone(A, "dg_s2v", 4, 2, ["execute as @a[tag=rpg.art.me,limit=1] at @s positioned ^ ^1 ^1.4 run particle %s ~ ~ ~ 0.3 0.2 0.3 0 1" % STEEL,
                                          ME_AT + snd("minecraft:entity.player.attack.sweep", 0.8, 1.8)] + sig("^ ^1.2 ^2", 1.8)))
    # 3 补刀：前方 3 格，0.4 倍；对被控的敌人改为 0.8 倍并放血 4 秒
    A.fn("p/dg_s3/hb", A.dmg(0.8) + ["function %s/hit" % P] + A.fx_spark() + A.fx_slash(pos="~ ~1 ~", color=T_DG, size=2.0, cross=True) +
         A.bleed(4) + ["particle %s ~ ~1 ~ 0.3 0.4 0.3 0 8" % BLOOD])
    A.fn("p/dg_s3/hn", A.dmg(0.4) + ["function %s/hit" % P] + A.fx_spark())
    A.swap(C, 3, [snd("minecraft:entity.player.attack.strong", 0.9, 1.6)] +
           A.area("dg_s3", 3, None, fwd=1.2, up=1, on_hit=[
               "execute if entity @s[tag=rpg.art.stun] run function %s/p/dg_s3/hb" % P,
               "execute unless entity @s[tag=rpg.art.stun] run function %s/p/dg_s3/hn" % P],
               fx=["particle %s ~ ~ ~ 0.5 0.2 0.5 0 2" % STEEL]))
    # 4 刃旋：周身 2.5 格一圈，0.6 倍
    A.swap(C, 4, [snd("minecraft:entity.player.attack.sweep", 1, 1.3)] +
           A.area("dg_s4", 2.5, 0.6, up=1, fx=ring(1.8, STEEL, n=6, y=0)))
    # 5 返刀：飞刀 8 格穿透 0.5 倍，0.6 秒后飞回再伤一次 0.4 倍
    A.swap(C, 5, [snd("minecraft:item.trident.throw", 0.8, 1.9)] + sig("^ ^1.4 ^2.2", 1.6) + boomerang(A, "dg_s5", 8, 0.5, 0.4, width=1.0))


# ---------------------------------------------------------------------------- 战斧
def axe(A):
    C = C_AX
    snd = A.sound
    sig = lambda pos, size=2.6, cross=False: [AT_ME + l for l in A.fx_slash(pos=pos, color=T_AX, size=size, cross=cross)]
    cleave_fx = ["particle %s ~ ~ ~ 0.5 0.3 0.5 0 2" % STEEL, "particle %s ~ ~-0.6 ~ 0.6 0.1 0.6 0.15 8" % CRIT]
    # 1 冲撞劈：前冲 4 格（贴到敌人就停）劈下，1.0 倍
    A.skill(C, 1, [snd("minecraft:entity.player.attack.strong", 1, 0.8), snd("minecraft:entity.breeze.wind_burst", 0.4, 1.0)] +
            charge(A, "ax_k1", 4, [snd("minecraft:item.mace.smash_ground", 0.6, 1.4)] + A.fx_slash(pos="^ ^1.1 ^2.2", color=T_AX, size=2.8) +
                   A.area("ax_k1h", 2.4, 1.0, fwd=1.2, up=0.8, fx=cleave_fx)))
    # 2 连劈：两次重劈，各 0.9 倍（半秒一劈）
    A.skill(C, 2, A.repeat("ax_k2", 2, 10, [snd("minecraft:entity.player.attack.strong", 1, 0.7)] + sig("^ ^1.2 ^2.2") +
                           A.area("ax_k2", 2.5, 0.9, fwd=1.6, up=1, fx=cleave_fx)))
    # 3 钩拽：前方 5 格内最近一个敌人拉到身前，0.3 倍并缓慢 3 秒（算「被控」）
    A.skill(C, 3, [snd("minecraft:block.chain.place", 1, 0.8), snd("minecraft:item.trident.return", 0.6, 0.8)] +
            A.area("ax_k3", 3, 0.3, fwd=2, up=1, limit=1,
                   on_hit=["particle %s ~ ~1 ~ 0.3 0.4 0.3 0.1 8" % CRIT] + A.FX.glyph("spike", 1.4, T_AX, pos="~ ~1 ~", kind="fade") +
                   A.pull() + A.slow(3, 2) + ["tag @s add rpg.art.stun"]))
    # 4 回旋：周身 3.5 格，0.4 倍 ×4（半秒一圈）
    A.skill(C, 4, A.repeat("ax_k4", 4, 10, [snd("minecraft:entity.player.attack.sweep", 1, 0.6)] +
                           A.area("ax_k4", 3.5, 0.4, up=1, fx=ring(2.6, STEEL, n=8, y=0))))
    # 5 飞斧：回旋斧飞出 9 格，去回各 0.6 倍（0.6 秒后回程）
    A.skill(C, 5, [snd("minecraft:item.trident.throw", 1, 0.7)] + sig("^ ^1.4 ^2.2", 2.0) + boomerang(A, "ax_k5", 9, 0.6, 0.6, width=1.3))

    # 高阶 · 正序 碎山：地面沿直线裂开 6 格，半秒后崩起，2.8 倍并掀起
    erupt = [snd("minecraft:item.mace.smash_ground_heavy", 1, 0.6)] + \
        ["execute positioned ~ ~0.15 ~ run " + l for l in trail(A, "ax_h1e", 6, [
            "particle %s ~ ~ ~ 0.3 0.4 0.3 0.1 8" % STONE] +
            A.FX.glyph("spike", 1.8, T_AX, pos="~ ~0.9 ~", kind="fadel", billboard="vertical"), step=1.0)] + \
        A.ray("ax_h1x", 6, 2.8, width=1.6, up=0.4, particle=CRIT,
              on_hit=A.lift(0.8) + ["particle minecraft:explosion ~ ~0.5 ~ 0 0 0 0 1"])
    A.high(C, 1, [snd("minecraft:entity.player.attack.strong", 1, 0.5), snd("minecraft:block.anvil.land", 0.5, 0.6)] +
           sig("^ ^0.8 ^2.4", 3.0) +
           ["execute rotated ~ 0 positioned ~ ~0.15 ~ run " + l for l in trail(A, "ax_h1v", 6, ["particle %s ~ ~ ~ 0.2 0.05 0.2 0 2" % STONE])] +
           ["execute rotated ~ 0 run " + l for l in quiet_zone(A, "ax_h1", 10, 10, erupt)] + face_zone())
    # 高阶 · 逆序 狂战：5 秒急迫 IV（攻速 +40%）；护甲与韧性 ×0.7 近似「受伤 +20%」
    berserk = timed(A, "ax_h2", "rpg_art_mz", [("armor", -0.3, "add_multiplied_total"),
                                                ("armor_toughness", -0.3, "add_multiplied_total")], 100)
    A.high(C, 2, [snd("minecraft:entity.ravager.roar", 0.7, 1.1), snd("minecraft:item.armor.equip_netherite", 1, 0.8),
                  "particle minecraft:angry_villager ~ ~1.6 ~ 0.4 0.3 0.4 0 4",
                  "particle %s ~ ~1 ~ 0.6 0.8 0.6 0 16" % RAGE,
                  "effect give @s minecraft:haste 5 3 true", berserk] +
           A.fx_seal(4, color=T_AX, life=40) +
           quiet_zone(A, "ax_h2", 100, 10, [ME_AT + "particle %s ~ ~1 ~ 0.3 0.5 0.3 0 2" % RAGE]))

    # 切手技（切入战斧）
    # 1 斩进：前冲 3 格一劈，0.8 倍
    A.swap(C, 1, [snd("minecraft:item.armor.equip_iron", 1, 1.0), snd("minecraft:entity.player.attack.strong", 1, 0.9)] +
           charge(A, "ax_s1", 3, A.fx_slash(pos="^ ^1.1 ^2.2", color=T_AX, size=2.6) +
                  A.area("ax_s1h", 2.4, 0.8, fwd=1.2, up=0.8, fx=cleave_fx)))
    # 2 顺劈：顺势一记重劈，1.0 倍
    A.swap(C, 2, [snd("minecraft:entity.player.attack.strong", 1, 0.6)] + sig("^ ^1.2 ^2.2", 3.0) +
           A.area("ax_s2", 2.5, 1.0, fwd=1.6, up=1, fx=cleave_fx))
    # 3 碾甲：前方 0.5 倍，破甲 4 秒（护甲 ×0.5）
    crush = timed(A, "ax_s3", "rpg_art_ma", [("armor", -0.5, "add_multiplied_total")], 80)
    A.swap(C, 3, [snd("minecraft:entity.player.attack.strong", 1, 0.7), snd("minecraft:item.shield.break", 0.8, 0.8)] +
           A.area("ax_s3", 2.8, 0.5, fwd=1.4, up=1, on_hit=[crush, "particle %s ~ ~1 ~ 0.3 0.4 0.3 0.1 6" % IRON] +
                  A.fx_slash(pos="~ ~1 ~", color=T_AX, size=1.8, cross=True), fx=cleave_fx))
    # 4 抡斧：周身 3.5 格横抡，0.8 倍
    A.swap(C, 4, [snd("minecraft:entity.player.attack.sweep", 1, 0.7)] + A.area("ax_s4", 3.5, 0.8, up=1, fx=ring(2.6, STEEL, n=8, y=0)))
    # 5 掷斧：甩出 8 格 0.7 倍，回程 0.5 倍
    A.swap(C, 5, [snd("minecraft:item.trident.throw", 1, 0.8)] + sig("^ ^1.4 ^2.2", 2.0) + boomerang(A, "ax_s5", 8, 0.7, 0.5, width=1.3))


# ---------------------------------------------------------------------------- 重锤
def mace(A):
    C = C_MC
    snd = A.sound
    crack = "particle %s ~ ~-0.3 ~ 0.5 0.1 0.5 0.1 10" % STONE
    # 1 跃击：向上（略向前）弹起约 6 格，缓降 1 秒后自由落下 —— 用原版重锤下落攻击结算
    A.skill(C, 1, [snd("minecraft:item.mace.smash_air", 1, 1.0), snd("minecraft:entity.breeze.jump", 0.8, 1.0),
                   "particle minecraft:gust ~ ~0.2 ~ 0 0 0 0 1"] + A.fx_ring(3, color=T_MC) + A.leap("mc_k1", 6, -80, fall=1))
    # 2 连砸：三次，各 0.6 倍（半秒一砸）
    A.skill(C, 2, A.repeat("mc_k2", 3, 10, [snd("minecraft:item.mace.smash_ground", 0.9, 1.1)] +
                           A.area("mc_k2", 2.4, 0.6, fwd=1.6, up=0.5, fx=[crack, "particle %s ~ ~ ~ 0.4 0.2 0.4 0.15 6" % CRIT])))
    # 3 震地：4 格内掀起并定身 1 秒，0.8 倍
    A.skill(C, 3, [snd("minecraft:item.mace.smash_ground_heavy", 0.9, 1.2)] +
            A.area("mc_k3", 4, 0.8, up=0.5, on_hit=A.lift(0.8) + A.stun(1),
                   fx=ring(3, STONE, n=12, y=-0.3, count=2) + ["particle minecraft:explosion ~ ~ ~ 0 0 0 0 1"]))
    # 4 冲击波：5 格环形，1.0 倍，略推开
    A.skill(C, 4, [snd("minecraft:item.mace.smash_ground_heavy", 1, 0.8), snd("minecraft:entity.breeze.wind_burst", 0.8, 0.6)] +
            A.area("mc_k4", 5, 1.0, up=0.5, on_hit=A.push(1.0),
                   fx=ring(2.5, "minecraft:cloud", n=8, y=-0.3) + ring(4.5, STONE, n=12, y=-0.3, count=2) +
                   ["execute positioned ~ ~-0.5 ~ run " + l for l in A.fx_ring(6, color=T_MC)]))
    # 5 回音锤：沿地面直线 6 格震波，0.8 倍（每格一道金色尖刺）
    A.skill(C, 5, [snd("minecraft:item.mace.smash_ground", 1, 0.7), snd("minecraft:block.bell.resonate", 0.5, 1.4)] +
            ["execute rotated ~ 0 positioned ~ ~0.15 ~ run " + l for l in trail(A, "mc_k5v", 6, [
                "particle %s ~ ~ ~ 0.3 0.2 0.3 0.05 4" % STONE] +
                A.FX.glyph("spike", 1.2, T_MC, pos="~ ~0.6 ~", kind="fade", billboard="vertical"), step=1.0)] +
            ["execute rotated ~ 0 run " + l for l in A.ray("mc_k5", 6, 0.8, width=1.5, up=0.4, particle=CRIT)])

    # 高阶 · 正序 天坠：直跃 10 格，悬停半秒后砸回地面（传送下落，不吃摔伤），落点半径 7 格 2.4 倍
    A.fn("p/mc_h1s/go", ["effect clear @s minecraft:slow_falling"] +
         A.dash("mc_h1d", 14, None, pitch=90, particle="minecraft:cloud") +
         ["execute positioned as @s run function %s/p/mc_h1s/land" % P])
    A.fn("p/mc_h1s/land", [snd("minecraft:item.mace.smash_ground_heavy", 1, 0.5), snd("minecraft:block.anvil.land", 0.6, 0.5),
                           "particle minecraft:explosion ~ ~0.5 ~ 1.5 0.2 1.5 0 4"] +
         A.fx_ring(14, color=T_MC) + A.fx_seal(8, color=T_MC, life=30) +
         ring(3.5, STONE, n=12, y=0.1, count=3) + ring(6.5, "minecraft:cloud", n=16, y=0.2) +
         ["execute rotated %d 0 positioned ^ ^ ^4 run %s" % (yaw, l) for yaw in (0, 90, 180, 270)
          for l in A.FX.glyph("spike", 2.2, T_MC, pos="~ ~1.1 ~", kind="fadel", billboard="vertical")] +
         A.area("mc_h1x", 7, 2.4, up=0.5, on_hit=A.lift(0.6) + A.push(1.5)))
    A.high(C, 1, [snd("minecraft:item.mace.smash_air", 1, 0.6), "particle minecraft:gust ~ ~0.2 ~ 0 0 0 0 1"] +
           A.fx_ring(4, color=T_MC) +
           A.leap("mc_h1", 10, -90, fall=1) +
           quiet_zone(A, "mc_h1", 10, 10, [ME_AT + "function %s/p/mc_h1s/go" % P]))
    # 高阶 · 逆序 不动：4 秒击退抗性 +1；这期间每 0.25 秒把受到的伤害的 30% 反震给 3.5 格内最近的敌人
    A.fn("p/mc_h2/tick", ["particle minecraft:wax_off ~ ~1 ~ 0.4 0.6 0.4 0 1",
                          "execute if score @s rpg_art_mt matches 1.. run function %s/p/mc_h2/rf" % P])
    A.fn("p/mc_h2/rf", ["scoreboard players operation #d %s = @s rpg_art_mt" % O,
                        "scoreboard players set @s rpg_art_mt 0",
                        "scoreboard players set #m %s 3" % O,
                        "scoreboard players operation #d %s *= #m %s" % (O, O),
                        "scoreboard players operation #d %s /= #10 %s" % (O, O),
                        "execute if score #d %s matches 1.. as @e[%s,distance=..3.5,limit=1,sort=nearest] at @s run function %s/p/mc_h2/rh"
                        % (O, A.TGT, P)])
    A.fn("p/mc_h2/rh", ["function %s/hit" % P, "particle %s ~ ~1 ~ 0.3 0.4 0.3 0.1 6" % CRIT,
                        snd("minecraft:item.shield.block", 0.8, 0.7)] + A.fx_spark(color=T_MC, size=1.2))
    steady = timed(A, "mc_h2", "rpg_art_mk", [("knockback_resistance", 1.0, "add_value")], 80)
    A.high(C, 2, [snd("minecraft:block.anvil.land", 0.8, 0.6), snd("minecraft:item.armor.equip_netherite", 1, 0.6),
                  "particle %s ~ ~0.2 ~ 0.6 0.1 0.6 0 16" % IRON, steady,
                  "scoreboard objectives add rpg_art_mt minecraft.custom:minecraft.damage_taken",
                  "scoreboard players set @s rpg_art_mt 0"] +
           A.fx_seal(4, color=T_MC, life=80) +
           quiet_zone(A, "mc_h2", 80, 5, [ME_AT + "function %s/p/mc_h2/tick" % P]))

    # 切手技（切入重锤）
    # 1 撞开：前撞 3 格，0.6 倍并击退 2 格
    A.swap(C, 1, [snd("minecraft:item.armor.equip_iron", 1, 0.8), snd("minecraft:entity.player.attack.knockback", 1, 0.7)] +
           charge(A, "mc_s1", 3, [snd("minecraft:item.mace.smash_ground", 0.6, 1.3)] + A.fx_burst(1.8, pos="^ ^1 ^2", color=T_MC) +
                  A.area("mc_s1h", 2.4, 0.6, fwd=1, up=0.8, on_hit=A.push(2.0), fx=["particle minecraft:cloud ~ ~ ~ 0.4 0.3 0.4 0.05 6"])))
    # 2 顺砸：顺势一砸，0.9 倍
    A.swap(C, 2, [snd("minecraft:item.mace.smash_ground", 1, 0.9)] +
           A.area("mc_s2", 2.5, 0.9, fwd=1.6, up=0.5, fx=[crack, "particle %s ~ ~ ~ 0.4 0.2 0.4 0.15 6" % CRIT]))
    # 3 封锁：砸地，3.5 格内定身 1 秒，0.5 倍（被定住的头顶落一道金色尖刺）
    A.swap(C, 3, [snd("minecraft:item.mace.smash_ground_heavy", 0.8, 1.3), snd("minecraft:block.chain.place", 0.8, 0.7)] +
           A.area("mc_s3", 3.5, 0.5, up=0.5, on_hit=A.stun(1) + ["particle minecraft:wax_off ~ ~1 ~ 0.3 0.4 0.3 0 4"] +
                  A.FX.glyph("spike", 1.6, T_MC, pos="~ ~0.8 ~", kind="fadel", billboard="vertical"),
                  fx=ring(2.5, STONE, n=10, y=-0.3, count=2)))
    # 4 震环：周身 4 格震地，0.8 倍
    A.swap(C, 4, [snd("minecraft:item.mace.smash_ground_heavy", 1, 0.9)] +
           A.area("mc_s4", 4, 0.8, up=0.5, fx=ring(3, STONE, n=12, y=-0.3, count=2) +
                  ["execute positioned ~ ~-0.5 ~ run " + l for l in A.fx_ring(5, color=T_MC)]))
    # 5 跳砸：跃向 6 格内最近的目标，落点 2.6 格 0.8 倍；附近没人就原地一砸
    slam = [snd("minecraft:item.mace.smash_ground", 1, 0.8), crack] + A.fx_burst(2.0, pos="^ ^0.8 ^2", color=T_MC)
    A.swap(C, 5, [snd("minecraft:entity.breeze.jump", 0.8, 1.1),
                  "scoreboard players set #mx_j %s 0" % O,
                  "execute if entity @e[%s,distance=..6,limit=1] run scoreboard players set #mx_j %s 1" % (A.TGT, O)] +
           ["execute if score #mx_j %s matches 1 facing entity @e[%s,distance=..6,limit=1,sort=nearest] feet run %s" % (O, A.TGT, l)
            for l in charge(A, "mc_s5", 6, slam + A.area("mc_s5h", 2.6, 0.8, up=0.5), flat=False)] +
           ["execute if score #mx_j %s matches 0 run %s" % (O, l) for l in slam + A.area("mc_s5b", 2.6, 0.8, fwd=1, up=0.5)])


def build(A):
    dagger(A)
    axe(A)
    mace(A)
