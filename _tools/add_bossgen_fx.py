# -*- coding: utf-8 -*-
"""BOSS 生成的前端画面（交接书「BOSS 生成 · 分工交接书」，2026-12-03）。

分工：Antigravity 写逻辑（rpg:bossgen/*），在要被看见的地方调用 `function #rpg:bossgen_fx/<事件>`；
这里只往那些函数标签里填画面：粒子、显示实体、标题、播报、音效。标签空着时游戏照样跑。

调用约定（Antigravity 每次调用前写好 storage rpg:bossgen fx，这边只读）：
    boss  saul jacques pope usurper michael lucifer lord1..lord7 hunt
    via   advent / event / lair / item / ritual
    t     本段已过的刻数（omen_tick 每秒调一次）
    len   征兆段总刻数（omen_tick 用来算强度；缺省 600）
    n     序号（altar_step：第几根柱，0 起）
    item  物品键（item_use）
    state / lv  状态键与等级（state）
执行者 as 宿主玩家、at 事件发生点；retreat 是 at BOSS。
画面实体一律带 rpg.bg.fx 与寿命分数 rpg_bg_life；清场：kill @e[tag=rpg.bg.fx,distance=..64]。

素材全部复用：篡夺者的白色可染色贴图（boss_fx 默认）、米迦勒的圣火 / 羽翼 / 光晕（颜色烘焙在图里）。
新物品图标和少量新帧由 GPT 绘制，需求写在 _tools/bossgen_ref/ART-BRIEF.md。

调试预览：/function rpg:bossgen_fx/debug/<boss>（在脚下把整段征兆 → 宣告 → 登场压缩到 12 秒演一遍，不召唤 BOSS）。
"""
import io
import json
import math
import os
import sys

import add_michael_fx_art as MART
import add_usurper_fx_art as UART
import boss_fx
import rpg_ui_style as ui
from display_mob import hook_tag

ICONS_ONLY = "--icons-only" in sys.argv          # build.sh 在 add_bossgen 之后、领取箱之前先跑一次：只装图标、给物品接上 item_model
sys.argv = [a for a in sys.argv if a != "--icons-only"]
DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
RP = sys.argv[2] if len(sys.argv) > 2 else None          # 给了资源包才装物品图标
HERE = os.path.dirname(os.path.abspath(__file__))
FUNC = os.path.join(DP, "data", "rpg", "function", "bossgen_fx")
P = "rpg:bossgen_fx"
TAG = "rpg.bg.fx"
LIFE = "rpg_bg_life"
KIND = "rpg_bg_kd"
ST = "storage rpg:bossgen fx"
M = "storage rpg:bossgen_fx m"
COUNT = [0]

EVENTS = ["omen_start", "omen_tick", "omen_cancel", "announce", "spawn", "retreat", "altar_step", "item_use", "state"]
LORDS = {"lord%d" % p["n"]: p for p in ui.PILLARS}


