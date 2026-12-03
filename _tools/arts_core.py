# -*- coding: utf-8 -*-
"""武技（格斗模式）的公用部分：常量、七类武器与招式名、招式原语、招式登记。

招式模块（arts_moves_*.py）只用这里的原语写招式效果，再用 skill() / high() / swap() 登记；
框架（add_arts.py）负责进出格斗模式、镜像、冷却、连招、HUD、解锁页，并把登记的招式写成函数。

招式函数的执行环境（框架保证）：
  * as / at 施放者（玩家），rotated as 施放者；在空中时 pitch 已压到向下 35°（空中版本）。
  * 施放者带 tag rpg.art.me；#base rpg_art = 伤害基数（十分之一点：近战 = 攻击伤害属性，远程 = 弓弩折算）；
    #cb rpg_art = 连击加成（百分点，0 / 15 / 30 …）。
  * 命中用 dmg(倍率) 设好 #d，再 function rpg:arts/hit（as 目标）。目标选择器用 TGT（会排除本次已命中的）。
"""
import io
import json
import os

import rpg_ui_style as ui

P = "rpg:arts"
O = "rpg_art"
DO = "rpg_art_do"
OUT = None            # 由框架设成 <dp>/data/rpg/function/arts
COUNT = [0]

C_TAG = "#C9A646"     # [武技] 前缀：和 [力] 同一色（力与技能一家）
C_BODY = "#E6DFCF"
C_MUTED = "#9C9A94"
C_DIM = "#5A5852"
C_READY = ui.READY
C_WARN = ui.WARN

# 目标：敌对生物 + 其他玩家（玩家之间打不打得动交给阵营对战 rpg:pvp 去撤销）
TGT = "type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc"
ME = "@a[tag=rpg.art.me,limit=1]"

