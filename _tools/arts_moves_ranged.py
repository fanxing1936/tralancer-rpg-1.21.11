# -*- coding: utf-8 -*-
"""武技 · 长枪（类 5）、长弓（类 6）、劲弩（类 7）。写法照 arts_moves_sword.py：只用 arts_core 的原语，键名全局唯一
（sp_ = 长枪，bw_ = 长弓，xb_ = 劲弩）。数值以策划书「七类武器的招式」表为准（倍率 = 面板伤害 / 满弓箭的倍数）。

弓弩招式全是即时的：用 ray 做「箭」（crit 拖尾 + 弓弩音效），不生成真实箭矢；「下一箭」类的说法一律改成立刻射出。

联动武器（主手是这些武器的镜像时，招式换特效并加一点效果；冷却、键位不变；镜像保留原物品的 custom_data）：
  长枪 1 突刺  wukong_tag（如意金箍棒）/ power_tag（朗基努斯之枪）
  长枪 5 掷枪  michael_spine_tag（米迦勒脊骨）/ lucifer_tag（路西法）
  长弓 4 箭雨  mammon_tag（玛门）
  劲弩 2 连弩  harp_crossbow_tag（竖琴弩）
武器判定只在施放那一刻做（区域 / 多段里不再判，区域是以 marker 身份执行的）。

伤害：同一招里每个目标只结算一次（原版受击无敌帧会吞掉 10 刻内第二次不更大的伤害）；
需要按条件换倍率的（恶魔、低血、距离、被控），用 mult=None 的原语 + on_hit 里分支各打一次。
"""
import rpg_ui_style as ui
import rpg_vfx as vfx

SP, BW, XB = 5, 6, 7
O = "rpg_art"
P = "rpg:arts"

CRIT = "minecraft:crit"
EDGE = "minecraft:enchanted_hit"
SWEEP = "minecraft:sweep_attack"
LIGHT = "minecraft:end_rod"
CHAIN = "dust{color:[0.62,0.62,0.66],scale:0.7}"          # 钩索：铁灰
# 联动武器的配色都取自各自的生成器
GOLD = ui.dust("#FFCC33", 1.0)                                 # 如意金箍棒 [神通] #FFCC33
THRONE = "dust_color_transition{from_color:[0.17,0.17,0.17],to_color:[1.0,0.2,0.0],scale:1.4}"   # 朗基努斯 王座印
FIRE = ui.dust_transition(ui.PASSION, ui.shade(ui.PASSION, 0.7), 1.4)                             # 米迦勒 圣焰（受难红）
FIRE_BIG = ui.dust_transition(ui.PASSION, ui.shade(ui.PASSION, 0.7), 1.6)
BONE = 'block{block_state:{Name:"minecraft:bone_block"}}'
HOLY_FLASH = vfx.flash(ui.PASSION)
VIPER = "dust_color_transition{from_color:[0.290,0.698,0.463],to_color:[0.588,0.792,0.463],scale:1.2}"  # 路西法 鳞绿 → 脊光
VENOM_FLASH = "flash{color:14344834}"
MAMMON = ui.dust(ui.pillar("mammon")["lit"], 1.0)              # 玛门 第七柱亮色 #E6A23C
# 各类自己的贴图色（米迦勒白金贴图运行时着色），一眼分得出是哪类武器
SPEAR_C = "#BFEFFF"     # 长枪：青白
BOW_C = "#CDE58A"       # 长弓：青金
XBOW_C = "#B9A2FF"      # 劲弩：紫
HARP_C = "#FFAA00"      # 竖琴弩 [齐奏]
LUCI_C = "#5FD68C"      # 路西法第一柱亮色（罪器本身是绿）
MAMMON_C = ui.pillar("mammon")["lit"]
EAGLE = '@s[nbt={active_effects:[{id:"minecraft:night_vision",amplifier:4b}]}]'


def has(tag):
    return "items entity @s weapon.mainhand *[minecraft:custom_data~{%s:1b}]" % tag