def w(rel, lines):
    path = os.path.join(FUNC, rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def wj(rel, doc):
    path = os.path.join(DP, "data", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


def J(parts):
    return json.dumps([""] + parts, ensure_ascii=False, separators=(",", ":"))


def seg(text, colour=ui.BROADCAST_BODY, bold=False, italic=False):
    return ui.comp(text, colour, bold, italic)


# ============================================================================ 素材：米迦勒里不和篡夺者重名的那几张
class MichaelOnly:
    """把米迦勒的字形表去掉与篡夺者重名的（burst / ray / star），交给 boss_fx 当第二套图。"""
    @staticmethod
    def glyph_table():
        u = UART.glyph_table()
        return {k: v for k, v in MART.glyph_table().items() if k not in u}

    @staticmethod
    def glyph_text(name, frame=0):
        return MART.glyph_text(name, frame)


LONG = 2400        # 常驻画面的寿命（2 分钟）：登场与叫停时会统一淡出，不必按征兆长度算

KINDS = {
    # 火刑柱 / 余烬柱：从地下 2.4 格升起
    "stake": dict(life=LONG, steps=[(LONG - 2, 15, "translation:[0f,0f,0f]")]),
    # 地面一圈波纹：从小到大，最后变细
    "wave": dict(life=24, steps=[(23, 18, "scale:[30f,1f,30f]"), (5, 5, "scale:[34f,1f,34f]")]),
    "wavel": dict(life=30, steps=[(29, 24, "scale:[48f,1f,48f]"), (5, 5, "scale:[52f,1f,52f]")]),
    # 米迦勒的圣火（8 帧循环）、羽翼展开（6 帧停在最后一帧）、光晕、烟
    "mfire": dict(life=LONG, loop=("glyph", "fire", 8, 2)),
    "mwings": dict(life=80, frames=("glyph", "wings", 6, 4)),
    "mhalo": dict(life=60, loop=("glyph", "halo", 6, 3)),
    "msmoke": dict(life=18, frames=("glyph", "smoke", 6, 3)),
    "mflash": dict(life=12, frames=("glyph", "flash", 4, 3)),
    # 符文：14 帧慢慢闪
    "rune": dict(life=LONG, loop=("glyph", "rune", 14, 3)),
    # 淡出：任何画面被叫停时先缩小再消失
    "sparkloop": dict(life=LONG, loop=("glyph", "spark", 16, 3)),
    "fade": dict(life=6, steps=[(5, 5, "scale:[0.01f,0.01f,0.01f]")]),
}

FX = boss_fx.Fx(fn=P, tag=TAG, life=LIFE, kind=KIND, writer=w, kinds=KINDS, arts=[(MichaelOnly, "rpg:michael_vfx")])


def lit(lines):
    """凡是生成了画面的函数都把 #on 打开（tick 才会去转它们）。"""
    return ["scoreboard players set #on %s 1" % LIFE] + lines


# ============================================================================ 每位 BOSS 的配色与台词
# 播报沿用各 BOSS 战斗里已有的〖〗配色（各自 summon 的那一行），这里不新造颜色。
BOSS = {
    "saul": dict(name="疯人王 扫罗", tag="扫罗", gloss="The Mad King", tc="#D8DEE6", nc=ui.WHITE, col="#8C96A2",
                 sub="今天的课，从这里开始。", retreat="今天的课就到这里。"),
    "jacques": dict(name="圣殿大团长 雅克", tag="雅克", gloss="The Burning Oath", tc=ui.BROADCAST_WARN, nc="#FF8A3D", col="#FF8A3D",
                    sub="以圣殿之誓，审判此人。", retreat="火会等你。"),
    "pope": dict(name="教　皇", tag="教廷", gloss="Sancta Sedes", tc=ui.BROADCAST_HOLY, nc=ui.HOLY_LIGHT, col=ui.HOLY,
                 sub="你被传唤至圣座之前。", retreat="退下吧。圣座还会再召见你。"),
    "usurper": dict(name="篡夺者 达里奥·所罗门", tag="篡夺者", gloss="Usurpator", tc="#B784D6", nc=ui.CYAN_LIGHT, col=ui.CYAN,
                    sub="这把椅子没有人坐。", retreat="权柄不急。"),
    "michael": dict(name="天使长 米迦勒", tag="天使长", gloss="Quis ut Deus", tc="#FF805F", nc="#FFF5EE", col="#FFD0BD",
                    sub="在天上就有了争战。", retreat="你还不配被审判。"),
    "lucifer": dict(name="撒　旦", tag="撒旦出坑", gloss="Lucifer", tc=ui.pillar(1)["lit"], nc=ui.WHITE, col=ui.WARN,
                    sub="无底坑打开了。", retreat="你还会回来的，你们都会。"),
    "hunt": dict(name="圣卫追猎", tag="教廷", gloss="Venatio", tc=ui.BROADCAST_HOLY, nc=ui.HOLY_LIGHT, col=ui.HOLY,
                 sub="教廷的人在找你。", retreat="他们会再来。"),
}
for k, p in LORDS.items():
    BOSS[k] = dict(name=p["who"], tag=p["who"], gloss=p["slug"].capitalize(), tc=ui.pillar_mid(p), nc=ui.WHITE, col=p["lit"],
                   sub="「%s」从王座上醒来。" % p["sin"], retreat="余烬还没有熄。", pillar=p)


def broadcast(k, body, gloss=True, to="@a[distance=..64]"):
    b = BOSS[k]
    parts = [seg("〖%s〗" % b["tag"], b["tc"], True)]
    if gloss:
        parts.append(seg(" " + ui.fraktur(b["gloss"]), ui.BROADCAST_GLOSS))
    parts += [seg(ui.GAP + body)]
    return "tellraw %s %s" % (to, J(parts))


def title(k, sub=None, to="@a[distance=..64]"):
    b = BOSS[k]
    return ["title %s times 10 60 20" % to,
            "title %s subtitle %s" % (to, J([seg(ui.fraktur(b["gloss"]) + "  ", ui.BROADCAST_GLOSS), seg(sub or b["sub"], ui.BROADCAST_NAME)])),
            "title %s title %s" % (to, J([seg(b["name"], b["nc"], True)]))]


def actionbar(text, colour=ui.BROADCAST_BODY):
    return "title @s actionbar %s" % J([seg(text, colour, False, True)])


# ============================================================================ 通用部件
def read_vars():
    """#t（刻）、#len、#ph（0–3 的强度档）、#left（征兆还剩刻数）、#n。"""
    return ["execute store result score #t %s run data get %s.t" % (LIFE, ST),
            "execute store result score #len %s run data get %s.len" % (LIFE, ST),
            "execute if score #len %s matches ..0 run scoreboard players set #len %s 600" % (LIFE, LIFE),
            "execute store result score #n %s run data get %s.n" % (LIFE, ST),
            "scoreboard players operation #ph %s = #t %s" % (LIFE, LIFE),
            "scoreboard players set #4 %s 4" % LIFE,
            "scoreboard players operation #ph %s *= #4 %s" % (LIFE, LIFE),
            "scoreboard players operation #ph %s /= #len %s" % (LIFE, LIFE),
            "scoreboard players operation #left %s = #len %s" % (LIFE, LIFE),
            "scoreboard players operation #left %s -= #t %s" % (LIFE, LIFE),
            "execute if score #left %s matches ..0 run scoreboard players set #left %s 20" % (LIFE, LIFE),
            "scoreboard players set #20 %s 20" % LIFE,
            "scoreboard players operation #s %s = #t %s" % (LIFE, LIFE),
            "scoreboard players operation #s %s /= #20 %s" % (LIFE, LIFE)]


def ring_points(r, count, start=0.0):
    return [(round(r * math.cos(math.radians(start + 360.0 * i / count)), 2), round(r * math.sin(math.radians(start + 360.0 * i / count)), 2))
            for i in range(count)]


def heartbeat():
    return "playsound minecraft:entity.warden.heartbeat hostile @s ~ ~ ~ 0.6 0.6"


def dispatch():
    """ev/<事件>：按 boss 键分发；没有专门画面的事件走 generic。"""
    for ev in EVENTS:
        lines = ["# #rpg:bossgen_fx/%s 的入口（as 宿主 at 事件点）：按 %s.boss 分发" % (ev, ST)] + read_vars()
        for k in BOSS:
            if os.path.exists(os.path.join(FUNC, k, ev + ".mcfunction")):
                lines.append('execute if data %s{boss:"%s"} run return run function %s/%s/%s' % (ST, k, P, k, ev))
        if os.path.exists(os.path.join(FUNC, "generic", ev + ".mcfunction")):
            lines.append("function %s/generic/%s" % (P, ev))
        w("ev/" + ev, lines)
        wj("rpg/tags/function/bossgen_fx/%s.json" % ev, {"values": ["%s/ev/%s" % (P, ev)]})


# ============================================================================ 通用画面
def generic():
    w("generic/omen_start", lit([heartbeat(), actionbar("……有什么东西在靠近。")]))
    w("generic/omen_tick", ["execute if score #ph %s matches 2.. run %s" % (LIFE, heartbeat()),
                           "particle minecraft:%s ~ ~0.2 ~ 4 0.1 4 0 16"
                           % ui.dust_transition(ui.BROADCAST_BODY, ui.MUTED, 1.4)])
    w("generic/omen_cancel", ["# 叫停：64 格内本系统的画面 6 刻内淡出",
                             "execute as @e[tag=%s,distance=..64] run scoreboard players set @s %s 6" % (TAG, LIFE),
                             "execute as @e[tag=%s,distance=..64] run scoreboard players set @s %s %d" % (TAG, KIND, FX.ids["fade"]),
                             "particle minecraft:large_smoke ~ ~1 ~ 1.5 0.6 1.5 0.02 24",
                             "playsound minecraft:block.fire.extinguish hostile @a[distance=..24] ~ ~ ~ 0.6 0.6"])
    w("generic/spawn", lit(["# 登场一刻：64 格内征兆画面淡出，落点一闪",
                            "execute as @e[tag=%s,distance=..64] run scoreboard players set @s %s 6" % (TAG, LIFE),
                            "execute as @e[tag=%s,distance=..64] run scoreboard players set @s %s %d" % (TAG, KIND, FX.ids["fade"])] +
                           FX.glyph("burst", 5, ui.WHITE, pos="~ ~1.2 ~", kind="burst") +
                           ["particle minecraft:end_rod ~ ~1 ~ 0.4 0.8 0.4 0.08 24",
                            "playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..48] ~ ~ ~ 1 0.6"]))
    w("generic/retreat", lit(FX.glyph("smoke", 3, ui.WHITE, pos="~ ~1 ~", kind="msmoke") +
                             ["particle minecraft:large_smoke ~ ~1 ~ 0.6 1 0.6 0.03 32",
                              "playsound minecraft:entity.illusioner.mirror_move hostile @a[distance=..32] ~ ~ ~ 1 0.7"]))
    w("generic/item_use", lit(FX.glyph("burst", 2.4, ui.HOLY_LIGHT, pos="^ ^1.2 ^1.2", kind="burst") +
                              ["playsound minecraft:block.respawn_anchor.charge player @a[distance=..16] ~ ~ ~ 0.8 0.8"]))
    w("generic/altar_step", lit(FX.glyph("spark", 1.4, ui.HOLY_LIGHT, pos="~ ~1.5 ~", kind="spark") +
                                ["playsound minecraft:item.firecharge.use hostile @a[distance=..32] ~ ~ ~ 0.8 0.8"]))
    # 状态提示：异端值档位、圣座空缺开始与结束
    heresy = {1: ("被注意", ui.BROADCAST_BODY, "你的名字被记进了教廷的簿子。"),
              2: ("被追查", ui.BROADCAST_HOLY, "教廷开始派人找你。"),
              3: ("被通缉", ui.BROADCAST_WARN, "异端。见者可诛。")}
    st = ["# 状态提示（as 宿主）：%s.state = heresy（lv 1–3）/ vacancy / vacancy_end" % ST,
          "execute store result score #lv %s run data get %s.lv" % (LIFE, ST)]
    for lv, (word, col, body) in heresy.items():
        st.append('execute if data %s{state:"heresy"} if score #lv %s matches %d run return run tellraw @s %s'
                  % (ST, LIFE, lv, J([seg("〖异端〗", col, True), seg(" " + ui.fraktur("Haereticus"), ui.BROADCAST_GLOSS),
                                      seg(ui.GAP), seg(word, ui.BROADCAST_NAME, True), seg("  " + body)])))
    st += ['execute if data %s{state:"vacancy"} run return run tellraw @a %s'
           % (ST, J([seg("〖圣座空缺〗", ui.BROADCAST_HOLY, True), seg(" " + ui.fraktur("Sede Vacante"), ui.BROADCAST_GLOSS),
                     seg(ui.GAP + "教皇倒下了。圣城大教堂里，有人坐上了那把椅子。")])),
           'execute if data %s{state:"vacancy"} run return run playsound minecraft:block.bell.resonate master @a ~ ~ ~ 0.6 0.5' % ST,
           'execute if data %s{state:"vacancy_end"} run return run tellraw @a %s'
           % (ST, J([seg("〖圣座空缺〗", ui.BROADCAST_HOLY, True), seg(ui.GAP + "篡夺者倒下，椅子又空了。")]))]
    w("generic/state", st)


def announce_fn(k, extra=()):
    b = BOSS[k]
    return lit(title(k) + [broadcast(k, b["sub"]), "playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4"] + list(extra))


def retreat_fn(k, extra=()):
    return [broadcast(k, BOSS[k]["retreat"], gloss=False, to="@a[distance=..48]")] + list(extra) + ["function %s/generic/retreat" % P]


# ============================================================================ 扫罗：只有声音、雾和剑
def saul():
    k, c = "saul", BOSS["saul"]["col"]
    w("saul/omen_start", lit([actionbar("……斯塔福德？是你吗？"),
                              "playsound minecraft:entity.player.attack.sweep hostile @s ^ ^ ^-24 0.4 0.6"]))
    # 每秒一次：破风声从随机方向传来，越来越近；第 3 档开始雾里出现一道剑光
    w("saul/omen_tick", ["execute store result storage rpg:bossgen_fx m.yaw int 1 run random value 0..359",
                         "scoreboard players set #d %s 24" % LIFE] +
      [
          "execute if score #ph %s matches 1 run scoreboard players set #d %s 16" % (LIFE, LIFE),
          "execute if score #ph %s matches 2 run scoreboard players set #d %s 10" % (LIFE, LIFE),
          "execute if score #ph %s matches 3.. run scoreboard players set #d %s 6" % (LIFE, LIFE),
          "execute store result storage rpg:bossgen_fx m.d int 1 run scoreboard players get #d %s" % LIFE,
          "function %s/saul/whoosh with %s" % (P, M),
          "particle minecraft:%s ~ ~0.3 ~ 6 0.2 6 0 12"
          % ui.dust_transition(ui.BROADCAST_NAME, ui.MUTED, 2.2)])
    w("saul/whoosh", ["$execute rotated $(yaw) 0 positioned ^ ^1.2 ^$(d) run function %s/saul/cut" % P])
    w("saul/cut", lit(["playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 0.9 1.5",
                       "particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1"] +
                      ["execute if score #ph %s matches 3.. run %s" % (LIFE, x) for x in FX.slash("~ ~ ~", c, size=2.6)[:1]] +
                      ["execute if score #ph %s matches 3.. run %s" % (LIFE, x) for x in FX.born(kind="slashfx")]))
    w("saul/announce", announce_fn(k, ["playsound minecraft:item.armor.equip_iron hostile @a[distance=..32] ~ ~ ~ 1 0.6"]))
    w("saul/retreat", retreat_fn(k, ["playsound minecraft:item.armor.equip_chain hostile @a[distance=..32] ~ ~ ~ 1 0.7"]))


# ============================================================================ 雅克：一圈火刑柱由远到近燃起
def jacques():
    k = "jacques"
    pts = ring_points(10, 7, 90)
    w("jacques/omen_start", lit([actionbar("号角。是圣殿骑士团的号角。"),
                                 "playsound minecraft:item.goat_horn.sound.1 hostile @a[distance=..64] ~ ~ ~ 2 0.7"]))
    tick = ["# 第 1–7 秒每秒立起一根火刑柱；之后每秒柱顶添火"]
    for i, (x, z) in enumerate(pts):
        tick.append("execute if score #s %s matches %d positioned ~%s ~ ~%s run function %s/jacques/stake" % (LIFE, i + 1, x, z, P))
    tick += ["execute if score #s %s matches 8.. run particle minecraft:flame ~ ~3 ~ 9 0.4 9 0.01 24" % LIFE,
             "execute if score #s %s matches 8.. run playsound minecraft:block.fire.ambient hostile @a[distance=..24] ~ ~ ~ 0.8 0.8" % LIFE]
    w("jacques/omen_tick", tick)
    # 和雅克战里的火刑柱同一件：篡夺者的 pillar 染成炭色，从地下升起；柱顶是米迦勒的圣火
    w("jacques/stake", lit([FX.disp("pillar", pos="~ ~ ~", scale=(8, 7.4, 8), color=0x3A2A20, trans=(0, -2.4, 0))] +
                           FX.born(kind="stake") +
                           FX.glyph("fire", 2.2, ui.WHITE, pos="~ ~5.6 ~", kind="mfire", billboard="vertical") +
                           ["particle minecraft:large_smoke ~ ~0.2 ~ 0.4 0.1 0.4 0.02 8",
                            "playsound minecraft:block.wood.place hostile @a[distance=..32] ~ ~ ~ 1 0.5",
                            "playsound minecraft:item.firecharge.use hostile @a[distance=..32] ~ ~ ~ 0.7 0.6"]))
    w("jacques/announce", announce_fn(k, ["playsound minecraft:item.goat_horn.sound.1 hostile @a[distance=..64] ~ ~ ~ 2 0.5"] +
                                      FX.decal("glow", 22, 0x5A1206, pos="~ ~0.04 ~", kind="wave")))
    w("jacques/retreat", retreat_fn(k, ["particle minecraft:flame ~ ~1 ~ 0.5 1 0.5 0.02 24"]))


# ============================================================================ 教皇：钟楼七响，脚下圣印渐大
def pope():
    k = "pope"
    tick = ["# 每 4 秒一响，最多七响；每响一圈金色波纹。脚下圣印随强度档变大",
            "scoreboard players set #k %s 4" % LIFE,
            "scoreboard players operation #m %s = #s %s" % (LIFE, LIFE),
            "scoreboard players operation #m %s %%= #k %s" % (LIFE, LIFE),
            "execute if score #m %s matches 0 if score #s %s matches 4..28 run function %s/pope/toll" % (LIFE, LIFE, P),
            "execute if score #ph %s matches 1.. run function %s/pope/seal" % (LIFE, P)]
    w("pope/omen_tick", tick)
    w("pope/omen_start", lit([actionbar("钟声。大教堂的钟在响。"),
                              "playsound minecraft:block.bell.use hostile @a[distance=..64] ~ ~ ~ 2 0.5"] +
                             FX.decal("hexagram", 6, 0xFFD85A, pos="~ ~0.05 ~", kind="spin", life=LONG, tags=("rpg.bg.seal",))))
    w("pope/toll", lit(["playsound minecraft:block.bell.use hostile @a[distance=..96] ~ ~ ~ 3 0.5",
                        "playsound minecraft:block.bell.resonate hostile @a[distance=..48] ~ ~ ~ 1 0.6"] +
                       FX.decal("ring", 2, 0xFFD85A, pos="~ ~0.06 ~", kind="wavel")))
    w("pope/seal", ["execute as @e[tag=rpg.bg.seal,distance=..2] run "
                    "data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[10f,1f,10f]}}",
                    "particle minecraft:end_rod ~ ~0.3 ~ 5 0.1 5 0.01 12"])
    via_item = J([seg("〖教廷〗", ui.BROADCAST_HOLY, True), seg(" " + ui.fraktur("Anathema"), ui.BROADCAST_GLOSS),
                  seg(ui.GAP + "异端宣告：此人当受审判。")])
    via_ritual = J([seg("〖教廷〗", ui.BROADCAST_HOLY, True), seg(" " + ui.fraktur("Audientia"), ui.BROADCAST_GLOSS),
                    seg(ui.GAP + "七柱已结案。圣座接见你。")])
    w("pope/announce", lit(title(k, to="@a") +
                           ['execute if data %s{via:"item"} run tellraw @a %s' % (ST, via_item),
                            'execute unless data %s{via:"item"} run tellraw @a %s' % (ST, via_ritual),
                            "playsound minecraft:block.bell.use hostile @a[distance=..96] ~ ~ ~ 3 0.4"] +
                           FX.ray("~ ~ ~", ui.HOLY, long=True) + FX.decal("sigil", 12, 0xFFD85A, pos="~ ~0.07 ~", kind="wave")))
    w("pope/retreat", retreat_fn(k))


# ============================================================================ 篡夺者：雕像转头，七十二柱法阵亮起
def usurper():
    k, c = "usurper", 0x62D9E8
    w("usurper/omen_start", lit(["# 用户提供的大教堂里，雕像打 rpg.bg.statue 标签（展示实体或盔甲架）：一齐转头看向宿主",
                                 "execute as @e[tag=rpg.bg.statue,distance=..48] at @s facing entity @p[distance=..48] feet run tp @s ~ ~ ~ ~ 0",
                                 actionbar("所有的雕像都在看你。"),
                                 "playsound minecraft:block.stone.place hostile @a[distance=..48] ~ ~ ~ 1 0.5"] +
                                FX.decal("hexagram", 16, c, pos="~ ~0.05 ~", kind="spinr", life=LONG) +
                                FX.decal("ring", 20, 0xE8F4FF, pos="~ ~0.06 ~", kind="spin", life=LONG)))
    tick = ["# 每秒在半径 9 的圈上多亮一枚符文（72 柱法阵）"]
    for i, (x, z) in enumerate(ring_points(9, 18)):
        tick.append("execute if score #s %s matches %d positioned ~%s ~0.6 ~%s run function %s/usurper/rune" % (LIFE, i + 1, x, z, P))
    tick.append("execute if score #ph %s matches 2.. run particle minecraft:end_rod ~ ~0.5 ~ 8 0.1 8 0 10" % LIFE)
    w("usurper/omen_tick", tick)
    w("usurper/rune", lit(FX.glyph("rune", 1.2, ui.CYAN, pos="~ ~ ~", kind="rune", billboard="vertical") +
                          ["playsound minecraft:block.amethyst_block.chime hostile @a[distance=..24] ~ ~ ~ 1 0.6"]))
    w("usurper/announce", announce_fn(k, FX.ray("~ ~ ~", ui.CYAN, long=True)))
    w("usurper/retreat", retreat_fn(k))


# ============================================================================ 米迦勒：天上一颗星越来越亮，然后展开六翼
def michael():
    k = "michael"
    w("michael/omen_start", lit([actionbar("天上有一颗星在变亮。"),
                                 "playsound minecraft:block.beacon.ambient hostile @s ~ ~ ~ 1 1.6"] +
                                FX.glyph("star", 6, ui.WHITE, pos="~ ~36 ~", view=8, life=LONG, tags=("rpg.bg.star",))))
    tick = ["# 星按强度档长大；第 2 档起光柱落地，第 3 档羽毛飘下"]
    for ph, size in ((0, 6), (1, 12), (2, 20), (3, 30)):
        k_ = FX.gscale("star", size)
        tick.append("execute if score #ph %s matches %d as @e[tag=rpg.bg.star,distance=..48] run data merge entity @s "
                    "{start_interpolation:0,interpolation_duration:20,transformation:{scale:[%gf,%gf,%gf]}}" % (LIFE, ph, k_, k_, k_))
    tick += ["execute if score #ph %s matches 2.. run particle minecraft:end_rod ~ ~18 ~ 0.4 14 0.4 0 20" % LIFE,
             "execute if score #ph %s matches 3.. run particle minecraft:white_ash ~ ~8 ~ 8 4 8 0 40" % LIFE,
             "execute if score #ph %s matches 3.. run playsound minecraft:block.beacon.ambient hostile @a[distance=..48] ~ ~ ~ 0.6 1.8" % LIFE]
    w("michael/omen_tick", tick)
    w("michael/announce", announce_fn(k,
        FX.glyph("wings", 24, ui.WHITE, pos="~ ~22 ~", kind="mwings", view=8) +
        FX.glyph("flash", 14, ui.WHITE, pos="~ ~22 ~", kind="mflash", view=8) +
        FX.glyph("halo", 8, ui.WHITE, pos="~ ~30 ~", kind="mhalo", view=8) +
        ["playsound minecraft:item.trident.thunder hostile @a[distance=..96] ~ ~ ~ 1.5 1.4"]))
    w("michael/retreat", retreat_fn(k, ["particle minecraft:end_rod ~ ~2 ~ 0.3 6 0.3 0.06 40",
                                        "playsound minecraft:item.elytra.flying hostile @a[distance=..32] ~ ~ ~ 0.8 1.4"]))


# ============================================================================ 路西法（终）：地裂、七根余烬柱、七道烟影冲进火山口
def lucifer():
    k = "lucifer"
    red = 0xC04A3C
    w("lucifer/omen_start", lit([actionbar("脚下的地在发烫。"), "playsound minecraft:entity.warden.emerge hostile @a[distance=..64] ~ ~ ~ 1 0.5"] +
                                FX.decal("glow", 18, red, pos="~ ~0.04 ~", life=LONG)))
    tick = ["# 第 0 档：每秒一道地裂；第 2 档起每秒立起一根余烬柱（七柱色）；第 3 档七道烟影从四方冲进来",
            "execute store result storage rpg:bossgen_fx m.yaw int 1 run random value 0..359",
            "execute store result storage rpg:bossgen_fx m.d int 1 run random value 3..13",
            "function %s/lucifer/crack with %s" % (P, M)]
    pts = ring_points(14, 7, 90)
    # 第几根柱 = 过了半程之后的秒数（只读 t / len，不往逻辑那边的 storage 写东西）
    tick += ["scoreboard players operation #i %s = #len %s" % (LIFE, LIFE), "scoreboard players set #2 %s 2" % LIFE,
             "scoreboard players operation #i %s /= #2 %s" % (LIFE, LIFE),
             "scoreboard players operation #i %s -= #t %s" % (LIFE, LIFE), "scoreboard players set #m1 %s -1" % LIFE,
             "scoreboard players operation #i %s *= #m1 %s" % (LIFE, LIFE),
             "scoreboard players operation #i %s /= #20 %s" % (LIFE, LIFE)]
    for i, (x, z) in enumerate(pts):
        tick.append("execute if score #i %s matches %d positioned ~%s ~ ~%s run function %s/lucifer/pillar%d" % (LIFE, i, x, z, P, i + 1))
    # 七道烟影：粒子方向只能用世界坐标，所以每道单独算好起点和朝向
    for i in range(7):
        a = math.radians(i * 360.0 / 7)
        cx, cz = math.cos(a), math.sin(a)
        tick.append("execute if score #ph %s matches 3.. run particle minecraft:large_smoke ~%.2f ~1 ~%.2f %.3f 0 %.3f 0.9 0"
                    % (LIFE, 16 * cx, 16 * cz, -cx, -cz))
    tick.append("execute if score #ph %s matches 3.. run playsound minecraft:entity.wither.ambient hostile @a[distance=..48] ~ ~ ~ 0.5 0.5" % LIFE)
    w("lucifer/omen_tick", tick)
    w("lucifer/crack", ["$execute rotated $(yaw) 0 positioned ^ ^ ^$(d) run function %s/lucifer/crack1" % P])
    w("lucifer/crack1", lit(FX.decal("cracks", 5, red, pos="~ ~0.05 ~", life=LONG) +
                            ["particle minecraft:lava ~ ~0.2 ~ 0.6 0 0.6 0 3",
                             "playsound minecraft:block.basalt.break hostile @a[distance=..32] ~ ~ ~ 1 0.5"]))
    for p in ui.PILLARS:
        n = p["n"]
        w("lucifer/pillar%d" % n, lit([FX.disp("pillar", pos="~ ~ ~", scale=(8, 9, 8), color=int(p["lit"].lstrip("#"), 16), trans=(0, -2.4, 0))] +
                                      FX.born(kind="stake") +
                                      ["particle minecraft:%s ~ ~2 ~ 0.4 1.4 0.4 0 24"
                                       % ui.dust_transition(p["lit"], p["deep"], 2.2),
                                       "playsound minecraft:block.respawn_anchor.charge hostile @a[distance=..32] ~ ~ ~ 1 0.5"]))
    w("lucifer/announce", lit(title(k, to="@a") +
                              ["tellraw @a %s" % J([seg("〖撒旦出坑〗", ui.BROADCAST_WARN, True), seg(" " + ui.fraktur("Ex Abysso"), ui.BROADCAST_GLOSS),
                                                    seg(ui.GAP + "无底坑打开了。七宗罪的王座重新点燃。")]),
                               "playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 2 0.5"] +
                              FX.decal("glow", 30, red, pos="~ ~0.06 ~", kind="wavel")))
    w("lucifer/retreat", retreat_fn(k, ["particle minecraft:lava ~ ~0.5 ~ 1 0.2 1 0 16"]))


# ============================================================================ 七罪领主：王座上的柱逐根点燃
def lords():
    for k, p in LORDS.items():
        lit_c, deep = p["lit"], p["deep"]
        dust = "minecraft:" + ui.dust_transition(lit_c, deep, 1.6)
        w(k + "/omen_start", lit([actionbar("%s的王座在呼吸。" % p["who"], lit_c),
                                  "playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..48] ~ ~ ~ 0.8 0.5"]))
        w(k + "/omen_tick", ["particle %s ~ ~0.4 ~ 4 0.2 4 0 16" % dust,
                             "particle minecraft:%s ~ ~1 ~ 3 1 3 0.01 6" % p["mote"],
                             "execute if score #ph %s matches 2.. run %s" % (LIFE, heartbeat())])
        w(k + "/altar_step", lit(["# 第 n 根柱（at 柱顶）点燃：柱色火光 + 光环"] +
                                 FX.glyph("spark", 1.6, lit_c, pos="~ ~0.5 ~", kind="sparkloop") +
                                 FX.decal("glow", 4, int(lit_c.lstrip("#"), 16), pos="~ ~0.05 ~", life=LONG) +
                                 ["particle %s ~ ~0.6 ~ 0.3 0.6 0.3 0 24" % dust,
                                  "particle minecraft:soul_fire_flame ~ ~0.4 ~ 0.2 0.3 0.2 0.01 8",
                                  "playsound minecraft:item.firecharge.use hostile @a[distance=..32] ~ ~ ~ 1 0.6"]))
        w(k + "/announce", announce_fn(k, ["particle %s ~ ~1 ~ 1 2 1 0 64" % dust]))
        w(k + "/retreat", retreat_fn(k))


# ============================================================================ 圣卫追猎
def hunt():
    k = "hunt"
    w("hunt/omen_start", lit([actionbar("远处有钟声，三下。", ui.BROADCAST_HOLY)] +
                             ["playsound minecraft:block.bell.use hostile @s ^ ^ ^-40 1.5 0.6"]))
    w("hunt/omen_tick", ["execute if score #s %s matches 1..2 run playsound minecraft:block.bell.use hostile @s ^ ^ ^-40 1.5 0.6" % LIFE,
                         "execute if score #ph %s matches 3.. run particle minecraft:end_rod ~ ~0.2 ~ 2 0 2 0 8" % LIFE])
    w("hunt/spawn", lit(FX.ray("~ ~ ~", ui.HOLY) + FX.decal("sigil", 6, 0xFFD85A, pos="~ ~0.05 ~", kind="wave") +
                        ["playsound minecraft:item.trident.return hostile @a[distance=..48] ~ ~ ~ 1 0.7", "function %s/generic/spawn" % P]))
    w("hunt/announce", lit([broadcast(k, BOSS[k]["sub"]), "title @s actionbar %s" % J([seg("圣卫追猎", ui.BROADCAST_HOLY, True)])]))
    w("hunt/retreat", retreat_fn(k))


# ============================================================================ 运行与调试
def runtime():
    w("load", ["scoreboard objectives add %s dummy" % LIFE, "scoreboard objectives add %s dummy" % KIND])
    hook_tag(DP, "load", P + "/load", False)
    w("tick", ["execute if score #on %s matches 1.. run function %s/run" % (LIFE, P)])
    w("run", ["execute as @e[tag=%s] at @s run function %s/fx/tick" % (TAG, P),
              "execute unless entity @e[tag=%s,limit=1] run scoreboard players set #on %s 0" % (TAG, LIFE)])
    hook_tag(DP, "tick", P + "/tick", True)
    FX.build()
    # 调试：脚下把一段流程压缩成 12 秒（征兆 len=200 刻，每秒一拍 → 宣告 → 登场），不召唤 BOSS
    for k in BOSS:
        w("debug/" + k, ["# 预览 %s 的画面（as 玩家）：不召唤 BOSS" % k,
                         'data modify %s set value {boss:"%s",via:"item",t:0,len:200,n:0}' % (ST, k),
                         "kill @e[type=minecraft:marker,tag=rpg.bg.dbg]",
                         "execute at @s run summon minecraft:marker ^ ^ ^8 {Tags:[\"rpg.bg.dbg\"]}",
                         "scoreboard players set #dbg %s 0" % LIFE, "tag @a remove rpg.bg.viewer", "tag @s add rpg.bg.viewer",
                         "execute at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/omen_start",
                         "schedule function %s/debug/step 20t" % P])
    w("debug/step", ["scoreboard players add #dbg %s 1" % LIFE,
                     "execute store result %s.t int 20 run scoreboard players get #dbg %s" % (ST, LIFE),
                     "execute store result %s.n int 1 run scoreboard players get #dbg %s" % (ST, LIFE),
                     "execute if score #dbg %s matches ..9 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/omen_tick" % LIFE,
                     "execute if score #dbg %s matches 1..7 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] positioned ~ ~ ~4 run function #rpg:bossgen_fx/altar_step" % LIFE,
                     "execute if score #dbg %s matches 10 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/announce" % LIFE,
                     "execute if score #dbg %s matches 11 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/spawn" % LIFE,
                     "execute if score #dbg %s matches 13 as @a[tag=rpg.bg.viewer,limit=1] at @e[tag=rpg.bg.dbg,limit=1] run function #rpg:bossgen_fx/retreat" % LIFE,
                     "execute if score #dbg %s matches ..12 run schedule function %s/debug/step 20t" % (LIFE, P),
                     "execute if score #dbg %s matches 13.. run kill @e[tag=rpg.bg.dbg]" % LIFE,
                     "execute if score #dbg %s matches 13.. run tag @a remove rpg.bg.viewer" % LIFE])
    w("debug/clear", ["kill @e[tag=%s]" % TAG, "kill @e[type=minecraft:marker,tag=rpg.bg.dbg]", "schedule clear %s/debug/step" % P, "scoreboard players set #on %s 0" % LIFE])


# ============================================================================ 物品图标（GPT 绘制，_tools/bossgen_ref/art）
# 物品本身（custom_data id、名称、机制）由 Antigravity 定；这里只交 item_model：rpg:bossgen/<键>
ICONS = ["summons", "crusade_medal", "thousand_shard", "seven_case", "solomon_ring", "seraph_bone"] +         ["remains_%d" % n for n in range(1, 8)] + ["ember_%d" % n for n in range(1, 8)]


def wj_abs(path, doc):
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


def icons():
    import shutil
    src = os.path.join(HERE, "bossgen_ref", "art")
    n = 0
    for key in ICONS:
        png = os.path.join(src, key + ".png")
        if not os.path.isfile(png):
            print("bossgen_fx: [warn] 缺图标 %s（先用原版物品占位）" % key)
            continue
        dst = os.path.join(RP, "assets", "rpg", "textures", "item", "bossgen", key + ".png")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(png, dst)
        for rel, doc in ((("models", "bossgen", key + ".json"), {"parent": "minecraft:item/generated", "textures": {"layer0": "rpg:item/bossgen/" + key}}),
                         (("items", "bossgen", key + ".json"), {"model": {"type": "minecraft:model", "model": "rpg:bossgen/" + key}})):
            path = os.path.join(RP, "assets", "rpg", *rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            wj_abs(path, doc)
        n += 1
    return n


# Antigravity 的物品（add_bossgen.py 写的 rpg:bossgen 掉落表）→ GPT 画的图标
ITEM_ICON = {"crusader_medal": "crusade_medal", "summons": "summons", "seven_pillars_dossier": "seven_case",
             "solomon_ring_shard": "solomon_ring", "thousand_blades_shard": "thousand_shard", "seraph_quill": "seraph_bone"}


def wire_items():
    """给 rpg:bossgen/** 掉落表里的物品补上 minecraft:item_model（按 custom_data 的 rpg_bg_id / 罪仆遗骸 / 七罪余烬）。"""
    import glob
    slug = {p["slug"]: p["n"] for p in ui.PILLARS}
    root = os.path.join(DP, "data", "rpg", "loot_table", "bossgen")
    n = 0
    for path in sorted(glob.glob(os.path.join(root, "**", "*.json"), recursive=True)):
        with io.open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        rel = os.path.relpath(path, root).replace(os.sep, "/")[:-5]
        changed = False
        for pool in doc.get("pools", []):
            for ent in pool.get("entries", []):
                for f in ent.get("functions", []):
                    comps = f.get("components") if f.get("function") == "minecraft:set_components" else None
                    if not comps or "minecraft:custom_data" not in comps:
                        continue
                    cd = comps["minecraft:custom_data"]
                    key = ITEM_ICON.get(cd.get("rpg_bg_id", "")) if isinstance(cd, dict) else None
                    kind, _, sl = rel.partition("/")
                    if key is None and kind in ("remains", "ember") and sl in slug:
                        key = "%s_%d" % (kind, slug[sl])
                    if key and comps.get("minecraft:item_model") != "rpg:bossgen/" + key:
                        comps["minecraft:item_model"] = "rpg:bossgen/" + key
                        changed = True
                        n += 1
        if changed:
            wj_abs(path, doc)
    return n


def main():
    if ICONS_ONLY:
        k = icons() if RP else 0
        print("bossgen_fx (icons only): %d icons installed, %d bossgen items wired" % (k, wire_items()))
        return
    generic()
    saul()
    jacques()
    pope()
    usurper()
    michael()
    lucifer()
    lords()
    hunt()
    dispatch()
    runtime()
    n = icons() if RP else 0
    w = wire_items()
    print("bossgen_fx: %d functions, %d events, %d bosses, %d icons, %d items wired" % (COUNT[0], len(EVENTS), len(BOSS), n, w))


if __name__ == "__main__":
    main()