# (编号, 键, 名, 五招, (正序高阶, 逆序高阶), 五个切手技, 五招说明, 高阶说明, 切手技说明)
CLASSES = [
    (1, "sword", "长剑",
     ["踏影", "三连斩", "挑空", "回身斩", "剑气"], ("十字审判", "剑冢"),
     ["拔剑追斩", "续刃", "挑剑", "拔剑回旋", "居合剑气"],
     ["前冲 5 格，穿过的敌人 0.8 倍", "扇形三斩，各 0.7 倍", "把前方敌人挑飞 1 秒，0.8 倍", "周身 3 格，1.0 倍", "光刃飞出 8 格，1.0 倍"],
     ["两道光刃十字交叉，2.6 倍", "身周插下五把剑影，4 秒内靠近的敌人每秒 0.5 倍"],
     ["冲到最近的敌人", "追加两斩", "把被控的敌人挑飞", "周身一斩", "短距光刃"]),
    (2, "dagger", "短刀",
     ["影步", "乱刃", "割腱", "刃舞", "飞刀"], ("千影", "血契"),
     ["缠身", "决断", "补刀", "刃旋", "返刀"],
     ["闪到 6 格内敌人身后，0.6 倍，背刺加成", "1 秒内六刀，各 0.3 倍", "流血并缓慢 3 秒", "周身 2.5 格旋刃，0.25 倍 ×4", "扇形三把，各 0.5 倍"],
     ["三个影子同时刺向 5 格内所有敌人，0.6 倍 ×3", "3 秒内攻击吸血 30%"],
     ["闪到目标身后", "三刀快斩", "给被控的敌人放血", "周身一圈", "飞刀收回时再伤一次"]),
    (3, "axe", "战斧",
     ["冲撞劈", "连劈", "钩拽", "回旋", "飞斧"], ("碎山", "狂战"),
     ["斩进", "顺劈", "碾甲", "抡斧", "掷斧"],
     ["前冲 4 格劈下，1.0 倍", "两次重劈，各 0.9 倍", "把 5 格内一个敌人拉到身前并缓慢", "周身 3.5 格，0.4 倍 ×4", "回旋斧去回各 0.6 倍"],
     ["地面沿直线裂开 6 格，2.8 倍", "5 秒内攻速 +40%，受伤 +20%"],
     ["前冲一劈", "顺势一记重劈", "破甲 4 秒", "周身横抡", "甩出飞斧"]),
    (4, "mace", "重锤",
     ["跃击", "连砸", "震地", "冲击波", "回音锤"], ("天坠", "不动"),
     ["撞开", "顺砸", "封锁", "震环", "跳砸"],
     ["弹起约 6 格并短暂缓降，接原版下落攻击", "三次，各 0.6 倍", "4 格内掀起并定身 1 秒，0.8 倍", "5 格环形，1.0 倍", "直线 6 格震波，0.8 倍"],
     ["跃起更高，落地冲击半径 7 格，2.4 倍", "4 秒内不被击退，受到的近战伤害反震 30%"],
     ["前撞击退", "顺势一砸", "砸地定身 1 秒", "周身震地", "跃向 6 格内的目标"]),
    (5, "spear", "长枪",
     ["突刺", "连刺", "钉地", "横扫", "掷枪"], ("千枪", "枪阵"),
     ["展枪", "双刺", "钉枪", "横枪", "脱手枪"],
     ["冲锋 6 格，1.2 倍并推开", "三连刺，各 0.6 倍", "目标定身 1.5 秒", "前方 120° 5 格，0.9 倍", "直线 16 格穿透，1.0 倍"],
     ["前方锥形连刺 8 次，各 0.4 倍", "身周 5 格立起枪林 3 秒，每秒 0.6 倍"],
     ["向前一刺", "两连刺", "把被控的敌人钉地", "半圈横扫", "掷枪后召回"]),
    (6, "bow", "长弓",
     ["后跃射", "连珠", "绊索箭", "箭雨", "穿云箭"], ("流星", "鹰眼"),
     ["退弓", "连发", "压制箭", "散射", "满弓"],
     ["后跃 4 格同时一箭，1.0 倍", "三连射，各 0.6 倍", "命中处 3 秒减速区", "5 格范围 3 秒，每 0.5 秒 0.35 倍", "满弓穿透，1.6 倍"],
     ["一支巨箭从天坠落，4.0 倍", "6 秒内每箭必暴击"],
     ["后跃一箭", "两连射", "缓慢区", "扇形五箭", "立刻满弓一箭"]),
    (7, "crossbow", "劲弩",
     ["抓钩矢", "连弩", "钉矢", "爆裂矢", "狙矢"], ("连环钉", "速射架"),
     ["钩进", "点射", "锁矢", "爆矢", "冷射"],
     ["把自己拉向命中点", "2 秒内自动连射 6 发，各 0.5 倍", "目标定身 1.5 秒", "命中处 3 格爆开，0.8 倍", "1.6 倍，距离越远越痛"],
     ["连射 6 发，每发都带钉射", "原地架弩 4 秒，自动射最近的敌人"],
     ["抓钩拉近", "三连发", "定身 1 秒", "小范围爆开", "立刻装填一发狙矢"]),
]
CL = {c[0]: c for c in CLASSES}
ROLES = ["突进", "连斩", "控制", "范围", "远程"]
RANGED = (6, 7)

# HUD 图标（Codex 按 arts_ref/ART-BRIEF.md 组 2、组 3 画；add_arts_icons 生成字体）：独立字体，不占 default 的码位
HUD_FONT = "rpg:arts_hud"
HUD_NAMES = (["class_" + c[1] for c in CLASSES] +
             ["slot_%d_%s" % (n, s) for n in range(1, 6) for s in ("ready", "cd", "lock")] +
             ["combo_high", "swap"])
HUD = {n: chr(0xE200 + i) for i, n in enumerate(HUD_NAMES)}


def hud_glyph(name, color="#FFFFFF"):
    """一个 HUD 图标的文字组件（位图字形会乘上文字颜色：白色 = 原色，灰色 = 压暗）"""
    return {"text": HUD[name], "font": HUD_FONT, "color": color, "bold": False, "italic": False}

COOLDOWN = 60         # 每招 3 秒（用户 2026-12-03 从 5 秒改成 3 秒；切手技、高阶连招的冷却不变）
SWAP_CD = 100         # 切手技 5 秒
HI_CD = 160           # 高阶连招 8 秒内置冷却
WINDOW = 30           # 连招窗口 1.5 秒
LOCK = 8              # 出招硬直 0.4 秒
COMBO_STEP = 15       # 每多连一招 +15%
COMBO_CAP = 90