def build(A):
    snd = A.sound
    ME = A.ME
    TGT = A.TGT

    def call(key):
        return "function %s/p/%s" % (P, key)

    def strike(key, mult):
        """as 目标：打一下（倍率 mult）。返回调用它的命令。"""
        A.fn("p/%s" % key, A.dmg(mult) + ["function %s/hit" % P])
        return call(key)

    def variants(key, default, alts):
        """施放那一刻按主手的联动标签选一套；alts = [(标签, 行)]。各分支互斥，不靠 return run。"""
        out = []
        for i, (tag, lines) in enumerate(alts):
            A.fn("p/%s/v%d" % (key, i), lines)
            out.append("execute if %s run function %s/p/%s/v%d" % (has(tag), P, key, i))
        A.fn("p/%s/v" % key, default)
        out.append("execute " + " ".join("unless " + has(tag) for tag, _ in alts) + " run function %s/p/%s/v" % (P, key))
        return out

    def cone(key, reach, mult, ahead, r, on_hit=(), fx=()):
        """扇形：离施放者 reach 格内、且离前方 ahead 格那一点不超过 r 格的敌人（ahead = r = reach 时约 120°）。"""
        A.fn("p/%s/go" % key, list(fx) + [
            "execute as @e[%s,distance=..%s] positioned ^ ^ ^%s if entity @s[distance=..%s] at @s run function %s/p/%s/hit"
            % (TGT, reach, ahead, r, P, key),
            "tag @e[tag=rpg.art.hit] remove rpg.art.hit"])
        A.fn("p/%s/hit" % key, A.hit_lines(mult, on_hit))
        return ["function %s/p/%s/go" % (P, key)]

    def arc(particle, yaws, dist=2.6, up=1):
        return ["execute rotated ~%d 0 positioned ^ ^%s ^%s run particle %s ~ ~ ~ 0 0 0 0 1" % (y, up, dist, particle) for y in yaws]

    def rot(prefix, lines):
        return [prefix + l for l in lines]

    def spr(key, lines):
        """贴图（summon + 出生登记）包成一个函数，好挂 execute 前缀。"""
        A.fn("p/%s" % key, lines)
        return call(key)

    G = A.FX.glyph

    # =================================================================== 长枪
    # 1 突刺：冲锋 6 格，1.2 倍并推开
    A.skill(SP, 1, variants("sp_k1", [
        snd("minecraft:item.trident.throw", 1, 1.3), snd("minecraft:entity.player.attack.strong", 0.8, 1.2)] +
        A.dash("sp_k1", 6, 1.2, particle=CRIT, on_hit=A.push(1.5) + ["particle %s ~ ~1 ~ 0.3 0.4 0.3 0.2 6" % CRIT]), [
        # 如意金箍棒：筋斗云起步，金色拖尾；神通 —— 撞飞 3 格（普通 1.5 格）
        ("wukong_tag", [snd("minecraft:entity.breeze.wind_burst", 0.7, 1.3), snd("minecraft:item.trident.throw", 1, 1.1),
                        "particle minecraft:gust_emitter_small ~ ~0.4 ~ 0 0 0 0 1",
                        "particle minecraft:cloud ~ ~0.2 ~ 0.5 0.1 0.5 0.02 10"] +
         A.dash("sp_k1w", 6, 1.2, particle=GOLD, on_hit=A.push(3.0) + [
             "particle %s ~ ~1 ~ 0.3 0.4 0.3 0 8" % GOLD, "particle minecraft:cloud ~ ~0.6 ~ 0.3 0.2 0.3 0.03 6"])),
        # 朗基努斯之枪：王座印的暗红渐变拖尾；穿过的敌人撕开伤口 —— 凋零 2 秒
        ("power_tag", [snd("minecraft:item.trident.throw", 1, 0.9), snd("minecraft:entity.player.attack.strong", 0.8, 0.8)] +
         A.dash("sp_k1p", 6, 1.2, particle=THRONE, on_hit=A.push(1.5) + A.bleed(2) + [
             "particle %s ~ ~1 ~ 0.25 0.45 0.25 0.03 10" % THRONE])),
    ]))
    # 2 连刺：三连刺，各 0.6 倍（0.2 秒一刺，穿透 4.5 格）
    A.skill(SP, 2, A.repeat("sp_k2", 3, 4, [snd("minecraft:item.trident.throw", 0.7, 1.6)] +
                            A.ray("sp_k2", 4.5, 0.6, width=0.9, particle=CRIT)))
    # 3 钉地：前方 6 格第一个敌人钉住 1.5 秒（effect 只能整秒 → 2 秒），附 0.5 倍
    A.skill(SP, 3, [snd("minecraft:item.trident.hit_ground", 1, 0.8), snd("minecraft:block.anvil.land", 0.3, 1.8)] +
            A.ray("sp_k3", 6, 0.5, width=1.0, pierce=False, particle=CRIT, on_hit=A.stun(1.5) + G("spike", 1.6, SPEAR_C, pos="~ ~1 ~", kind="fadel") + [
                "particle %s ~ ~1.4 ~ 0.02 0.7 0.02 0 8" % CRIT,
                "particle %s ~ ~0.1 ~ 0.4 0.05 0.4 0 8" % EDGE]))
    # 4 横扫：前方 120° 5 格，0.9 倍
    A.skill(SP, 4, [snd("minecraft:entity.player.attack.sweep", 1, 0.7)] +
            cone("sp_k4", 5, 0.9, 5, 5, fx=arc(SWEEP, (-50, -25, 0, 25, 50)) + A.fx_slash(pos="^ ^1.2 ^2.4", color=SPEAR_C, size=3.6)))
    # 5 掷枪：直线 16 格穿透，1.0 倍
    A.skill(SP, 5, variants("sp_k5", [
        snd("minecraft:item.trident.throw", 1, 0.9)] +
        A.ray("sp_k5", 16, 1.0, width=1.0, particle=CRIT, on_end=[
            "particle %s ~ ~ ~ 0.2 0.2 0.2 0.1 6" % CRIT, snd("minecraft:item.trident.hit_ground", 0.8, 1.0)]), [
        # 米迦勒脊骨：骨与圣焰；恶魔（七魔王、罪仆）1.5 倍，非玩家目标点燃 4 秒
        ("michael_spine_tag", [snd("minecraft:item.trident.throw", 1, 0.8), snd("minecraft:item.firecharge.use", 0.6, 1.2),
                               "execute anchored eyes positioned ^ ^ ^2 run particle %s ~ ~ ~ 0 0 0 0 1" % HOLY_FLASH] +
         G("wings", 2.6, A.PALE, pos="^ ^1.4 ^2.4", kind="wings") +
         A.ray("sp_k5m", 16, None, width=1.1, particle=FIRE, on_hit=[
             "execute if entity @s[tag=rpg.demon] run " + strike("sp_k5m_d", 1.5),
             "execute if entity @s[tag=!rpg.demon,tag=rpg.demon.minion] run " + call("sp_k5m_d"),
             "execute if entity @s[tag=!rpg.demon,tag=!rpg.demon.minion] run " + strike("sp_k5m_n", 1.0),
             "execute if entity @s[type=!minecraft:player] run data modify entity @s Fire set value 80s",
             "particle %s ~ ~0.8 ~ 0.3 0.4 0.3 0 8" % BONE,
             "particle %s ~ ~1 ~ 0.3 0.4 0.3 0.02 8" % FIRE], on_end=[
             "particle %s ~ ~ ~ 0 0 0 0 1" % HOLY_FLASH, "particle %s ~ ~ ~ 0.4 0.4 0.4 0.05 16" % FIRE_BIG] +
             G("column", 3.0, A.GOLD, pos="~ ~1 ~", kind="fadel") + [
             snd("minecraft:item.trident.hit_ground", 0.8, 0.8)])),
        # 路西法 · 堕星：生命 ≥ 9 时付 3 点生命，这一枪 1.5 倍；付不起就是 1.0 倍。落点一道星光从天而降
        ("lucifer_tag", [
            "execute store result score #rg_hp %s run data get entity @s Health" % O,
            "scoreboard players set #rg_pay %s 0" % O,
            "execute if score #rg_hp %s matches 9.. run scoreboard players set #rg_pay %s 1" % (O, O),
            "execute if score #rg_pay %s matches 1 run damage @s 3 minecraft:magic" % O,
            snd("minecraft:entity.ender_dragon.flap", 0.6, 1.7), snd("minecraft:item.trident.throw", 1, 0.7)] +
         A.ray("sp_k5l", 16, None, width=1.1, particle=VIPER, on_hit=[
             "execute if score #rg_pay %s matches 1 run " % O + strike("sp_k5l_p", 1.5),
             "execute unless score #rg_pay %s matches 1 run " % O + strike("sp_k5l_n", 1.0),
             "particle %s ~ ~1 ~ 0.3 0.4 0.3 0.03 10" % VIPER], on_end=[
             "particle %s ~ ~3 ~ 0.05 2.5 0.05 0 16" % LIGHT, "particle %s ~ ~ ~ 0 0 0 0 1" % VENOM_FLASH] +
             G("meteor", 2.8, LUCI_C, pos="~ ~2 ~", kind="fadel") + G("fire", 1.6, LUCI_C, pos="~ ~0.6 ~", kind="fade") + [
             "particle %s ~ ~ ~ 0.5 0.4 0.5 0.03 14" % VIPER, snd("minecraft:item.trident.thunder", 0.4, 1.8)])),
    ]))

    # 高阶 · 正序 千枪：前方锥形连刺 8 次，各 0.4 倍（0.1 秒一刺，每刺换一个偏角）
    yaws = {8: -20, 7: 12, 6: -6, 5: 22, 4: -14, 3: 4, 2: 18, 1: -10}
    A.ray("sp_h1", 7, 0.4, width=1.0, particle=EDGE)
    spike = spr("sp_h1_g", G("spike", 1.8, SPEAR_C, pos="^ ^1.4 ^3.5", kind="fade"))
    A.high(SP, 1, [snd("minecraft:block.beacon.power_select", 0.8, 1.7), "scoreboard players set @s rpg_art_rep 8"] +
           A.fx_slash(pos="^ ^1.3 ^2.8", color=SPEAR_C, size=3.2, cross=True) +
           A.repeat("sp_h1", 8, 2, [snd("minecraft:item.trident.throw", 0.5, 1.8)] + [
               "execute if score @s rpg_art_rep matches %d rotated ~%d ~ run function %s/p/sp_h1/go" % (n, y, P) for n, y in sorted(yaws.items())] + [
               "execute if score @s rpg_art_rep matches %d rotated ~%d ~ run %s" % (n, y, spike) for n, y in sorted(yaws.items())]))
    # 高阶 · 逆序 枪阵：身周 5 格立起枪林 3 秒，每秒 0.6 倍
    A.high(SP, 2, [snd("minecraft:item.trident.hit_ground", 1, 0.6), snd("minecraft:block.anvil.land", 0.5, 1.5),
                   "particle %s ~ ~0.5 ~ 3 0.1 3 0.2 30" % CRIT] + A.fx_seal(10, SPEAR_C, 60) +
           A.zone("sp_h2", 60, 20, [spr("sp_h2_g", sum((G("spike", 1.8, SPEAR_C, pos=p, kind="fadel") for p in
                                                         ("~3 ~0.9 ~", "~-3 ~0.9 ~", "~ ~0.9 ~3", "~ ~0.9 ~-3")), [])),"particle %s ~ ~0.9 ~ 3.2 0.6 3.2 0 16" % CRIT,
                                    "particle %s ~ ~0.2 ~ 3.5 0.1 3.5 0 12" % EDGE,
                                    snd("minecraft:item.trident.hit", 0.6, 1.2)] +
                  A.area("sp_h2z", 5, 0.6, up=0.8)))

    # 切手技（切入长枪）
    # 1 展枪：向前一刺 5 格，0.9 倍
    A.swap(SP, 1, [snd("minecraft:item.armor.equip_iron", 1, 1.4), snd("minecraft:item.trident.throw", 0.9, 1.4)] +
           A.ray("sp_s1", 5, 0.9, width=1.0, particle=CRIT))
    # 2 双刺：两连刺，各 0.6 倍
    A.swap(SP, 2, A.repeat("sp_s2", 2, 4, [snd("minecraft:item.trident.throw", 0.7, 1.7)] +
                           A.ray("sp_s2", 4.5, 0.6, width=0.9, particle=CRIT)))
    # 3 钉枪：前方 6 格一线；被控的敌人 1.0 倍并再钉 2 秒，其余 0.6 倍并缓慢
    A.swap(SP, 3, [snd("minecraft:item.trident.hit_ground", 1, 1.0)] +
           A.ray("sp_s3", 6, None, width=1.1, particle=CRIT, on_hit=[
               "execute if entity @s[tag=rpg.art.stun] run tag @s add rpg.art.rg_pin",
               'execute if entity @s[nbt={active_effects:[{id:"minecraft:slowness",amplifier:6b}]}] run tag @s add rpg.art.rg_pin',
               "execute if entity @s[tag=rpg.art.rg_pin] run " + strike("sp_s3_p", 1.0),
               "execute if entity @s[tag=!rpg.art.rg_pin] run " + strike("sp_s3_n", 0.6),
               "execute if entity @s[tag=rpg.art.rg_pin] run particle %s ~ ~1.4 ~ 0.02 0.7 0.02 0 8" % CRIT,
               "execute if entity @s[tag=rpg.art.rg_pin] run " + spr("sp_s3_g", G("spike", 1.6, SPEAR_C, pos="~ ~1 ~", kind="fadel"))] +
               ["execute if entity @s[tag=rpg.art.rg_pin] run " + l for l in A.stun(2)] +
               ["execute if entity @s[tag=!rpg.art.rg_pin] run " + l for l in A.slow(1, 1)] +
               ["tag @s remove rpg.art.rg_pin"]))
    # 4 横枪：半圈横扫 4 格，0.8 倍
    A.swap(SP, 4, [snd("minecraft:entity.player.attack.sweep", 1, 0.85)] +
           cone("sp_s4", 4, 0.8, 2, 4, fx=arc(SWEEP, (-80, -40, 0, 40, 80), dist=2.2) + A.fx_slash(pos="^ ^1.2 ^2", color=SPEAR_C, size=3.2)))
    # 5 脱手枪：掷出 12 格穿透 0.7 倍；0.6 秒后长枪从落点飞回手里，回程 0.5 倍
    ret = A.zone("sp_s5r", 12, 12, ["execute facing entity %s eyes run function %s/p/sp_s5b/go" % (ME, P)])
    A.fn("p/sp_s5b/go", ["scoreboard players set #rg_n %s 32" % O, snd("minecraft:item.trident.return", 1, 1.2),
                         "function %s/p/sp_s5b/step" % P, "tag @e[tag=rpg.art.hit] remove rpg.art.hit"])
    A.fn("p/sp_s5b/step", [
        "particle %s ~ ~ ~ 0.02 0.02 0.02 0 1" % CRIT,
        "execute as @e[%s,distance=..1] at @s run function %s/p/sp_s5b/hit" % (TGT, P),
        "scoreboard players remove #rg_n %s 1" % O,
        "execute if entity @a[tag=rpg.art.me,limit=1,distance=..2.2] run return 0",
        "execute if score #rg_n %s matches ..0 run return 0" % O,
        "execute positioned ^ ^ ^0.5 run function %s/p/sp_s5b/step" % P])
    A.fn("p/sp_s5b/hit", A.hit_lines(0.5))
    A.swap(SP, 5, [snd("minecraft:item.trident.throw", 1, 1.0)] +
           A.ray("sp_s5", 12, 0.7, width=1.0, particle=CRIT, on_end=["particle %s ~ ~ ~ 0.2 0.2 0.2 0.1 4" % CRIT] + ret))

    # =================================================================== 长弓
    # 鹰眼生效中（夜视 V 级是它的标记）：这一招连击加成 +50 个百分点，约等于原版暴击箭的 1.5 倍。
    # 必须写在每招第一行 —— 多段 / 区域在登记那一刻抄走 #cb。
    eye = ["execute if entity %s run scoreboard players add #cb %s 50" % (EAGLE, O)]
    shoot = snd("minecraft:entity.arrow.shoot", 1, 1.2)

    # 1 后跃射：先一箭（1.0 倍），再向后跃 4 格
    A.skill(BW, 1, eye + [shoot] + A.ray("bw_k1", 24, 1.0, width=0.9, pierce=False, particle=CRIT) +
            rot("execute rotated ~180 0 run ", A.leap("bw_k1l", 4, -20, 1)[:1]) + A.leap("bw_k1l", 4, -20, 1)[1:])
    # 2 连珠：三连射，各 0.6 倍
    A.skill(BW, 2, eye + A.repeat("bw_k2", 3, 4, [snd("minecraft:entity.arrow.shoot", 0.8, 1.4)] +
                                  A.ray("bw_k2", 24, 0.6, width=0.8, pierce=False, particle=CRIT)))
    # 3 绊索箭：一箭（0.4 倍），落点 3 秒减速区（半径 2.5，每 0.5 秒刷一次缓慢 II）
    trip = A.zone("bw_k3z", 60, 10, ["particle %s ~ ~0.15 ~ 2 0.02 2 0 8" % CHAIN, "particle %s ~ ~0.2 ~ 1.8 0.05 1.8 0 4" % CRIT] +
                  A.area("bw_k3z", 2.5, None, on_hit=A.slow(1, 1)))
    A.skill(BW, 3, eye + [shoot] + A.ray("bw_k3", 20, 0.4, width=0.9, pierce=False, particle=CRIT, on_end=[
        snd("minecraft:block.tripwire.attach", 1, 1.2), "particle %s ~ ~0.1 ~ 1.5 0.02 1.5 0 16" % CHAIN] + trip))
    # 4 箭雨：准星处半径 3 的箭雨 3 秒，每 0.5 秒 0.35 倍
    rain = A.zone("bw_k4z", 60, 10, G("rayf", 2.2, BOW_C, pos="~ ~2.4 ~", kind="fade") + ["particle %s ~ ~3 ~ 2.2 1.2 2.2 0 20" % CRIT,
                                     snd("minecraft:entity.arrow.hit", 0.6, 1.1)] +
                  A.area("bw_k4z", 3, 0.35))
    # 玛门 · 什一税：金色箭雨；生命不到三成的目标每段 0.55 倍
    rain_m = A.zone("bw_k4m", 60, 10, G("drop", 2.0, MAMMON_C, pos="~ ~2.4 ~", kind="fade") + ["particle %s ~ ~3 ~ 2.2 1.2 2.2 0 14" % MAMMON,
                                       "particle minecraft:wax_on ~ ~2 ~ 2.2 1 2.2 0.02 8",
                                       snd("minecraft:entity.arrow.hit", 0.6, 1.1)] +
                    A.area("bw_k4m", 3, None, on_hit=[
                        "execute store result score #rg_hp %s run data get entity @s Health 10" % O,
                        "execute store result score #rg_mx %s run attribute @s minecraft:max_health get 3" % O,
                        "execute if score #rg_hp %s <= #rg_mx %s run particle minecraft:wax_on ~ ~1 ~ 0.3 0.4 0.3 0.05 6" % (O, O),
                        "execute if score #rg_hp %s <= #rg_mx %s run " % (O, O) + spr("bw_k4m_g", G("star", 1.0, MAMMON_C, pos="~ ~1.6 ~", kind="fade")),
                        "execute if score #rg_hp %s <= #rg_mx %s run " % (O, O) + strike("bw_k4m_l", 0.55),
                        "execute if score #rg_hp %s > #rg_mx %s run " % (O, O) + strike("bw_k4m_n", 0.35)]))
    A.skill(BW, 4, eye + variants("bw_k4", [
        snd("minecraft:entity.arrow.shoot", 1, 0.9)] +
        A.at_look("bw_k4", 24, ["particle %s ~ ~0.2 ~ 1.5 0 1.5 0 16" % CRIT] + rain), [
        ("mammon_tag", [snd("minecraft:entity.arrow.shoot", 1, 0.9), snd("minecraft:block.amethyst_block.chime", 0.8, 1.6)] +
         A.at_look("bw_k4m", 24, ["particle %s ~ ~0.2 ~ 1.5 0 1.5 0 16" % MAMMON] + rain_m)),
    ]))
    # 5 穿云箭：满弓穿透 32 格，1.6 倍
    A.skill(BW, 5, eye + [snd("minecraft:entity.arrow.shoot", 1, 0.7), snd("minecraft:item.trident.throw", 0.5, 1.6),
                          "execute anchored eyes positioned ^ ^ ^1.5 run particle minecraft:cloud ~ ~ ~ 0.2 0.2 0.2 0.05 8"] +
            A.fx_burst(1.4, pos="^ ^1.4 ^2.6", color=BOW_C) +
            A.ray("bw_k5", 32, 1.6, width=1.0, particle=CRIT))

    # 高阶 · 正序 流星：准星处画圈预警，0.3 秒后一支巨箭从天而降，半径 3 内 4.0 倍
    star = A.zone("bw_h1z", 6, 6, G("meteor", 3.2, BOW_C, pos="~ ~2.2 ~", kind="fadel") + A.fx_burst(3.0, pos="~ ~1 ~", color=BOW_C) + [
                                   "particle %s ~ ~6 ~ 0.05 5 0.05 0 40" % LIGHT,
                                   "particle minecraft:explosion ~ ~0.5 ~ 0 0 0 0 1",
                                   "particle %s ~ ~0.3 ~ 2 0.2 2 0.3 40" % CRIT,
                                   snd("minecraft:entity.generic.explode", 0.6, 1.4), snd("minecraft:item.trident.hit_ground", 1, 0.6)] +
                  A.area("bw_h1z", 3, 4.0, up=0.5))
    A.high(BW, 1, [snd("minecraft:entity.arrow.shoot", 1, 0.5)] +
           A.at_look("bw_h1", 32, ["particle %s ~ ~0.2 ~ 2 0 2 0 24" % CRIT, snd("minecraft:entity.arrow.shoot", 0.6, 0.6)] + star))
    # 高阶 · 逆序 鹰眼：6 秒内弓的武技都按暴击算（见 eye），24 格内的敌人显形 6 秒；夜视图标就是计时
    A.high(BW, 2, ["effect give @s minecraft:night_vision 6 4 true",
                   "effect give @e[%s,distance=..24] minecraft:glowing 6 0 true" % TGT,
                   snd("minecraft:item.spyglass.use", 1, 1.2), snd("minecraft:block.amethyst_block.chime", 0.8, 1.8),
                   "particle %s ~ ~1.7 ~ 0.4 0.3 0.4 0.02 12" % LIGHT] +
           G("eye", 2.0, BOW_C, pos="^ ^1.6 ^2.6", kind="fadel") +
           ["execute as @e[%s,distance=..24,sort=nearest,limit=8] at @s run %s"
            % (TGT, spr("bw_h2_g", G("gaze", 1.0, BOW_C, pos="~ ~2.4 ~", kind="fadel")))])

    # 切手技（切入长弓）
    # 1 退弓：一箭 0.8 倍，向后跃 3 格
    A.swap(BW, 1, eye + [shoot] + A.ray("bw_s1", 20, 0.8, width=0.9, pierce=False, particle=CRIT) +
           rot("execute rotated ~180 0 run ", A.leap("bw_s1l", 3, -20, 1)[:1]) + A.leap("bw_s1l", 3, -20, 1)[1:])
    # 2 连发：两连射，各 0.6 倍
    A.swap(BW, 2, eye + A.repeat("bw_s2", 2, 4, [snd("minecraft:entity.arrow.shoot", 0.8, 1.4)] +
                                 A.ray("bw_s2", 24, 0.6, width=0.8, pierce=False, particle=CRIT)))
    # 3 压制箭：一箭 0.3 倍，落点 2 秒缓慢区（半径 2）
    slowz = A.zone("bw_s3z", 40, 10, ["particle %s ~ ~0.15 ~ 1.6 0.02 1.6 0 6" % CHAIN] +
                   A.area("bw_s3z", 2, None, on_hit=A.slow(1, 1)))
    A.swap(BW, 3, eye + [shoot] + A.ray("bw_s3", 20, 0.3, width=0.9, pierce=False, particle=CRIT, on_end=[
        snd("minecraft:block.tripwire.attach", 0.8, 1.4)] + slowz))
    # 4 散射：扇形五箭（±20°），各 0.5 倍
    A.ray("bw_s4", 16, 0.5, width=0.8, pierce=False, particle=CRIT)
    A.swap(BW, 4, eye + [snd("minecraft:entity.arrow.shoot", 1, 1.0), snd("minecraft:entity.arrow.shoot", 0.7, 1.5)] + [
        "execute rotated ~%d ~ run function %s/p/bw_s4/go" % (y, P) for y in (-20, -10, 0, 10, 20)])
    # 5 满弓：立刻一支满弓穿透箭，24 格 1.2 倍
    A.swap(BW, 5, eye + [snd("minecraft:entity.arrow.shoot", 1, 0.8)] + A.ray("bw_s5", 24, 1.2, width=1.0, particle=CRIT))

    # =================================================================== 劲弩
    bolt = snd("minecraft:item.crossbow.shoot", 1, 1.0)

    # 1 抓钩矢：钩索沿准星（不压低空中视角 —— 抓钩要能往上钩）最远 24 格；
    #   钩中方块或敌人就把自己拉到离落点 1.5 格处，钩中敌人顺带 0.5 倍；落空只响一声
    A.fn("p/xb_k1/tp", ["tp %s ~ ~ ~" % ME, "scoreboard players set #rg_ok %s 2" % O,
                        "effect give %s minecraft:slow_falling 2 0 true" % ME,
                        "particle minecraft:cloud ~ ~0.5 ~ 0.3 0.3 0.3 0.02 6",
                        snd("minecraft:entity.fishing_bobber.retrieve", 1, 0.8)])
    spots = ["^ ^ ^1.5", "^ ^1 ^1.5", "^ ^ ^2.5", "^ ^1 ^2.5", "^ ^ ^3.5"]
    A.fn("p/xb_k1/pull", ["scoreboard players set #rg_ok %s 1" % O,
                          snd("minecraft:block.chain.place", 1, 1.2), "particle %s ~ ~ ~ 0.2 0.2 0.2 0.1 6" % CRIT] +
         A.fx_spark(pos="~ ~ ~", color=XBOW_C, size=1.2) + [
        "execute if score #rg_ok %s matches 1 facing entity %s feet positioned %s if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function %s/p/xb_k1/tp"
        % (O, ME, s, P) for s in spots])
    A.skill(XB, 1, [bolt, snd("minecraft:entity.fishing_bobber.throw", 1, 0.8)] +
            rot("execute rotated as @s run ", A.ray("xb_k1", 24, 0.5, width=0.9, pierce=False, particle=CHAIN, on_end=[
                "scoreboard players set #rg_ok %s 0" % O,
                "execute if score #stop %s matches 1 run scoreboard players set #rg_ok %s 1" % (O, O),
                "execute unless block ~ ~ ~ #rpg:arts/pass run scoreboard players set #rg_ok %s 1" % O,
                "execute if score #rg_ok %s matches 1 run function %s/p/xb_k1/pull" % (O, P),
                "execute if score #rg_ok %s matches 0 at @s run playsound minecraft:block.chain.break player @s ~ ~ ~ 0.6 1.4" % O])))
    # 2 连弩：2 秒内自动连射 6 发，各 0.5 倍
    harp_b = A.hit_lines(0.35, G("rune", 1.1, HARP_C, pos="~ ~1.3 ~", kind="fade") + [snd("minecraft:block.note_block.harp", 0.8, 1.6),
                                "particle minecraft:note ~ ~1.8 ~ 0.3 0.2 0.3 1 2",
                                "particle %s ~ ~1 ~ 0.2 0.3 0.2 0.1 4" % CRIT])
    A.fn("p/xb_k2h_b", harp_b)
    A.skill(XB, 2, variants("xb_k2", A.repeat("xb_k2", 6, 8, [snd("minecraft:item.crossbow.shoot", 0.8, 1.3)] +
                                              A.ray("xb_k2", 24, 0.5, width=0.8, pierce=False, particle=CRIT)), [
        # 竖琴弩 · 齐奏：每一发命中后弹向 5 格内另一个敌人，0.35 倍，带音符
        ("harp_crossbow_tag", A.repeat("xb_k2h", 6, 8, [snd("minecraft:item.crossbow.shoot", 0.8, 1.3),
                                                        snd("minecraft:block.note_block.harp", 0.5, 1.2)] +
                                       A.ray("xb_k2h", 24, 0.5, width=0.8, pierce=False, particle=CRIT, on_hit=[
                                           "particle minecraft:note ~ ~1.8 ~ 0.3 0.2 0.3 1 2",
                                           "execute as @e[%s,distance=..5,sort=nearest,limit=1] at @s run %s" % (TGT, call("xb_k2h_b"))]))),
    ]))
    # 3 钉矢：一发 0.6 倍，目标定身 1.5 秒（整秒 → 2 秒）
    A.skill(XB, 3, [bolt, snd("minecraft:item.crossbow.hit", 1, 0.8)] +
            A.ray("xb_k3", 24, 0.6, width=0.9, pierce=False, particle=CRIT, on_hit=A.stun(1.5) + [
                "particle %s ~ ~1.4 ~ 0.02 0.6 0.02 0 6" % CRIT, "particle %s ~ ~0.1 ~ 0.4 0.05 0.4 0 6" % EDGE]))
    # 4 爆裂矢：直击 0.8 倍，命中处 3 格爆开，旁人 0.8 倍（直击者不重复吃爆炸）
    A.skill(XB, 4, [bolt] + A.ray("xb_k4", 24, 0.8, width=0.9, pierce=False, particle=CRIT, on_end=A.area(
        "xb_k4b", 3, 0.8, fx=G("burst", 2.8, XBOW_C, kind="burst") + ["particle minecraft:explosion ~ ~ ~ 0 0 0 0 1",
                              "particle minecraft:flame ~ ~ ~ 0.8 0.5 0.8 0.05 12",
                              "particle minecraft:smoke ~ ~ ~ 0.8 0.5 0.8 0.02 10",
                              snd("minecraft:entity.generic.explode", 0.6, 1.4)])))

    # 5 狙矢：40 格单体；离施放者 10 格内 1.3 倍、10–20 格 1.6 倍、20 格外 2.0 倍
    def snipe(key, length, near, mid, far):
        return A.ray(key, length, None, width=0.8, pierce=False, particle=EDGE, on_hit=[
            "execute if entity @a[tag=rpg.art.me,limit=1,distance=..10] run " + strike(key + "_1", near),
            "execute if entity @a[tag=rpg.art.me,limit=1,distance=10.001..20] run " + strike(key + "_2", mid),
            "execute if entity @a[tag=rpg.art.me,limit=1,distance=20.001..] run " + strike(key + "_3", far),
            "execute if entity @a[tag=rpg.art.me,limit=1,distance=20.001..] run particle %s ~ ~1 ~ 0.3 0.4 0.3 0.2 10" % CRIT,
            "execute if entity @a[tag=rpg.art.me,limit=1,distance=10.001..] run " + spr(key + "_g", A.fx_slash(pos="~ ~1.2 ~", color=XBOW_C, size=1.8, cross=True)),
            snd("minecraft:item.trident.hit", 0.7, 1.6)])
    A.skill(XB, 5, [snd("minecraft:item.crossbow.shoot", 1, 0.6), snd("minecraft:item.crossbow.loading_end", 0.6, 0.8)] +
            A.fx_burst(1.0, pos="^ ^1.4 ^2.2", color=XBOW_C) +
            snipe("xb_k5", 40, 1.3, 1.6, 2.0))

    # 高阶 · 正序 连环钉：1 秒内连射 6 发，各 0.5 倍，每发都定身 1.5 秒（→ 2 秒）
    A.high(XB, 1, [snd("minecraft:item.crossbow.quick_charge_3", 1, 1.2)] + A.fx_seal(4, XBOW_C, 20) +
           A.repeat("xb_h1", 6, 4, [snd("minecraft:item.crossbow.shoot", 0.8, 1.5)] +
                    A.ray("xb_h1", 24, 0.5, width=0.9, pierce=False, particle=EDGE, on_hit=A.stun(1.5) + G("spike", 1.4, XBOW_C, pos="~ ~1 ~", kind="fade") + [
                        "particle %s ~ ~1.4 ~ 0.02 0.6 0.02 0 4" % CRIT])))
    # 高阶 · 逆序 速射架：原地架弩 4 秒，每 0.5 秒射 16 格内最近的敌人，0.4 倍
    A.ray("xb_h2", 16, 0.4, width=0.9, pierce=False, particle=CRIT, up=0)
    A.high(XB, 2, [snd("minecraft:block.wood.place", 1, 0.8), snd("minecraft:item.crossbow.loading_end", 1, 1.0),
                   "particle %s ~ ~0.5 ~ 0.4 0.3 0.4 0.1 12" % CRIT] + A.fx_seal(3, XBOW_C, 80) +
           A.zone("xb_h2", 80, 10, [
               "particle %s ~ ~1.2 ~ 0.1 0.1 0.1 0 2" % CRIT,
               "execute if entity @e[%s,distance=..16] run %s" % (TGT, snd("minecraft:item.crossbow.shoot", 0.6, 1.5)),
               "execute positioned ~ ~1.2 ~ facing entity @e[%s,distance=..16,sort=nearest,limit=1] eyes run function %s/p/xb_h2/go" % (TGT, P)]))

    # 切手技（切入劲弩）
    # 1 钩进：钩住准星前 16 格第一个敌人拉到身前，0.5 倍并缓慢 1 秒
    A.swap(XB, 1, [bolt, snd("minecraft:block.chain.place", 1, 1.0)] +
           A.ray("xb_s1", 16, 0.5, width=1.0, pierce=False, particle=CHAIN, on_hit=A.pull() + A.slow(1, 1) + [
               snd("minecraft:entity.fishing_bobber.retrieve", 1, 1.0)]))
    # 2 点射：三连发，各 0.45 倍
    A.swap(XB, 2, A.repeat("xb_s2", 3, 4, [snd("minecraft:item.crossbow.shoot", 0.8, 1.4)] +
                           A.ray("xb_s2", 24, 0.45, width=0.8, pierce=False, particle=CRIT)))
    # 3 锁矢：一发 0.4 倍，定身 1 秒
    A.swap(XB, 3, [bolt, snd("minecraft:item.crossbow.hit", 1, 1.0)] +
           A.ray("xb_s3", 24, 0.4, width=0.9, pierce=False, particle=CRIT, on_hit=A.stun(1) + [
               "particle %s ~ ~0.1 ~ 0.3 0.05 0.3 0 5" % EDGE]))
    # 4 爆矢：直击 0.6 倍，2 格小爆，旁人 0.6 倍
    A.swap(XB, 4, [bolt] + A.ray("xb_s4", 20, 0.6, width=0.9, pierce=False, particle=CRIT, on_end=A.area(
        "xb_s4b", 2, 0.6, fx=["particle minecraft:explosion ~ ~ ~ 0 0 0 0 1",
                              "particle minecraft:smoke ~ ~ ~ 0.5 0.3 0.5 0.02 8",
                              snd("minecraft:entity.generic.explode", 0.5, 1.6)])))
    # 5 冷射：立刻一发狙矢；10 格内 1.0、10–20 格 1.3、20 格外 1.6 倍
    A.swap(XB, 5, [snd("minecraft:item.crossbow.shoot", 1, 0.7)] + snipe("xb_s5", 40, 1.0, 1.3, 1.6))