REG = {"skill": {}, "high": {}, "swap": {}}

# ---------------------------------------------------------------------------- 贴图特效（用户 2026-12-01「特效足一点，和 Boss 一样，多用贴图」）
# 和原质「力」同一套引擎（boss_fx）：米迦勒的白金贴图（add_michael_fx_art）+ 篡夺者的白图，运行时着色。
# 原语自带：范围 = 地面冲击环 + 爆闪；射线 = 星芒拖尾 + 终点爆闪；冲刺 = 残影 + 斩弧；命中 = 火花；区域 = 法阵。
import boss_fx
import add_michael_fx_art as _mart
import add_arts_fx_art as _aart      # 武技自己的一套（用户 2026-12-02「特效风格统一」）：Dungeons 战斗特效统一加工成白灰，运行时着色

MV = "rpg:michael_vfx/"
GOLD = "#F0CF7A"
PALE = "#FFF6DC"
STEEL_C = "#E8F4FF"
_KINDS = {"fade": dict(life=8, steps=[(4, 4, boss_fx.sc(0.01))]),
          "fadel": dict(life=16, steps=[(8, 8, boss_fx.sc(0.01))]),
          "burstf": dict(life=16, frames=("glyph", "burstf", 8, 2)),
          "wings": dict(life=14, frames=("glyph", "wings", 6, 2)),
          "smoke": dict(life=12, frames=("glyph", "smoke", 6, 2)),
          "halo": dict(life=24, loop=("glyph", "halo", 6, 2)),
          "mshock": dict(life=16, frames=("item", MV + "shock", 8, 2)),
          "mshockh": dict(life=16, frames=("item", MV + "shockh", 8, 2)),
          "ashock": dict(life=16, frames=("item", "rpg:arts_fx/shock", 8, 2)),
          "aslash": dict(life=8, frames=("glyph", "slash", 6, 1)),
          "acres": dict(life=8, frames=("glyph", "crescent", 6, 1)),
          "acleave": dict(life=8, frames=("glyph", "cleave", 6, 1)),
          "awhirl": dict(life=12, frames=("glyph", "whirl", 6, 2)),
          "atrail": dict(life=8, frames=("glyph", "trail", 4, 2))}
AF = "rpg:arts_fx/"
ROLL = "[0f,0f,0.7071f,0.7071f]"     # 绕视线转 90°（十字斩的第二道）


def _w(path, lines):
    fn(path, lines)


FX = boss_fx.Fx(fn=P, tag="rpg.art.fx", life="rpg_art_fl", kind="rpg_art_fk", writer=_w, kinds=_KINDS, arts=[(_aart, _aart.FONT), (_mart, _mart.FONT)])


def fx_ring(size, ground=0.05, color=GOLD):
    """地面冲击环（米迦勒的 shockh 帧动画），size = 直径（格）"""
    return FX.decal(AF + "shock_0", size, int(color.lstrip("#"), 16), pos="~ ~%s ~" % ground, kind="ashock")


def fx_burst(size=1.6, pos="~ ~ ~", color=GOLD):
    return FX.glyph("burst", size, color, pos=pos, kind="burst")


def fx_spark(pos="~ ~1 ~", color=PALE, size=0.8):
    return FX.glyph("star", size, color, pos=pos, frame=1, kind="fade")


def fx_slash(pos="^ ^1.2 ^1.2", color=STEEL_C, size=2.4, cross=False):
    if cross:
        return (FX.glyph("slash", size, color, pos=pos, kind="aslash") +
                FX.glyph("slash", size, color, pos=pos, kind="aslash", lrot=ROLL))
    return FX.glyph("slash", size, color, pos=pos, kind="aslash")


def fx_crescent(pos="^ ^1.2 ^1.8", color=STEEL_C, size=2.0):
    return FX.glyph("crescent", size, color, pos=pos, kind="acres")


def fx_cleave(pos="^ ^1.2 ^1.8", color=STEEL_C, size=2.2):
    return FX.glyph("cleave", size, color, pos=pos, kind="acleave")


def fx_whirl(pos="~ ~1 ~", color=STEEL_C, size=3.0):
    return FX.glyph("whirl", size, color, pos=pos, kind="awhirl")


def fx_trail(pos="~ ~ ~", color=PALE):
    return FX.glyph("star", 0.6, color, pos=pos, kind="fade")


def fx_after(pos="^ ^0.4 ^-1.2", color=PALE):
    return FX.glyph("trail", 1.0, color, pos=pos, kind="atrail")


def fx_seal(size=6, color=GOLD, life=40):
    return FX.decal(AF + "seal", size, int(color.lstrip("#"), 16), pos="~ ~0.06 ~", kind="spin", life=life)


def fx_circle(size=5, color=GOLD, life=60):
    return FX.decal(AF + "circle", size, int(color.lstrip("#"), 16), pos="~ ~0.07 ~", kind="spinr", life=life)

REP = []              # 持续多段：[(id, 键, 间隔刻)]
ZONES = []            # 持续区域：[(id, 键)]


# ---------------------------------------------------------------------------- 写文件
def fn(name, lines):
    path = os.path.join(OUT, name + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def J(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def t(text, colour=C_BODY, bold=False, italic=False):
    return {"text": text, "color": colour, "bold": bold, "italic": italic}


# ---------------------------------------------------------------------------- 登记
def skill(c, k, lines):
    REG["skill"][(c, k)] = list(lines)


def high(c, which, lines):
    """which: 1 = 正序 12345，2 = 逆序 54321"""
    REG["high"][(c, which)] = list(lines)


def swap(c, role, lines):
    """切入 c 类武器、上一招定位 role（1..5）时的切手技"""
    REG["swap"][(c, role)] = list(lines)


# ---------------------------------------------------------------------------- 原语
def dmg(mult):
    """#d = #base × 倍率 × (100 + #cb) / 100（十分之一点）"""
    m = int(round(mult * 100))
    return ["scoreboard players operation #d %s = #base %s" % (O, O),
            "scoreboard players set #m %s %d" % (O, m),
            "scoreboard players operation #d %s *= #m %s" % (O, O),
            "scoreboard players operation #d %s /= #100 %s" % (O, O),
            "scoreboard players operation #m %s = #cb %s" % (O, O),
            "scoreboard players add #m %s 100" % O,
            "scoreboard players operation #d %s *= #m %s" % (O, O),
            "scoreboard players operation #d %s /= #100 %s" % (O, O)]


def hit_lines(mult, on_hit=()):
    """as/at 目标：打一下（倍率 mult，None 表示不打），再做 on_hit"""
    out = ["tag @s add rpg.art.hit"] + fx_spark()
    if mult:
        out += dmg(mult) + ["function %s/hit" % P,
                            "execute if entity @a[tag=rpg.art.me,scores={rpg_art_cls=1..5},limit=1] run function %s/impact" % P]
    return out + list(on_hit)


def area(key, radius, mult, fwd=0.0, up=0.0, on_hit=(), fx=(), limit=None):
    """以 ^ ^up ^fwd 为中心、半径 radius 的球内敌人各打一下。fx 在中心点执行（粒子、音效）。"""
    lim = (",limit=%d,sort=nearest" % limit) if limit else ""
    # 以自己为中心的招不放爆闪（第一人称会糊满屏幕），只要地面冲击环
    vis = fx_ring(radius * 2, ground=round(0.05 - up, 2)) + (fx_burst(min(3.0, 0.8 + radius * 0.5)) if fwd >= 1.5 else [])
    fn("p/%s/go" % key, list(fx) + vis + [
        "execute as @e[%s,distance=..%s%s] at @s run function %s/p/%s/hit" % (TGT, radius, lim, P, key),
        "tag @e[tag=rpg.art.hit] remove rpg.art.hit"])
    fn("p/%s/hit" % key, hit_lines(mult, on_hit))
    return ["execute positioned ^ ^%s ^%s run function %s/p/%s/go" % (up, fwd, P, key)]


def ray(key, length, mult, width=1.0, pierce=True, particle="minecraft:crit", on_hit=(), on_end=(), up=1.5):
    """从眼睛高度沿视线每步 0.5 格，碰到方块停；width = 命中半径。on_end 在终点执行（as 施放者，positioned 终点）。"""
    steps = int(length * 2)
    lim = "" if pierce else ",limit=1,sort=nearest"
    fn("p/%s/go" % key, [
        "scoreboard players set #r %s %d" % (O, steps),
        "scoreboard players set #stop %s 0" % O,
        "execute positioned ~ ~%s ~ positioned ^ ^ ^0.6 run function %s/p/%s/step" % (up, P, key),
        "tag @e[tag=rpg.art.hit] remove rpg.art.hit"])
    end = "function %s/p/%s/end" % (P, key)
    fn("p/%s/step" % key, [
        "particle %s ~ ~ ~ 0.02 0.02 0.02 0 1 force" % particle,
        "scoreboard players operation #rm %s = #r %s" % (O, O),
        "scoreboard players set #3 %s 3" % O,
        "scoreboard players operation #rm %s %%= #3 %s" % (O, O)] + [
        "execute if score #rm %s matches 0 run %s" % (O, l) for l in fx_trail()] + [
        "execute as @e[%s,distance=..%s%s] at @s run function %s/p/%s/hit" % (TGT, width, lim, P, key),
        "execute if score #stop %s matches 1 run return run %s" % (O, end),
        "scoreboard players remove #r %s 1" % O,
        "execute unless block ~ ~ ~ #rpg:arts/pass run return run %s" % end,
        "execute if score #r %s matches ..0 run return run %s" % (O, end),
        "execute positioned ^ ^ ^0.5 run function %s/p/%s/step" % (P, key)])
    fn("p/%s/hit" % key, hit_lines(mult, on_hit) + ([] if pierce else ["scoreboard players set #stop %s 1" % O]))
    fn("p/%s/end" % key, fx_burst(1.4) + list(on_end))
    return ["function %s/p/%s/go" % (P, key)]


def dash(key, dist, mult=None, pitch=None, width=1.3, particle="minecraft:sweep_attack", on_hit=(), after=True):
    """沿视线（或指定 pitch）位移 dist 格，遇墙停；mult 不为 None 时，途经的敌人各打一下。"""
    steps = int(dist * 2)
    hit = ["execute as @e[%s,distance=..%s] at @s run function %s/p/%s/hit" % (TGT, width, P, key)] if mult else []
    fn("p/%s/go" % key, (fx_after() if after else []) + [
        "scoreboard players set #r %s %d" % (O, steps),
        ("execute rotated ~ %s run function %s/p/%s/step" % (pitch, P, key)) if pitch is not None else
        "function %s/p/%s/step" % (P, key),
        "tag @e[tag=rpg.art.hit] remove rpg.art.hit"] + (["execute at %s run %s" % (ME, l) for l in fx_slash(pos="^ ^1.3 ^2.2", size=2.0)] if mult else []))
    fn("p/%s/step" % key, [
        "execute positioned ^ ^ ^0.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function %s/p/%s/move" % (P, key)])
    fn("p/%s/move" % key, [
        "tp %s ~ ~ ~" % ME,
        "particle %s ~ ~1 ~ 0.1 0.2 0.1 0 1" % particle] + hit + [
        "scoreboard players remove #r %s 1" % O,
        "execute if score #r %s matches 1.. run function %s/p/%s/step" % (O, P, key)])
    if mult:
        fn("p/%s/hit" % key, hit_lines(mult, on_hit))
    return ["function %s/p/%s/go" % (P, key)]


def leap(key, dist, pitch, fall=2):
    """跃起：沿 pitch 方向瞬移 dist 格（不打人），再给 fall 秒缓降"""
    return dash(key, dist, None, pitch=pitch, particle="minecraft:crit") + [
        "effect give @s minecraft:slow_falling %d 0 true" % fall]


def repeat(key, times, interval, lines):
    """持续多段：现在先做一次，之后每 interval 刻再做一次，共 times 次（同一时间每人只有一个）"""
    rid = len(REP) + 1
    REP.append((rid, key, interval))
    fn("rep/%d" % rid, list(lines))
    return ["function %s/rep/%d" % (P, rid),
            "scoreboard players set @s rpg_art_rep %d" % (times - 1),
            "scoreboard players set @s rpg_art_repm %d" % rid,
            "scoreboard players set @s rpg_art_repi %d" % interval,
            "scoreboard players operation @s rpg_art_rept = #now %s" % O,
            "scoreboard players add @s rpg_art_rept %d" % interval,
            "scoreboard players operation @s rpg_art_rb = #base %s" % O,
            "scoreboard players operation @s rpg_art_rc = #cb %s" % O]


def zone(key, life, period, lines, where="here"):
    """持续区域：在当前位置（where="here"）放一个 marker，每 period 刻以它为 as/at 执行 lines
    （施放者此时带 rpg.art.me、#base / #cb 是放区域那一刻的值），共 life 刻。"""
    zid = len(ZONES) + 1
    ZONES.append((zid, key))
    fn("z/%d" % zid, list(lines))
    return fx_circle(5, life=life) + ['summon minecraft:marker ~ ~ ~ {Tags:["rpg.art.zone","rpg.art.znew"]}',
            "scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zl %d" % life,
            "scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zp %d" % period,
            "scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zt 0",
            "scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zm %d" % zid,
            "scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zo = @s rpg_fg_id",
            "scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zb = #base %s" % O,
            "scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zc = #cb %s" % O,
            "tag @e[type=minecraft:marker,tag=rpg.art.znew] remove rpg.art.znew",
            "scoreboard players set #zones %s 1" % O]


def at_look(key, dist, lines):
    """在准星指向处（最远 dist 格，碰方块停）执行 lines（as 施放者，positioned 那一点）"""
    steps = int(dist * 2)
    fn("p/%s/go" % key, ["scoreboard players set #r %s %d" % (O, steps),
                         "execute anchored eyes positioned ^ ^ ^0.6 run function %s/p/%s/step" % (P, key)])
    fn("p/%s/step" % key, [
        "scoreboard players remove #r %s 1" % O,
        "execute if entity @e[%s,distance=..1.2,limit=1] run return run function %s/p/%s/at" % (TGT, P, key),
        "execute unless block ~ ~ ~ #rpg:arts/pass run return run function %s/p/%s/at" % (P, key),
        "execute if score #r %s matches ..0 run return run function %s/p/%s/at" % (O, P, key),
        "execute positioned ^ ^ ^0.5 run function %s/p/%s/step" % (P, key)])
    fn("p/%s/at" % key, list(lines))
    return ["function %s/p/%s/go" % (P, key)]


# 目标身上的状态（as 目标）
def stun(seconds):
    s = max(1, int(round(seconds)))
    return ["effect give @s minecraft:slowness %d 6 true" % s, "effect give @s minecraft:weakness %d 1 true" % s,
            "tag @s add rpg.art.stun"]


def slow(seconds, amp=1):
    return ["effect give @s minecraft:slowness %d %d true" % (max(1, int(round(seconds))), amp)]


def bleed(seconds):
    return ["effect give @s minecraft:wither %d 0 true" % max(1, int(round(seconds)))]


def lift(height=1.2):
    """挑飞（as 目标）：一小段向上瞬移 + 短暂飘浮"""
    return ["tp @s ~ ~%s ~" % height, "effect give @s minecraft:levitation 1 1 true"]


def push(dist=1.5):
    """推开（as 目标，背向施放者）"""
    return ["execute facing entity %s feet rotated ~ 0 positioned ^ ^ ^-%s if block ~ ~ ~ #rpg:arts/pass run tp @s ~ ~ ~" % (ME, dist)]


def pull():
    """拉到施放者身前（as 目标）"""
    return ["execute positioned as %s rotated as %s rotated ~ 0 positioned ^ ^ ^1.5 if block ~ ~ ~ #rpg:arts/pass run tp @s ~ ~ ~" % (ME, ME)]


def sound(name, vol=1.0, pitch=1.0):
    return "playsound %s player @a[distance=..16] ~ ~ ~ %s %s" % (name, vol, pitch)


def burst(particle, dx=0.5, dy=0.5, dz=0.5, speed=0.05, count=12):
    return "particle %s ~ ~1 ~ %s %s %s %s %d" % (particle, dx, dy, dz, speed, count)
