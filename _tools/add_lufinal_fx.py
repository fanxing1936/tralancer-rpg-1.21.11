# -*- coding: utf-8 -*-
"""路西法终战（四阶段）的前端：把 add_lufinal_hooks.py 的空壳换成真正的画面。

    python add_lufinal_fx.py ../rpg ../resourcepack

分工（docs/LUFINAL-AGY-TASKS.md）：逻辑归 Antigravity（rpg:lucifer_boss/*，lucifer_final_*.py），它在要被看见的
地方调用 rpg:lufinal/*；这里只管看得见、听得见的：特效、七柱环、罪果、金苹果、字幕与配音、三四阶段血条横幅、
米迦勒虚影。四段过场在 lufinal_cut.py（本脚本调用它）。

素材：GPT 画的终战贴图（add_lufinal_fx_art.py → 字形 rpg:lufinal_fx 与物品 rpg:lufinal_fx/*）；通用的爆闪、
冲击环、星芒、光束沿用篡夺者那套可染色贴图（boss_fx）。特效实体一律带 rpg.luf.fx 与寿命 rpg_luf_life，
到点自己消失；清场 rpg:lufinal/clear_all。

必须排在 add_lufinal_hooks.py 之前（空壳只补缺的）。
"""
import io
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import add_lufinal_fx_art as LART  # noqa: E402
import boss_fx  # noqa: E402
import lufinal_text as TXT  # noqa: E402
import overworld_world as OW  # noqa: E402
import rpg_ui_style as ui  # noqa: E402
from display_mob import hook_tag  # noqa: E402

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
RP = sys.argv[2] if len(sys.argv) > 2 else "../resourcepack"
FUNC = os.path.join(DP, "data", "rpg", "function", "lufinal")
P = "rpg:lufinal"
O = "rpg_lufinal"
LIFE, KIND = "rpg_luf_life", "rpg_luf_kd"
TAG = "rpg.luf.fx"
FY = OW.AB_FLOOR_Y                      # 坑底站立高度
CENTER = "@e[type=minecraft:marker,tag=rpg.lub.center,limit=1]"
BOSS = "type=minecraft:vindicator,tag=rpg.lub"
PLAYERS = "@a[distance=..160,gamemode=!spectator]"
COUNT = [0]

# ---- 颜色：沿用包里的柱色与圣光，三、四阶段用脚本书定的撒旦红、侵染紫
LORD = {p["n"]: p for p in ui.PILLARS}
GREEN, GREEN_D = LORD[1]["lit"], ui.pillar_mid(1)
RED, RED_D = "#B8322A", "#7B241C"
RED_TXT = "#DC4A3E"            # 写字用：脚本书的 #B8322A 在聊天底上只有 3.4:1，换最近的合规色
VIOLET, VIOLET_D, GOO = "#A98BFF", "#5B2C6F", "#E070FF"
GOLD = ui.HOLY
STAGE_COL = {1: GREEN, 2: GREEN, 3: RED, 4: VIOLET}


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


def ci(c):
    return int(c.lstrip("#"), 16)


def dust(c, size=1.4):
    r, g, b = (int(c.lstrip("#")[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return "minecraft:dust{color:[%.2f,%.2f,%.2f],scale:%g}" % (r, g, b, size)


def mac(lines):
    """宏函数里：含 $(…) 的行加 $，其余原样（没有变量的 $ 行是错的）。"""
    return [("$" + ln) if "$(" in ln and not ln.startswith("$") else ln for ln in lines]


def staged(make):
    """make(colour) -> lines；按当前阶段（#stage rpg_lub）选一种颜色。"""
    out = []
    for lo, hi, c in ((1, 2, GREEN), (3, 3, RED), (4, 4, VIOLET)):
        for ln in make(c):
            out.append("execute if score #stage rpg_lub matches %d..%d run %s" % (lo, hi, ln.lstrip("$")))
    out += ["execute unless score #stage rpg_lub matches 1..4 run " + ln.lstrip("$") for ln in make(GREEN)]
    return mac(out)


# ============================================================================ 特效工具
KINDS = {
    # 飞行体：每刻沿自己的朝向前进（召唤后朝目标转过去）
    "dart": dict(extra=["tp @s ^ ^ ^0.9"]),
    "dart_fast": dict(extra=["tp @s ^ ^ ^1.6"]),
    "drop": dict(life=12, steps=[(11, 10, "translation:[0f,0f,0f]")]),
    "grow": dict(life=400, steps=[(399, 8, "scale:[1f,1f,1f]")]),
    "fade8": dict(life=10, steps=[(9, 8, "scale:[0.01f,0.01f,0.01f]")]),
    "pulse": dict(life=40, steps=[(39, 10, "scale:[1.25f,1.25f,1.25f]"), (29, 10, "scale:[1f,1f,1f]"),
                                  (19, 10, "scale:[1.25f,1.25f,1.25f]"), (9, 9, "scale:[0.01f,0.01f,0.01f]")]),
    "throne": dict(life=130, steps=[(129, 24, "translation:[0f,0f,0f]"), (8, 8, "scale:[0.01f,0.01f,0.01f]")]),
    "ripple": dict(life=24, steps=[(23, 22, "scale:[14f,1f,14f]")]),
    "ripple2": dict(life=30, steps=[(29, 28, "scale:[22f,1f,22f]")]),
    "spinslow": dict(extra=["tp @s ~ ~ ~ ~1.5 ~"]),
    "rise8": dict(life=16, steps=[(15, 14, "translation:[0f,6f,0f]"), (5, 5, "scale:[0.01f,0.01f,0.01f]")]),
}
FX = boss_fx.Fx(fn=P, tag=TAG, life=LIFE, kind=KIND, writer=w, kinds=KINDS, arts=[(LART, LART.FONT)])


def lit(lines):
    return ["scoreboard players set #on %s 1" % LIFE] + list(lines)


def item(name, pos, scale, colour=0xFFFFFF, kind=None, life=None, tags=(), billboard=None, trans=(0, 0, 0), yaw=None,
         lrot=None, view=4, tp=1):
    model = name if ":" in name else "rpg:lufinal_fx/" + name
    return [FX.disp(model, pos=pos, scale=scale, color=colour if isinstance(colour, int) else ci(colour), tags=tags,
                    billboard=billboard, trans=trans, yaw=yaw, lrot=lrot, view=view, tp=tp)] + FX.born(life, kind)


def glyph(name, blocks, colour, pos="~ ~ ~", **kw):
    kw.setdefault("view", 4)
    return FX.glyph(name, blocks, colour, pos=pos, **kw)


def decal(name, size, colour, pos="~ ~0.06 ~", kind=None, life=None, tags=(), yaw=None):
    return item(name, pos, (size, 1, size), colour, kind=kind, life=life, tags=tags, yaw=yaw)


def ring(size, colour, pos="~ ~0.08 ~", life=24, kind="ripple"):
    """一圈向外扩的冲击环（篡夺者的 ring 贴图，染色）。"""
    return decal("rpg:usurper_fx/ring", size, colour, pos=pos, kind=kind, life=life)


def shock(size, colour, pos="~ ~0.08 ~"):
    return decal("rpg:usurper_fx/shock_0", size, colour, pos=pos, kind="shock")


def burst(size, colour, pos="~ ~1 ~"):
    return glyph("burst", size, colour, pos=pos, kind="burst")


def floor_at(x="$(x)", z="$(z)", dy=0.06):
    return "%s %g %s" % (x, FY + dy, z)


def snd(event, vol=1.0, pitch=1.0, where=PLAYERS):
    return "playsound %s hostile %s ~ ~ ~ %g %g" % (event, where, vol, pitch)


def dart(name, blocks, colour, life, speed="dart"):
    """在执行位置放一个朝向目标飞的发光体（调用前用 facing 定朝向，见 aim）。"""
    return glyph(name, blocks, colour, kind=speed, life=life, tags=("rpg.luf.dartnew",), born_now=True)


def aim(target):
    """把刚放出的飞行体转向 target（"x y z"）。"""
    return ["execute as @e[tag=rpg.luf.dartnew] at @s run tp @s ~ ~ ~ facing %s" % target,
            "tag @e[tag=rpg.luf.dartnew] remove rpg.luf.dartnew"]


# ============================================================================ 七柱环
# 以坑心为圆心、半径 18 等距七根；傲慢（1 号，路西法自己）在正北，其余按柱号顺时针。
PILLAR_R = 18
PILLAR_H = 7.0


def pillar_pos(n):
    a = math.radians((n - 1) * 360.0 / 7)
    return round(PILLAR_R * math.sin(a), 2), round(-PILLAR_R * math.cos(a), 2)


SIGIL = {1: "sigil_pride", 2: "sigil_envy", 3: "sigil_sloth", 4: "sigil_gluttony", 5: "sigil_wrath", 6: "sigil_lust", 7: "sigil_greed"}
DUETS = {(2, 5): "sigil_duet_envy_wrath", (3, 4): "sigil_duet_sloth_gluttony", (6, 7): "sigil_duet_lust_greed"}
DIM = "#5E5A66"


def pillars():
    raise_ = ["# 七柱环立起（at 坑心）。柱身是黑石柱，柱顶罪印平时是暗灰，借权时亮成领主色。由 add_lufinal_fx.py 生成。",
              "function %s/pillars/remove" % P]
    for n in range(1, 8):
        x, z = pillar_pos(n)
        pos = "~%g ~ ~%g" % (x, z)
        t = '"rpg.luf.pil","rpg.luf.pil%d"' % n
        raise_ += [
            'summon minecraft:block_display %s {Tags:[%s,"rpg.luf.pilcol"],block_state:{Name:"minecraft:polished_blackstone_bricks"},'
            'teleport_duration:2,interpolation_duration:20,view_range:4f,transformation:{translation:[-0.6f,0f,-0.6f],'
            'left_rotation:[0f,0f,0f,1f],scale:[1.2f,0.01f,1.2f],right_rotation:[0f,0f,0f,1f]}}' % (pos, t),
            'summon minecraft:block_display %s {Tags:[%s,"rpg.luf.pilcap"],block_state:{Name:"minecraft:chiseled_polished_blackstone"},'
            'view_range:4f,interpolation_duration:20,transformation:{translation:[-0.8f,0f,-0.8f],left_rotation:[0f,0f,0f,1f],'
            'scale:[1.6f,0.01f,1.6f],right_rotation:[0f,0f,0f,1f]}}' % (pos, t),
            # 柱顶罪印：字形，暗灰；点亮时换领主色
            FX.glyph(SIGIL[n], 1.8, DIM if n != 1 else GREEN, pos="~%g ~%g ~%g" % (x, PILLAR_H + 1.6, z),
                     tags=("rpg.luf.pil", "rpg.luf.pil%d" % n, "rpg.luf.sigil"), born_now=False, view=6)[0],
        ]
    raise_ += FX.born(10 ** 8) + [
        "# 柱身从地里长出来（20 刻）",
        "schedule function %s/pillars/grow 2t" % P,
    ]
    w("pillars/raise", raise_)
    w("pillars/grow", [
        "execute as @e[type=minecraft:block_display,tag=rpg.luf.pilcol] run data merge entity @s {start_interpolation:0,"
        "interpolation_duration:20,transformation:{scale:[1.2f,%gf,1.2f]}}" % PILLAR_H,
        "execute as @e[type=minecraft:block_display,tag=rpg.luf.pilcap] run data merge entity @s {start_interpolation:0,"
        "interpolation_duration:20,transformation:{translation:[-0.8f,%gf,-0.8f],scale:[1.6f,0.6f,1.6f]}}" % PILLAR_H,
    ])
    w("pillars/ensure", ["# 七柱环不在就立起来（逻辑可能没走开场过场，比如调试直接开打）",
                         "execute unless entity @e[tag=rpg.luf.pilcol,limit=1] at %s run function %s/pillars/raise" % (CENTER, P)])
    w("pillars/remove", ["kill @e[tag=rpg.luf.pil]", "kill @e[tag=rpg.luf.pilfx]"])
    # 点亮 / 熄灭（宏 lord）
    for n in range(1, 8):
        c = LORD[n]["lit"]
        x, z = pillar_pos(n)
        top = "~%g ~%g ~%g" % (x, PILLAR_H + 1.6, z)
        w("pillars/on/%d" % n, lit([
            "# 第 %d 柱（%s）亮起：罪印换色、柱身套一层流动光柱、钟声（at 坑心）" % (n, LORD[n]["who"]),
            "execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil%d] run data modify entity @s text.color set value \"%s\"" % (n, c),
            "execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil%d] run data merge entity @s {start_interpolation:0,interpolation_duration:4,"
            "transformation:{scale:[%gf,%gf,%gf]}}" % ((n,) + (FX.gscale(SIGIL[n], 2.6),) * 3),
        ] + item("pillar_seg", "~%g ~ ~%g" % (x, z), (1.5, PILLAR_H + 0.6, 1.5), c, life=40, tags=("rpg.luf.pilfx",),
                 trans=(0, (PILLAR_H + 0.6) / 2, 0))
          + glyph("burst", 3.0, c, pos=top, kind="burst")
          + ["particle %s %s 0.6 0.6 0.6 0 24 force @a[distance=..160]" % (dust(c, 1.8), top),
             "playsound minecraft:block.bell.use hostile %s %s 2 %g" % (PLAYERS, top, 0.5 + 0.06 * (8 - n)),
             "schedule function %s/pillars/dim/%d 40t replace" % (P, n)]))
        w("pillars/dim/%d" % n, [
            "execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil%d] run data modify entity @s text.color set value \"%s\"" % (n, DIM if n != 1 else GREEN),
            "execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil%d] run data merge entity @s {start_interpolation:0,interpolation_duration:8,"
            "transformation:{scale:[%gf,%gf,%gf]}}" % ((n,) + (FX.gscale(SIGIL[n], 1.8),) * 3),
        ])
        # 光链：从柱顶一节一节连到 BOSS（标记一路走过去，每格放一节）
        w("pillars/chain/%d" % n, [
            "execute positioned %s run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.luf.walker\"]}" % top,
            "scoreboard players set #steps %s 0" % O,
            "execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[%s,limit=1,sort=nearest] eyes "
            "run function %s/chain/step {c:\"%s\"}" % (BOSS, P, c),
            "kill @e[type=minecraft:marker,tag=rpg.luf.walker]",
        ])
    w("chain/step", lit([
        "# 光链的一节（as 走标，at 它、朝着终点），一直走到离终点 2 格内或 40 节",
        "$summon minecraft:text_display ~ ~ ~ {Tags:[\"%s\",\"%snew\"],text:{text:\"%s\",font:\"%s\",color:\"$(c)\"},background:0,"
        "billboard:\"center\",brightness:{sky:15,block:15},view_range:4f,transformation:{translation:[0f,0f,0f],"
        "left_rotation:[0f,0f,0f,1f],scale:[%gf,%gf,%gf],right_rotation:[0f,0f,0f,1f]}}"
        % ((TAG, TAG, LART.glyph_text("chain_seg"), LART.FONT) + (FX.gscale("chain_seg", 0.7),) * 3),
    ] + FX.born(24, "fade8") + [
        "scoreboard players add #steps %s 1" % O,
        "tp @s ^ ^ ^1",
        "execute if score #steps %s matches 40.. run return 0" % O,
        "execute if entity @e[%s,distance=..2.5] run return 0" % BOSS,
        "execute if entity @e[tag=rpg.luf.ctgt,distance=..2.5] run return 0",
        "$execute at @s run function %s/chain/step {c:\"$(c)\"}" % P,
    ]))
    w("pillars/warn", [
        "# 借权前 0.8 秒（宏 lord）：点亮第 lord 柱、罪印、光链连到路西法",
        "function %s/pillars/ensure" % P,
        "$execute at %s run function %s/pillars/on/$(lord)" % (CENTER, P),
        "$execute at %s run function %s/pillars/chain/$(lord)" % (CENTER, P),
    ])
    duet = ["# 三阶段七罪合奏（宏 a,b）：两柱光链 + BOSS 头顶的合奏印",
            "function %s/pillars/ensure" % P,
            "$execute at %s run function %s/pillars/on/$(a)" % (CENTER, P),
            "$execute at %s run function %s/pillars/on/$(b)" % (CENTER, P),
            "$execute at %s run function %s/pillars/chain/$(a)" % (CENTER, P),
            "$execute at %s run function %s/pillars/chain/$(b)" % (CENTER, P),
            "$function %s/pillars/duet_sigil/$(a)_$(b)" % P]
    w("pillars/duet", duet)
    for (a, b), name in DUETS.items():
        for x, y in ((a, b), (b, a)):
            w("pillars/duet_sigil/%d_%d" % (x, y), lit(
                ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in glyph(name, 5.0, LORD[a]["lit"], pos="~ ~7 ~", kind="pulse")]
                + ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in glyph("ray", 1.6, LORD[b]["lit"], pos="~ ~6 ~", kind="ray",
                                                                                    billboard="vertical")]
                + ["execute at @e[%s,limit=1] run playsound minecraft:entity.wither.spawn hostile %s ~ ~ ~ 1.2 1.4" % (BOSS, PLAYERS)]))
    for a in range(1, 8):
        for b in range(1, 8):
            if a != b and not os.path.isfile(os.path.join(FUNC, "pillars/duet_sigil/%d_%d.mcfunction" % (a, b))):
                w("pillars/duet_sigil/%d_%d" % (a, b), lit(
                    ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in glyph("burst", 5.0, LORD[a]["lit"], pos="~ ~7 ~", kind="burst")]))
    # relight 需要颜色：先查表
    w("pillars/relight", [
        "# 四阶段七罪归一（宏 lord）：已化成水晶的第 lord 柱复燃（柱身水晶换成领主色）",
        "function %s/pillars/ensure" % P,
        "$execute at %s run function %s/pillars/on/$(lord)" % (CENTER, P),
        "$function %s/pillars/tint/$(lord)" % P,
    ])
    for n in range(1, 8):
        w("pillars/tint/%d" % n, [
            "execute as @e[type=minecraft:item_display,tag=rpg.luf.crystal,tag=rpg.luf.pil%d] run data modify entity @s "
            "item.components.\"minecraft:custom_model_data\".colors set value [I;%d]" % (n, ci(LORD[n]["lit"]))])
    # 水晶化（过场 C 用）与碎裂（过场 D 用）
    crys = ["# 七根罪柱熄灭、化成紫色水晶（at 坑心）"]
    for n in range(1, 8):
        x, z = pillar_pos(n)
        crys += item("pillar_crystal", "~%g ~ ~%g" % (x, z), (1.3, PILLAR_H, 1.3), VIOLET, life=999999,
                     tags=("rpg.luf.pil", "rpg.luf.pil%d" % n, "rpg.luf.crystal"), trans=(0, PILLAR_H / 2, 0))
        crys += ["particle minecraft:reverse_portal ~%g ~%g ~%g 0.6 2.5 0.6 0.05 40 force @a[distance=..200]" % (x, PILLAR_H / 2, z)]
    crys += ["kill @e[type=minecraft:block_display,tag=rpg.luf.pilcol]",
             "execute as @e[tag=rpg.luf.sigil] run data modify entity @s text.color set value \"%s\"" % VIOLET_D,
             "playsound minecraft:block.amethyst_block.resonate hostile %s ~ ~ ~ 2 0.5" % PLAYERS]
    w("pillars/crystallize", lit(crys))
    sh = ["# 七根罪柱碎裂（at 坑心）"]
    for n in range(1, 8):
        x, z = pillar_pos(n)
        sh += ["particle minecraft:block{block_state:\"minecraft:amethyst_block\"} ~%g ~%g ~%g 0.7 3 0.7 0.2 120 force @a[distance=..200]" % (x, PILLAR_H / 2, z),
               "particle minecraft:block{block_state:\"minecraft:polished_blackstone_bricks\"} ~%g ~%g ~%g 0.7 3 0.7 0.2 60 force @a[distance=..200]" % (x, PILLAR_H / 2, z)]
    sh += ["function %s/pillars/remove" % P, "playsound minecraft:block.amethyst_block.break hostile %s ~ ~ ~ 2 0.6" % PLAYERS,
           "playsound minecraft:entity.generic.explode hostile %s ~ ~ ~ 1 0.6" % PLAYERS]
    w("pillars/shatter", sh)
    w("pillars/clear", [
        "# 逻辑在每次换阶段（clear_stage*_subs）和总清场（clear）都会调。总清场时战场中心已经删掉：清掉终战的全部画面；",
        "# 换阶段时只熄灯（七柱、虚影、生命树要留给下一段过场）",
        "execute unless entity %s run return run function %s/clear_all" % (CENTER, P),
        "kill @e[tag=rpg.luf.pilfx]", "kill @e[tag=rpg.luf.throne]", "kill @e[tag=rpg.luf.corr]", "kill @e[tag=rpg.luf.shadow]",
        "kill @e[tag=rpg.luf.digest]", "scoreboard players set #pull %s 0" % O, "scoreboard players set #enraged_fx %s 0" % O,
    ] + ["function %s/pillars/dim/%d" % (P, n) for n in range(1, 8)])


# ============================================================================ 罪果与金苹果
FRUIT_R, FRUIT_H = 3.2, 9.0       # 树冠：离树干 3.2 格、离地 9 格（二阶段树放大 2.5 倍）


def fruit_off(n):
    a = math.radians((n - 2) * 60 + 30)
    return round(FRUIT_R * math.sin(a), 2), round(FRUIT_H + (0.8 if n % 2 else 0), 2), round(FRUIT_R * math.cos(a), 2)


def fruits():
    grow = ["# 二阶段：树冠结出 6 颗青涩的罪果（嫉妒…贪婪各一）+ 正中一枚金苹果（伏笔，打不掉）",
            "function %s/fruit/clear" % P]
    for n in range(2, 8):
        x, y, z = fruit_off(n)
        grow += ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in
                 glyph("fruit_green", 1.1, "#FFFFFF", pos="~%g ~%g ~%g" % (x, y, z), tags=("rpg.luf.fruit", "rpg.luf.fr%d" % n),
                       born_now=False)]
        grow += ["scoreboard players set @e[tag=rpg.luf.fr%d] rpg_luf_lord %d" % (n, n)]
    grow += ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in
             glyph("golden_apple", 1.3, "#FFFFFF", pos="~ ~%g ~" % (FRUIT_H + 1.6), tags=("rpg.luf.gapple",), born_now=False)]
    grow += FX.born(10 ** 8) + [
             "execute at @e[%s,limit=1] run particle %s ~ ~%g ~ 3 1 3 0 30 force @a[distance=..96]" % (BOSS, dust(GREEN, 1.4), FRUIT_H),
             "execute at @e[%s,limit=1] run playsound minecraft:block.azalea.place hostile %s ~ ~%g ~ 1.5 0.7" % (BOSS, PLAYERS, FRUIT_H)]
    w("fruit/grow", lit(grow))
    follow = ["# 罪果跟着树（每刻，at 树）"]
    for n in range(2, 8):
        x, y, z = fruit_off(n)
        follow.append("tp @e[type=minecraft:text_display,tag=rpg.luf.fr%d] ~%g ~%g ~%g" % (n, x, y, z))
    follow.append("tp @e[type=minecraft:text_display,tag=rpg.luf.gapple] ~ ~%g ~" % (FRUIT_H + 1.6))
    follow.append("execute if predicate %s/chance_40 at @e[type=minecraft:text_display,tag=rpg.luf.gapple,limit=1] run particle %s ~ ~ ~ 0.5 0.5 0.5 0 6 force @a[distance=..96]" % (P, dust(VIOLET, 1.2)))
    w("fruit/follow", follow)
    wj("rpg/predicate/lufinal/chance_40.json", {"condition": "minecraft:random_chance", "chance": 0.025})
    for n in range(2, 8):
        c = LORD[n]["lit"]
        w("fruit/ripen/%d" % n, lit([
            "# 第 %d 颗罪果（%s）成熟：换成熟的果、染领主色，外圈一圈光晕" % (n, LORD[n]["sin"]),
            "execute as @e[tag=rpg.luf.fr%d] run data modify entity @s text set value {text:\"%s\",font:\"%s\",color:\"%s\"}"
            % (n, LART.glyph_text("fruit_ripe"), LART.FONT, c),
            "execute as @e[tag=rpg.luf.fr%d] run data merge entity @s {start_interpolation:0,interpolation_duration:6,"
            "transformation:{scale:[%gf,%gf,%gf]}}" % ((n,) + (FX.gscale("fruit_ripe", 1.5),) * 3),
            "execute at @e[tag=rpg.luf.fr%d,limit=1] run particle %s ~ ~ ~ 0.4 0.4 0.4 0 20 force @a[distance=..96]" % (n, dust(c, 1.6)),
            "execute at @e[tag=rpg.luf.fr%d,limit=1] run playsound minecraft:block.amethyst_block.chime hostile %s ~ ~ ~ 2 0.6" % (n, PLAYERS),
        ] + ["execute at @e[tag=rpg.luf.fr%d,limit=1] run " % n + ln
             for ln in glyph("star", 2.6, c, kind="pulse", tags=("rpg.luf.frh%d" % n,))]))
        w("fruit/burst/%d" % n, lit([
            "# 第 %d 颗罪果被打掉" % n,
        ] + ["execute at @e[tag=rpg.luf.fr%d,limit=1] run " % n + ln for ln in
             glyph("fruit_burst", 1.6, c, kind="fade8") + burst(2.4, c, pos="~ ~ ~")] + [
            "execute at @e[tag=rpg.luf.fr%d,limit=1] run particle minecraft:item{item:\"minecraft:sweet_berries\"} ~ ~ ~ 0.3 0.3 0.3 0.15 16 force @a[distance=..96]" % n,
            "execute at @e[tag=rpg.luf.fr%d,limit=1] run playsound minecraft:block.sweet_berry_bush.break hostile %s ~ ~ ~ 2 0.7" % (n, PLAYERS),
            "kill @e[tag=rpg.luf.fr%d]" % n, "kill @e[tag=rpg.luf.frh%d]" % n,
        ]))
        w("fruit/drop/%d" % n, lit([
            "# 第 %d 颗罪果落到 (x,z)（宏）：从树冠的高度落下（12 刻），着地炸开" % n,
            "kill @e[tag=rpg.luf.fr%d]" % n, "kill @e[tag=rpg.luf.frh%d]" % n,
            "$summon minecraft:text_display %s {Tags:[\"%s\",\"%snew\"],text:{text:\"%s\",font:\"%s\",color:\"%s\"},background:0,"
            "billboard:\"center\",brightness:{sky:15,block:15},view_range:4f,transformation:{translation:[0f,%gf,0f],"
            "left_rotation:[0f,0f,0f,1f],scale:[%gf,%gf,%gf],right_rotation:[0f,0f,0f,1f]}}"
            % ((floor_at(dy=0.6), TAG, TAG, LART.glyph_text("fruit_ripe"), LART.FONT, c, FRUIT_H)
               + (FX.gscale("fruit_ripe", 1.5),) * 3),
        ] + FX.born(12, "drop") + ["schedule function %s/fruit/land/%d 12t append" % (P, n),
                                    "$data modify storage %s land%d set value {x:$(x),z:$(z)}" % (P, n)]))
        w("fruit/land/%d" % n, ["function %s/fruit/land_at/%d with storage %s land%d" % (P, n, P, n)])
        w("fruit/land_at/%d" % n, lit(
            ["$execute positioned %s run " % floor_at(dy=0.6) + ln for ln in
             glyph("fruit_burst", 2.2, c, kind="fade8") + burst(3.0, c, pos="~ ~ ~")]
            + ["$execute positioned %s run " % floor_at(dy=0.08) + ln for ln in shock(6, c, pos="~ ~ ~")]
            + ["$particle %s %s 1 0.3 1 0 30 force @a[distance=..96]" % (dust(c, 1.8), floor_at(dy=0.5)),
               "$playsound minecraft:entity.generic.explode hostile @a[distance=..96] %s 1 1.3" % floor_at(dy=0.5)]))
    for v in ("ripen", "burst", "drop"):
        w("fruit/" + v, ["# 宏 lord%s" % (",x,z" if v == "drop" else ""),
                         "$function %s/fruit/%s/$(lord)%s" % (P, v, " with storage %s m" % P if v == "drop" else "")])
    w("fruit/drop", ["# 第 lord 颗罪果落到 (x,z)（宏 lord,x,z）",
                     "$data modify storage %s m set value {x:$(x),z:$(z)}" % P,
                     "$function %s/fruit/drop/$(lord) with storage %s m" % (P, P)])
    w("fruit/clear", ["kill @e[tag=rpg.luf.fruit]", "kill @e[tag=rpg.luf.gapple]"] + ["kill @e[tag=rpg.luf.frh%d]" % n for n in range(2, 8)])
    # 金苹果
    w("apple/land", lit([
        "# 三阶段金苹果落在 (x,z)（宏）：苹果 + 一圈慢转的紫色光晕",
        "$kill @e[tag=rpg.luf.apple,x=$(x),y=%g,z=$(z),distance=..2]" % FY,
    ] + [ln for ln in mac(glyph("golden_apple", 1.2, "#FFFFFF", pos=floor_at(dy=0.9), life=480, tags=("rpg.luf.apple",)))]
      + [ln for ln in mac(decal("rpg:usurper_fx/ring", 3.2, VIOLET, pos=floor_at(), kind="spinslow", life=480, tags=("rpg.luf.apple",)))]
      + ["$particle %s %s 0.4 1 0.4 0 20 force @a[distance=..96]" % (dust(GOLD, 1.4), floor_at(dy=1)),
         "$playsound minecraft:item.trident.thunder hostile @a[distance=..96] %s 0.5 1.8" % floor_at(dy=1)]))
    w("apple/pickup", lit([
        "# 捡起金苹果（as/at 玩家）：一闪紫，收掉最近的苹果",
        "kill @e[tag=rpg.luf.apple,distance=..4]",
        "particle %s ~ ~1 ~ 0.6 0.9 0.6 0 40 force @s" % dust(VIOLET, 1.6),
        "particle minecraft:reverse_portal ~ ~1 ~ 0.5 0.8 0.5 0.1 40",
        "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 0.5",
        "playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 1.6",
        "title @s times 0 6 10",
        "title @s subtitle %s" % J([seg("✦", VIOLET, True)]),
        "title @s title \"\"",
    ]))
    w("apple/rot", lit([
        "# 20 秒没人捡：化成一滩虚空斑（宏 x,z）",
        "$kill @e[tag=rpg.luf.apple,x=$(x),y=%g,z=$(z),distance=..3]" % FY,
    ] + [ln for ln in mac(decal("void_puddle", 3.0, 0xFFFFFF, pos=floor_at(), life=400, tags=("rpg.luf.rot",)))]
      + ["$particle minecraft:reverse_portal %s 0.6 0.2 0.6 0.05 30 force @a[distance=..96]" % floor_at(dy=0.3),
         "$playsound minecraft:block.honey_block.slide hostile @a[distance=..96] %s 1 0.5" % floor_at(dy=0.3)]))


# ============================================================================ 招式特效
def moves():
    w("fx/warn_circle", lit(["# 地面预警圈（宏 x,z,r,t）：半径 r、t 刻，颜色按阶段",
                             "$data modify storage %s m set value {x:$(x),z:$(z),d:$(r),t:$(t)}" % P,
                             "execute store result score #d %s run data get storage %s m.d 2" % (O, P),
                             "execute store result storage %s m.d int 1 run scoreboard players get #d %s" % (P, O),
                             "function %s/fx/warn_circle_at with storage %s m" % (P, P)]))
    w("fx/warn_circle_at", staged(lambda c: [
        "$" + FX.disp("rpg:usurper_fx/ring", pos=floor_at(), scale=(1, 1, 1), color=ci(c), view=4)
        .replace("scale:[1f,1f,1f]", "scale:[$(d)f,1f,$(d)f]")]) + [
        "$scoreboard players set @e[tag=%snew] %s $(t)" % (TAG, LIFE),
        "scoreboard players set @e[tag=%snew] %s 0" % (TAG, KIND),
        "tag @e[tag=%snew] remove %snew" % (TAG, TAG)])
    # 一阶段：王座
    w("fx/throne/rise", lit(["# 傲慢者的僭越：王座剪影从地面升起（as/at BOSS）", "kill @e[tag=rpg.luf.throne]"]
                            + glyph("throne", 6.0, GOLD, pos="~ ~ ~", kind="throne", tags=("rpg.luf.throne",),
                                    trans=(0, -6, 0), billboard="vertical")
                            + glyph("wing_pair", 9.0, GREEN, pos="~ ~3 ~", kind="throne", tags=("rpg.luf.throne",),
                                    trans=(0, -6, 0), billboard="vertical")
                            + ["particle %s ~ ~1 ~ 2 0.2 2 0 40 force @a[distance=..96]" % dust(GOLD, 1.6),
                               snd("minecraft:block.beacon.activate", 2, 0.6)]))
    w("fx/throne/break", lit(["# 王座碎成金色碎片（as/at BOSS）", "kill @e[tag=rpg.luf.throne]"]
                             + burst(6, GOLD, pos="~ ~3 ~") + glyph("spark", 2.0, GOLD, pos="~ ~4 ~", kind="spark")
                             + ["particle minecraft:block{block_state:\"minecraft:gold_block\"} ~ ~3 ~ 1.5 2 1.5 0.2 80 force @a[distance=..96]",
                                "particle %s ~ ~3 ~ 1.5 2 1.5 0.1 40 force @a[distance=..96]" % dust(GOLD, 1.8),
                                snd("minecraft:block.glass.break", 2, 0.6), snd("minecraft:entity.zombie.break_wooden_door", 1, 0.7)]))
    # 二阶段：毒刺藤、种子、低语者、跃叶
    w("fx/quill/fire", lit(["# 毒刺藤朝 (x,y,z) 射一根毒刺（as/at 藤，宏）"]
                           + ["execute positioned ~ ~1.4 ~ run " + ln for ln in dart("energy_shard", 0.5, "#7BC24A", 20, "dart_fast")]
                           + [ln for ln in mac(aim("$(x) $(y) $(z)"))]
                           + [snd("minecraft:entity.arrow.shoot", 1, 1.4, "@a[distance=..48]")]))
    w("fx/quill/hit", lit(["# 毒刺命中：一团绿色毒雾（宏 x,y,z）",
                           "$particle minecraft:entity_effect{color:[0.35,0.75,0.25,1.0]} $(x) $(y) $(z) 0.4 0.4 0.4 1 16",
                           "$particle %s $(x) $(y) $(z) 0.4 0.4 0.4 0 10" % dust("#7BC24A", 1.4),
                           "$playsound minecraft:entity.spider.hurt hostile @a[distance=..48] $(x) $(y) $(z) 0.6 1.5"]))
    w("fx/seed/throw", lit(["# 腐化种子撒向 (x,z)（as/at BOSS，宏）"]
                           + ["execute positioned ~ ~6 ~ run " + ln for ln in dart("void_orb", 0.6, "#4E7A2A", 30)]
                           + [ln for ln in mac(aim(floor_at(dy=0.2)))]
                           + [snd("minecraft:entity.llama.spit", 1, 0.6, "@a[distance=..64]")]))
    w("fx/seed/burst", lit(["# 种子炸开：毒雾贴花（5 秒）+ 一团毒气（宏 x,z）"]
                           + [ln for ln in mac(decal("corrupt_ground", 6.0, "#5E8A2E", pos=floor_at(), life=100))]
                           + [ln for ln in mac(burst(3.0, "#7BC24A", pos=floor_at(dy=0.8)))]
                           + ["$particle minecraft:entity_effect{color:[0.3,0.6,0.2,1.0]} %s 2 0.6 2 1 60" % floor_at(dy=0.5),
                              "$playsound minecraft:entity.puffer_fish.blow_out hostile @a[distance=..64] %s 1.5 0.5" % floor_at(dy=0.5)]))
    w("fx/whisperer/blink", lit(["# 低语者瞬移：一圈叶片（as/at 低语者）",
                                 "particle minecraft:cherry_leaves ~ ~1 ~ 0.8 0.8 0.8 0 30 force @a[distance=..64]",
                                 "particle %s ~ ~1 ~ 0.7 0.9 0.7 0 24 force @a[distance=..64]" % dust("#3F7A35", 1.4)]
                                + ring(5, "#5E8A2E", life=20)
                                + [snd("minecraft:block.azalea_leaves.break", 1.5, 0.7, "@a[distance=..48]")]))
    w("fx/leaper/slam", lit(["# 跃叶砸地：泥土冲击环 + 叶片飞溅（宏 x,z）"]
                            + [ln for ln in mac(shock(9, "#7A5A3A", pos=floor_at(dy=0.08)))]
                            + [ln for ln in mac(ring(8, "#5E8A2E", pos=floor_at(dy=0.1)))]
                            + ["$particle minecraft:block{block_state:\"minecraft:rooted_dirt\"} %s 2 0.3 2 0.2 80 force @a[distance=..64]" % floor_at(dy=0.3),
                               "$particle minecraft:cherry_leaves %s 2 0.5 2 0 30 force @a[distance=..64]" % floor_at(dy=0.8),
                               "$playsound minecraft:entity.generic.explode hostile @a[distance=..64] %s 1 0.8" % floor_at(dy=0.3)]))
    # 三阶段：撒旦
    w("fx/crawl_trail", lit(["# 爬行留下侵染痕（as/at BOSS，每 10 刻）"]
                            + decal("corrupt_ground", 3.0, RED_D, pos="~ %g ~" % (FY + 0.05), life=160, yaw=0)))
    w("fx/pounce/warn", lit(["# 扑击预警（宏 x,z）"] + [ln for ln in mac(decal("omen_ring", 6.0, RED, pos=floor_at(), life=20))]
                            + ["$playsound minecraft:entity.ravager.roar hostile @a[distance=..64] %s 0.8 1.6" % floor_at(dy=1)]))
    w("fx/pounce/hit", lit(["# 扑击命中：紫色抓痕（宏 x,z）"]
                           + [ln for ln in mac(decal("crack_purple", 6.0, GOO, pos=floor_at(), life=40))]
                           + [ln for ln in mac(shock(7, RED, pos=floor_at(dy=0.1)))]
                           + ["$particle minecraft:block{block_state:\"minecraft:crimson_nylium\"} %s 1.5 0.3 1.5 0.2 60 force @a[distance=..64]" % floor_at(dy=0.3),
                              "$playsound minecraft:entity.warden.attack_impact hostile @a[distance=..64] %s 1.5 0.7" % floor_at(dy=0.3)]))
    w("fx/rift/open", lit(["# 在 (x,z) 打开第 id 道虚空裂隙（宏 id,x,z）：竖立的 8 帧裂隙，长出来"]
                          + [ln for ln in mac(item("rift", floor_at(dy=0.0), (0.05, 0.05, 0.05), 0xFFFFFF, life=400,
                                                     tags=("rpg.luf.rift", "rpg.luf.rift$(id)"), billboard="vertical",
                                                     trans=(0, 2.6, 0)))]
                          + ["$execute as @e[tag=rpg.luf.rift$(id)] run data merge entity @s {start_interpolation:0,interpolation_duration:10,"
                             "transformation:{scale:[3.2f,5.2f,3.2f]}}",
                             "$particle minecraft:reverse_portal %s 0.8 2 0.8 0.1 60 force @a[distance=..96]" % floor_at(dy=2.5),
                             "$playsound minecraft:block.end_portal.spawn hostile @a[distance=..96] %s 0.6 1.6" % floor_at(dy=2)]))
    w("fx/rift/close", lit(["# 第 id 道裂隙向内塌缩（宏 id）",
                            "$execute as @e[tag=rpg.luf.rift$(id)] run data merge entity @s {start_interpolation:0,interpolation_duration:8,"
                            "transformation:{scale:[0.02f,6f,0.02f]}}",
                            "$scoreboard players set @e[tag=rpg.luf.rift$(id)] %s 10" % LIFE,
                            "$scoreboard players set @e[tag=rpg.luf.rift$(id)] %s 0" % KIND,
                            "$execute at @e[tag=rpg.luf.rift$(id),limit=1] run particle minecraft:portal ~ ~2.5 ~ 0.3 2 0.3 1.5 60 force @a[distance=..96]",
                            "$execute at @e[tag=rpg.luf.rift$(id),limit=1] run playsound minecraft:block.portal.trigger hostile @a[distance=..96] ~ ~ ~ 0.4 2"]))
    for nm, where in (("out", "~ ~1.2 ~"), ("in", None)):
        body = ["# 闪现%s：紫色碎片" % ("钻入（as/at BOSS）" if nm == "out" else "爬出（宏 x,z）")]
        pos = where or floor_at(dy=1.2)
        pre = "" if where else "$"
        body += mac(burst(4.5, GOO, pos=pos) + glyph("spark", 1.6, VIOLET, pos=pos, kind="spark"))
        body += [pre + "particle minecraft:reverse_portal %s 1 1 1 0.2 60 force @a[distance=..96]" % pos,
                 pre + "particle minecraft:block{block_state:\"minecraft:crimson_nylium\"} %s 1.2 0.4 1.2 0.2 40 force @a[distance=..96]" % pos,
                 pre + "playsound minecraft:entity.enderman.teleport hostile @a[distance=..96] %s 1.5 0.5" % pos]
        w("fx/blink/" + nm, lit(body))
    w("fx/corrupt/start", lit(["# 侵染蔓延（as/at BOSS，宏 r）：6 秒外扩到半径 r", "kill @e[tag=rpg.luf.corr]",
                               "$data modify storage %s m set value {d:$(r)}" % P,
                               "execute store result score #d %s run data get storage %s m.d 2" % (O, P),
                               "execute store result storage %s m.d int 1 run scoreboard players get #d %s" % (P, O)]
                              + decal("corrupt_ground", 1.0, RED_D, pos="~ %g ~" % (FY + 0.04), life=600, tags=("rpg.luf.corr",))
                              + ["function %s/fx/corrupt/grow with storage %s m" % (P, P),
                                 snd("minecraft:block.sculk.spread", 2, 0.5)]))
    w("fx/corrupt/grow", ["$execute as @e[tag=rpg.luf.corr] run data merge entity @s {start_interpolation:0,interpolation_duration:120,"
                          "transformation:{scale:[$(d)f,1f,$(d)f]}}"])
    w("fx/corrupt/end", ["# 侵染退去",
                         "execute as @e[tag=rpg.luf.corr] run data merge entity @s {start_interpolation:0,interpolation_duration:20,"
                         "transformation:{scale:[0.05f,1f,0.05f]}}",
                         "scoreboard players set @e[tag=rpg.luf.corr] %s 22" % LIFE])
    w("fx/digest/on", lit(["# 消化破绽：身上红色裂缝张开（as/at BOSS）", "kill @e[tag=rpg.luf.digest]"]
                          + glyph("crack_purple", 4.0, RED, pos="~ ~1.6 ~", life=100, tags=("rpg.luf.digest",), kind="pulse")
                          + ["tag @s add rpg.luf.digesting", snd("minecraft:entity.warden.heartbeat", 2, 0.6),
                             snd("minecraft:entity.ravager.stunned", 1.5, 0.6)]))
    w("fx/digest/off", ["kill @e[tag=rpg.luf.digest]", "tag @e[tag=rpg.luf.digesting] remove rpg.luf.digesting"])
    w("fx/truth/pop", lit(["# 虚妄分身被打中炸开（宏 x,z）"]
                          + [ln for ln in mac(burst(5, GOO, pos=floor_at(dy=1.5)) + shock(6, VIOLET, pos=floor_at(dy=0.1)))]
                          + ["$particle minecraft:large_smoke %s 1 1 1 0.05 30 force @a[distance=..96]" % floor_at(dy=1.5),
                             "$playsound minecraft:block.glass.break hostile @a[distance=..96] %s 2 0.5" % floor_at(dy=1.5)]))
    w("fx/shadow_on", lit(["# 真身脚下的影子（as/at BOSS），每刻跟着", "kill @e[tag=rpg.luf.shadow]"]
                          + decal("shadow_disc", 5.0, "#1A1018", pos="~ %g ~" % (FY + 0.05), life=999999, tags=("rpg.luf.shadow",))))
    w("fx/shadow_off", ["kill @e[tag=rpg.luf.shadow]"])
    # 四阶段：艾斯卡顿
    band = ["# 冲锋预警带（as/at BOSS，宏 yaw）：沿冲锋方向铺 14 节"]
    for i in range(1, 15):
        band += ["$execute rotated $(yaw) 0 positioned ^ ^ ^%d run " % (i * 2) + ln.replace("~ ~ ~", "~ %g ~" % (FY + 0.07))
                 for ln in item("charge_band", "~ ~ ~", (2.4, 1, 2.0), VIOLET, life=24)]
    band += ["$execute as @e[tag=%snew] run tp @s ~ ~ ~ $(yaw) 0" % TAG]
    # 预警带朝向：每节放完就转（born 已摘掉 new，改在 item 前转不了），改成放完一起转
    w("fx/charge/warn", lit(band[:1] + ["tag @e[tag=rpg.luf.band] remove rpg.luf.band"] + [
        ln.replace('"%snew"' % TAG, '"%snew","rpg.luf.band"' % TAG) for ln in band[1:-1]] + [
        "$execute as @e[tag=rpg.luf.band] at @s run tp @s ~ ~ ~ $(yaw) 0",
        "tag @e[tag=rpg.luf.band] remove rpg.luf.band",
        snd("minecraft:entity.warden.sonic_charge", 2, 0.7)]))
    w("fx/charge/dash", ["# 冲锋中（as/at BOSS，每刻）：节段残影",
                         "particle %s ~ ~2 ~ 1.2 1.5 1.2 0 6 force @a[distance=..96]" % dust(VIOLET, 2.2),
                         "particle minecraft:reverse_portal ~ ~2 ~ 1 1 1 0.05 6 force @a[distance=..96]"])
    w("fx/charge/end", lit(["# 冲锋结束"] + shock(10, VIOLET, pos="~ %g ~" % (FY + 0.08)) + [snd("minecraft:entity.generic.explode", 1, 0.7)]))
    w("fx/spew/orb", lit(["# 抛出一颗虚空弹落向 (x,z)（as/at BOSS，宏）"]
                         + ["execute positioned ~ ~7 ~ run " + ln for ln in dart("void_orb", 1.0, GOO, 40)]
                         + [ln for ln in mac(aim(floor_at(dy=0.3)))] + [snd("minecraft:entity.shulker.shoot", 1.5, 0.5)]))
    w("fx/spew/boom", lit(["# 虚空弹爆炸（宏 x,z）"] + [ln for ln in mac(burst(4.5, GOO, pos=floor_at(dy=0.8)) + shock(8, VIOLET, pos=floor_at(dy=0.1)))]
                          + ["$particle minecraft:reverse_portal %s 1.5 0.5 1.5 0.15 50 force @a[distance=..96]" % floor_at(dy=0.5),
                             "$playsound minecraft:entity.generic.explode hostile @a[distance=..96] %s 1.5 0.8" % floor_at(dy=0.5)]))
    w("fx/spew/slug", lit(["# 甩出虚空蛞蝓落向 (x,z)（as/at BOSS，宏）"]
                          + ["execute positioned ~ ~6 ~ run " + ln for ln in dart("void_orb", 0.8, VIOLET_D, 40)]
                          + [ln for ln in mac(aim(floor_at(dy=0.2)))] + [snd("minecraft:entity.slime.jump", 1.5, 0.5)]))
    w("fx/puddle/spawn", lit(["# 虚空斑出现（宏 id,x,z）"]
                             + [ln for ln in mac(decal("void_puddle", 3.6, 0xFFFFFF, pos=floor_at(), life=6000, tags=("rpg.luf.puddle", "rpg.luf.pd$(id)")))]
                             + ["$playsound minecraft:block.honey_block.place hostile @a[distance=..96] %s 1.5 0.5" % floor_at(dy=0.3)]))
    w("fx/puddle/clear", ["# 虚空斑消失（宏 id）",
                          "$execute as @e[tag=rpg.luf.pd$(id)] run data merge entity @s {start_interpolation:0,interpolation_duration:10,"
                          "transformation:{scale:[0.05f,1f,0.05f]}}",
                          "$scoreboard players set @e[tag=rpg.luf.pd$(id)] %s 12" % LIFE])
    w("fx/mites/scatter", lit(["# 末影螨散落（as/at BOSS）"] + burst(5, VIOLET, pos="~ ~5 ~")
                              + ["particle minecraft:reverse_portal ~ ~4 ~ 3 2 3 0.2 80 force @a[distance=..96]",
                                 "particle %s ~ ~4 ~ 3 2 3 0 40 force @a[distance=..96]" % dust(GOO, 1.4),
                                 snd("minecraft:entity.endermite.ambient", 2, 0.5)]))
    w("fx/mites/link", lit(["# 末影螨盛宴：一条紫链把这只螨拖回（as/at 螨）",
                            "summon minecraft:marker ~ ~0.3 ~ {Tags:[\"rpg.luf.walker\"]}",
                            "scoreboard players set #steps %s 0" % O,
                            "execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[%s,limit=1,sort=nearest] eyes "
                            "run function %s/chain/step {c:\"%s\"}" % (BOSS, P, GOO),
                            "kill @e[type=minecraft:marker,tag=rpg.luf.walker]"]))
    w("fx/pool/sink", lit(["# 沉入虚空池：两圈涟漪（as/at BOSS）"] + ring(1, VIOLET, pos="~ %g ~" % (FY + 0.1))
                          + ring(1, GOO, pos="~ %g ~" % (FY + 0.12), life=30, kind="ripple2")
                          + ["particle minecraft:reverse_portal ~ ~1 ~ 3 1 3 0.1 80 force @a[distance=..128]",
                             snd("minecraft:block.portal.travel", 0.4, 1.6)]))
    w("fx/pool/rise", lit(["# 从池中跃出（as/at BOSS）"] + burst(7, GOO, pos="~ ~3 ~") + shock(12, VIOLET, pos="~ %g ~" % (FY + 0.1))
                          + ["particle minecraft:reverse_portal ~ ~3 ~ 3 3 3 0.3 120 force @a[distance=..128]",
                             snd("minecraft:entity.wither.break_block", 1.5, 0.6)]))
    w("fx/pool/radius", lit(["# 虚空池半径设为 r（宏 r，4–12）：池面贴花放大，边缘一圈裂纹外扩",
                             "execute unless entity @e[tag=rpg.luf.pool,limit=1] at %s run function %s/fx/pool/make" % (CENTER, P),
                             "$data modify storage %s m set value {d:$(r)}" % P,
                             "execute store result score #d %s run data get storage %s m.d 2" % (O, P),
                             "execute store result storage %s m.d int 1 run scoreboard players get #d %s" % (P, O),
                             "scoreboard players add #d %s 3" % O,
                             "execute store result storage %s m.e int 1 run scoreboard players get #d %s" % (P, O),
                             "function %s/fx/pool/size with storage %s m" % (P, P)]))
    w("fx/pool/make", lit(decal("void_pool", 1.0, 0xFFFFFF, pos="~ %g ~" % (FY + 0.04), life=999999, tags=("rpg.luf.pool",))))
    w("fx/pool/size", lit(
        ["$execute as @e[tag=rpg.luf.pool] run data merge entity @s {start_interpolation:0,interpolation_duration:20,"
         "transformation:{scale:[$(d)f,1f,$(d)f]}}"]
        + ["$execute at %s run " % CENTER + FX.disp("crack_purple", pos="~ %g ~" % (FY + 0.03), scale=(1, 1, 1), color=ci(VIOLET), view=4)
           .replace("rpg:usurper_fx/crack_purple", "rpg:lufinal_fx/crack_purple").replace("scale:[1f,1f,1f]", "scale:[$(e)f,1f,$(e)f]")]
        + FX.born(60) + ["execute at %s run playsound minecraft:block.sculk_shrieker.shriek hostile %s ~ ~ ~ 1 0.5" % (CENTER, PLAYERS)]))
    w("fx/pull/start", lit(["# 虚空拉扯开始：全场的流线往坑心收（tick 里每 4 刻放一圈）", "scoreboard players set #pull %s 1" % O,
                            "execute at %s run playsound minecraft:block.portal.ambient hostile %s ~ ~ ~ 2 0.5" % (CENTER, PLAYERS)]))
    w("fx/pull/tick", ["# 拉扯中（at 坑心，每 4 刻）：末影粒子天生往出生点飞，正好是往坑心收",
                       "particle minecraft:portal ~ ~1 ~ 16 1 16 1.6 90 force @a[distance=..128]",
                       "particle %s ~ ~0.4 ~ 14 0.2 14 0 30 force @a[distance=..128]" % dust(VIOLET, 1.8)])
    w("fx/pull/boom", lit(["# 外圈爆炸（宏 x,z）"] + [ln for ln in mac(burst(4, GOO, pos=floor_at(dy=0.8)) + shock(7, VIOLET, pos=floor_at(dy=0.1)))]
                          + ["$playsound minecraft:entity.generic.explode hostile @a[distance=..96] %s 1.2 1.1" % floor_at(dy=0.5)]))
    w("fx/pull/end", ["scoreboard players set #pull %s 0" % O])
    w("fx/pinwheel/crystal", lit(["# 升起一块虚空水晶（宏 id,x,z）"]
                                 + [ln for ln in mac(item("void_crystal", floor_at(dy=0.0), (1.6, 1.6, 1.6), 0xFFFFFF, life=6000,
                                                            kind="spinslow", tags=("rpg.luf.crys", "rpg.luf.crys$(id)"),
                                                            trans=(0, 1.6, 0),
                                                            lrot="[0.3647f,0.2798f,0.1159f,0.8806f]"))]
                                 + ["$particle minecraft:reverse_portal %s 0.6 1 0.6 0.1 30 force @a[distance=..96]" % floor_at(dy=1.5),
                                    "$playsound minecraft:block.amethyst_cluster.place hostile @a[distance=..96] %s 2 0.5" % floor_at(dy=1.5)]))
    w("fx/pinwheel/crystal_clear", ["# 收掉全部水晶",
                                    "execute at @e[tag=rpg.luf.crys] run particle minecraft:block{block_state:\"minecraft:amethyst_block\"} ~ ~1.5 ~ 0.6 0.6 0.6 0.2 30 force @a[distance=..96]",
                                    "execute at @e[tag=rpg.luf.crys,limit=1] run playsound minecraft:block.amethyst_block.break hostile %s ~ ~ ~ 2 0.6" % PLAYERS,
                                    "kill @e[tag=rpg.luf.crys]"])
    w("fx/pinwheel/volley", lit(["# 一圈能量弹的出手闪光（as/at BOSS，宏 n）"] + burst(6, GOO, pos="~ ~4 ~")
                                + glyph("star", 3.0, "#FFFFFF", pos="~ ~4 ~", kind="twinkle", start=0.01)
                                + [snd("minecraft:entity.evoker.cast_spell", 1.5, 1.6), snd("minecraft:block.beacon.deactivate", 1, 1.8)]))
    w("fx/pinwheel/refract", lit(["# 能量弹打中水晶折射（宏 x,y,z）"]
                                 + [ln for ln in mac(glyph("spark", 1.2, "#FFFFFF", pos="$(x) $(y) $(z)", kind="spark"))]
                                 + ["$playsound minecraft:block.amethyst_block.hit hostile @a[distance=..64] $(x) $(y) $(z) 1.5 1.8"]))
    w("fx/sins_one/step", lit(["# 七罪归一：第 lord 柱的光链汇向冠冕（as/at BOSS，宏 lord）",
                               "$execute at %s run function %s/pillars/chain/$(lord)" % (CENTER, P),
                               "$function %s/fx/sins_one/glow/$(lord)" % P]))
    for n in range(1, 8):
        w("fx/sins_one/glow/%d" % n, lit(["execute at @e[%s,limit=1] run " % BOSS + ln
                                          for ln in glyph(SIGIL[n], 3.0, LORD[n]["lit"], pos="~ ~9 ~", kind="pulse")]))
    w("fx/sins_one/burst", lit(["# 七罪归一收尾：冠冕金紫两色光爆（as/at BOSS）"] + burst(10, GOLD, pos="~ ~8 ~") + burst(7, GOO, pos="~ ~8 ~")
                               + glyph("ray", 1.6, GOLD, pos="~ ~5 ~", kind="raylong", billboard="vertical", start=(boss_fx.RAY_W, 0.01, boss_fx.RAY_W))
                               + shock(18, GOLD, pos="~ %g ~" % (FY + 0.1))
                               + ["particle %s ~ ~8 ~ 3 3 3 0.2 80 force @a[distance=..128]" % dust(GOLD, 2.2),
                                  "particle %s ~ ~8 ~ 3 3 3 0.2 80 force @a[distance=..128]" % dust(GOO, 2.2),
                                  snd("minecraft:entity.wither.death", 1, 1.6), snd("minecraft:item.totem.use", 1.5, 0.6)]))
    w("fx/enrage/on", lit(["# 狂暴：眼睛转红、裂缝透红光（as/at BOSS；身上的红光在 tick 里持续）", "scoreboard players set #enraged_fx %s 1" % O]
                          + burst(8, RED, pos="~ ~5 ~") + [snd("minecraft:entity.ravager.roar", 2, 0.5), snd("minecraft:entity.wither.spawn", 1, 0.6)]))
    w("fx/sanctify", lit(["# 逆圣化（as/at 玩家）：魔化光翻成金白，脚下一枚圣印"]
                         + decal("rpg:usurper_fx/hexagram", 3.0, GOLD, pos="~ ~0.06 ~", kind="spinslow", life=80)
                         + glyph("burst", 2.4, GOLD, pos="~ ~1 ~", kind="burst")
                         + ["particle %s ~ ~1 ~ 0.4 0.9 0.4 0 30 force @s" % dust(ui.HOLY_LIGHT, 1.4),
                            "playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 1.4",
                            "playsound minecraft:item.totem.use player @s ~ ~ ~ 0.5 1.6"]))


# ============================================================================ 界面文字（U05–U15）
def tagname(text, colour):
    return seg("〖%s〗" % text, colour, True)


def says(lines_ui):
    U = {u["id"]: u for u in lines_ui}
    w("say/u05", ["title @s actionbar %s" % J([seg(U["U05"]["zh"], ui.BROADCAST_BODY, False, True)])])
    w("say/u06", ["title @s actionbar %s" % J([seg(U["U06"]["zh"], ui.BROADCAST_WARN, False, True)])])
    u07 = ["# 七罪借权（宏 lord,move）"]
    for n in range(2, 8):
        u07.append("$execute if score #ln %s matches %d run tellraw @s %s" % (
            O, n, J([tagname("路西法", GREEN), seg(" " + ui.fraktur("Lucifer"), ui.BROADCAST_GLOSS),
                     seg(ui.GAP + "借来"), seg(LORD[n]["who"], LORD[n]["lit"], True), seg("的权："), seg("$(move)", LORD[n]["lit"])])))
    w("say/u07", ["$scoreboard players set #ln %s $(lord)" % O] + u07[1:])
    for n in range(2, 8):
        w("say/u08/%d" % n, ["tellraw @s %s" % J([tagname("知善恶树", GREEN), seg(ui.GAP), seg(LORD[n]["sin"], LORD[n]["lit"], True),
                                                   seg("之果熟了——三下打掉它")])])
    w("say/u08", ["$function %s/say/u08/$(lord)" % P])
    w("say/u09", ["tellraw @s %s" % J([tagname("撒旦", RED_TXT), seg(ui.GAP + "一枚金苹果落在场边：拿起它，15 秒伤害 +40%，魔化 +10")])])
    w("say/u10", ["title @s actionbar %s" % J([seg(U["U10"]["zh"], VIOLET, True)])])
    w("say/u11", ["tellraw @s %s" % J([tagname("撒旦", RED_TXT), seg(ui.GAP + "正在消化——4 秒内受到的伤害"), seg("翻倍", ui.BROADCAST_WARN, True)]),
                  "title @s actionbar %s" % J([seg("消化破绽 · 伤害 ×2", ui.BROADCAST_WARN, True)])])
    w("say/u12", ["$tellraw @s %s" % J([tagname("艾斯卡顿", VIOLET), seg(ui.GAP + "虚空池扩大到 "), seg("$(n)", GOO, True),
                                         seg(" 格——污染没有尽头")])])
    w("say/u13", ["tellraw @s %s" % J([seg("〖逆圣化〗", GOLD, True), seg(ui.GAP + "负负得正：你的魔化翻成了圣光（伤害 +30%，不受虚空触印）")]),
                  "function %s/fx/sanctify" % P])
    w("say/u15", ["$tellraw @a %s" % J([tagname("终战", GOLD), seg(" " + ui.fraktur("Armageddon"), ui.BROADCAST_GLOSS),
                                         seg(ui.GAP), seg("$(players)", ui.BROADCAST_NAME, True),
                                         seg(" 在哈米吉多顿击败了艾斯卡顿。路西法皈依，米迦勒归于沉睡。")])])


# ============================================================================ 三、四阶段血条横幅
def bars():
    import add_lucifer_boss_art as BA
    w("bar/stage", ["# 血条横幅换成第 n 阶段的图案（宏 n）；三、四段的分档在 tick 里按血量换",
                    "$scoreboard players set #bar %s $(n)" % O,
                    "$execute if score #bar %s matches 3..4 run function %s/music/ensure {n:$(n)}" % (O, P),
                    "scoreboard players set #barstep %s -1" % O,
                    "function %s/bar/update" % P])
    up = ["# 三、四阶段：按血条数值换横幅分档（每 50 血一档）",
          "execute unless score #bar %s matches 3..4 run return 0" % O,
          "execute store result score #v %s run bossbar get rpg:lucifer_boss value" % O,
          "execute store result score #m %s run bossbar get rpg:lucifer_boss max" % O,
          "scoreboard players operation #v %s *= #20 %s" % (O, O),
          "execute if score #m %s matches 1.. run scoreboard players operation #v %s /= #m %s" % (O, O, O),
          "execute if score #v %s = #barstep %s run return 0" % (O, O),
          "scoreboard players operation #barstep %s = #v %s" % (O, O)]
    for stage in (3, 4):
        for k in range(BA.STEPS + 1):
            up.append("execute if score #bar %s matches %d if score #v %s matches %d run return run bossbar set rpg:lucifer_boss name %s"
                      % (O, stage, O, k, json.dumps({"text": BA.bar_text(stage, k), "font": BA.FONT}, ensure_ascii=True, separators=(",", ":"))))
    w("bar/update", up)


# ============================================================================ 米迦勒虚影
MICHAEL = {
    1: dict(vo="L05", clip="sweep", say="米迦勒的羽翼挡下了一半的万蛇加冕。", fx="wings"),
    2: dict(vo="L09", clip="slash2", say="米迦勒斩断了藤蔓：树的花心露出来了。", fx="slash"),
    3: dict(vo="L17", clip="slash1", say="米迦勒打断了七罪合奏。", fx="slash"),
    4: dict(vo="L22", clip="sweep", say="米迦勒的羽翼托住了你们：拉扯减半。", fx="wings"),
}


def michael():
    for n, m in MICHAEL.items():
        w("michael/appear/%d" % n, lit([
            "# 米迦勒虚影第 %d 次（at 坑心）：从天上落下、出手、说一句话、收翼消散；生效那一刻调 #rpg:lufinal/michael_hit" % n,
            "kill @e[tag=rpg.luf.mi]",
            "execute at @e[%s,limit=1] positioned ^ ^ ^-6 run summon minecraft:vindicator ~ ~6 ~ {Tags:[\"rpg.luf.mi\","
            "\"rpg.michael_spirit.carrier\"],NoAI:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,"
            "DeathLootTable:\"minecraft:empty\",active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0b,show_particles:0b}]}" % BOSS,
            "execute as @e[type=minecraft:vindicator,tag=rpg.luf.mi] at @s run tp @s ~ ~ ~ facing entity @e[%s,limit=1] feet" % BOSS,
            "scoreboard players set #mi %s 0" % O,
            "scoreboard players set #min %s %d" % (O, n),
            "execute at @e[type=minecraft:vindicator,tag=rpg.luf.mi,limit=1] run " + glyph("ray", 1.6, GOLD, pos="~ ~ ~", kind="raylong",
                                                                                          billboard="vertical", start=(boss_fx.RAY_W, 0.01, boss_fx.RAY_W))[0],
        ] + FX.born(60, "raylong") + [
            "execute at @e[type=minecraft:vindicator,tag=rpg.luf.mi,limit=1] run particle %s ~ ~2 ~ 0.8 1.5 0.8 0 40 force @a[distance=..128]" % dust(GOLD, 1.6),
            "execute at @e[type=minecraft:vindicator,tag=rpg.luf.mi,limit=1] run playsound minecraft:block.beacon.activate hostile %s ~ ~ ~ 2 1.4" % PLAYERS,
            "function %s/vo/say {id:\"%s\"}" % (P, m["vo"]),
            "tellraw %s %s" % (PLAYERS, J([tagname("天使长", "#FF805F"), seg(" " + ui.fraktur("Quis ut Deus"), ui.BROADCAST_GLOSS), seg(ui.GAP + m["say"])])),
        ]))
        hit = ["# 米迦勒虚影第 %d 次出手（as/at 他）" % n,
               "function rpg:michael_spirit/anim/enter/%s" % m["clip"]]
        if m["fx"] == "wings":
            hit += glyph("wing_pair", 10.0, GOLD, pos="~ ~3 ~", kind="pulse", billboard="vertical")
            hit += decal("rpg:usurper_fx/hexagram", 12.0, GOLD, pos="~ %g ~" % (FY + 0.08), kind="spinslow", life=100)
        else:
            hit += ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in glyph("slash", 6.0, GOLD, pos="~ ~3 ~", kind="slashfx")]
            hit += ["execute at @e[%s,limit=1] run " % BOSS + ln for ln in burst(6, ui.HOLY_LIGHT, pos="~ ~3 ~")]
        hit += ["playsound minecraft:item.trident.thunder hostile %s ~ ~ ~ 1.5 1.2" % PLAYERS,
                "data modify storage %s michael set value {n:%d}" % (P, n),
                "function #rpg:lufinal/michael_hit"]
        w("michael/hit/%d" % n, lit(hit))
    w("michael/appear", ["# 米迦勒虚影第 n 次出场（宏 n）", "$execute at %s run function %s/michael/appear/$(n)" % (CENTER, P)])
    w("michael/tick", [
        "# 米迦勒虚影在场时每刻（as/at 他）：落下 20 刻 → 出手 → 再留 60 刻 → 收翼消散",
        "scoreboard players add #mi %s 1" % O,
        "execute if score #mi %s matches 1..20 run tp @s ~ ~-0.3 ~" % O,
        "execute if score #mi %s matches 22 if score #min %s matches 1 run function %s/michael/hit/1" % (O, O, P),
        "execute if score #mi %s matches 22 if score #min %s matches 2 run function %s/michael/hit/2" % (O, O, P),
        "execute if score #mi %s matches 22 if score #min %s matches 3 run function %s/michael/hit/3" % (O, O, P),
        "execute if score #mi %s matches 22 if score #min %s matches 4 run function %s/michael/hit/4" % (O, O, P),
        "particle %s ~ ~2 ~ 0.5 1.2 0.5 0 2 force @a[distance=..96]" % dust(GOLD, 1.2),
        "execute if score #mi %s matches 82.. run function %s/michael/leave" % (O, P),
    ])
    w("michael/leave", lit(["# 收翼消散"] + glyph("wing_pair", 5.0, GOLD, pos="~ ~2 ~", kind="fade8", billboard="vertical")
                           + ["particle minecraft:end_rod ~ ~2 ~ 0.6 1.5 0.6 0.05 40 force @a[distance=..96]",
                              "playsound minecraft:block.beacon.deactivate hostile %s ~ ~ ~ 1.5 1.4" % PLAYERS,
                              "execute on passengers run kill @s", "tp @s ~ -256 ~", "kill @s"]))


# ============================================================================ 三、四阶段与收尾的 BGM（唱片机通道，同一、二阶段；曲子见 bgm_ref/SOURCES.md）
BGM = {3: ("rpg:bgm.lucifer3", 5224), 4: ("rpg:bgm.lucifer4", 3042)}
BGM_ALL = ["rpg:bgm.lucifer1", "rpg:bgm.lucifer2", "rpg:bgm.lucifer3", "rpg:bgm.lucifer4"]


def music():
    for n, (ev, ticks) in BGM.items():
        w("music/play/%d" % n, [
            "# 第 %d 阶段的曲子（循环，%d 刻一遍）" % (n, ticks),
        ] + ["stopsound @a record %s" % e for e in BGM_ALL] + [
            "function %s/aud" % P,
            "scoreboard players set #bgm_n %s %d" % (O, n),
            "scoreboard players set #bgm_t %s %d" % (O, ticks),
            "execute as @a[tag=rpg.luf.aud] at @s run playsound %s record @s ~ ~ ~ 1 1" % ev,
        ])
    w("music/play", ["# 宏 n = 3 | 4", "$function %s/music/play/$(n)" % P])
    w("music/ensure", ["# 血条换到第 3/4 段时：曲子没在放就放（跳过过场、调试直接开打）",
                       "$execute unless score #bgm_n %s matches $(n) run function %s/music/play/$(n)" % (O, P)])
    w("music/tick", ["# 每刻（#bgm_n = 3/4 时）：一遍放完就重放",
                     "scoreboard players remove #bgm_t %s 1" % O,
                     "execute if score #bgm_t %s matches ..0 if score #bgm_n %s matches 3 run function %s/music/play/3" % (O, O, P),
                     "execute if score #bgm_t %s matches ..0 if score #bgm_n %s matches 4 run function %s/music/play/4" % (O, O, P)])
    w("music/stop", ["# 停掉三、四阶段的曲子（收尾曲不停：它在终战结束后放完）", "scoreboard players set #bgm_n %s 0" % O]
      + ["stopsound @a record %s" % e for e in BGM_ALL[2:]])
    w("music/end", ["# 终战收尾曲：只放一遍", "function %s/music/stop" % P, "function %s/aud" % P,
                    "execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:bgm.lucifer_end record @s ~ ~ ~ 1 1"])


# ============================================================================ 每刻、清场、初始化
def runtime():
    FX.build(extra_tick=[])
    w("tick", [
        "# 终战前端每刻。没有任何终战画面时一条命令就返回。由 add_lufinal_fx.py 生成。",
        "execute if score #cut %s matches 1.. run function %s/cut/tick" % (O, P),
        "function %s/sub/tick" % P,
        "execute if score #bgm_n %s matches 3..4 run function %s/music/tick" % (O, P),
        "# 特效实体可能在区块卸载时躲过了清点（#on 被清成 0），区块再加载回来后要接着倒计时（2026-12-06：一根脊骨一直挂在天上）",
        "execute unless score #on %s matches 1 unless entity @e[tag=%s,limit=1] unless entity @e[tag=rpg.luf.pil,limit=1] run return 0" % (LIFE, TAG),
        "execute unless entity @e[tag=%s,limit=1] unless entity @e[tag=rpg.luf.pil,limit=1] unless entity @e[tag=rpg.luf.fruit,limit=1] "
        "unless entity @e[tag=rpg.luf.mi,limit=1] unless score #bar %s matches 3..4 run return run scoreboard players set #on %s 0" % (TAG, O, LIFE),
        "execute as @e[tag=%s] at @s run function %s/fx/tick" % (TAG, P),
        "execute if entity @e[tag=rpg.luf.fruit,limit=1] at @e[%s,limit=1] run function %s/fruit/follow" % (BOSS, P),
        "execute if entity @e[tag=rpg.luf.shadow,limit=1] at @e[%s,limit=1] run tp @e[tag=rpg.luf.shadow] ~ %g ~" % (BOSS, FY + 0.05),
        "execute as @e[type=minecraft:vindicator,tag=rpg.luf.mi] at @s run function %s/michael/tick" % P,
        "scoreboard players add #t %s 1" % O,
        "execute if score #pull %s matches 1 if predicate %s/every4 at %s run function %s/fx/pull/tick" % (O, P, CENTER, P),
        "execute if score #enraged_fx %s matches 1 if predicate %s/every4 at @e[%s,limit=1] run particle %s ~ ~4 ~ 2 2 2 0 8 force @a[distance=..96]"
        % (O, P, BOSS, dust(RED, 2.0)),
        "execute if entity @e[tag=rpg.luf.digesting,limit=1] if predicate %s/every4 at @e[tag=rpg.luf.digesting,limit=1] run particle %s ~ ~2 ~ 1.5 1 1.5 0 10 force @a[distance=..96]"
        % (P, dust(RED, 1.8)),
        "execute if score #bar %s matches 3..4 if predicate %s/every4 run function %s/bar/update" % (O, P, P),
    ])
    wj("rpg/predicate/lufinal/every4.json", {"condition": "minecraft:value_check",
                                            "value": {"type": "minecraft:score", "target": {"type": "minecraft:fixed", "name": "#t"}, "score": O},
                                            "range": {"min": 0, "max": 0}} if False else
       {"condition": "minecraft:random_chance", "chance": 0.25})
    w("clear_all", [
        "# 清掉终战的全部画面（失败、重置、调试）",
        "kill @e[tag=%s,tag=!rpg.luf.spine]" % TAG, "function %s/pillars/remove" % P, "function %s/fruit/clear" % P,
        "kill @e[tag=rpg.luf.apple]", "kill @e[tag=rpg.luf.rot]",
        "execute as @e[type=minecraft:vindicator,tag=rpg.luf.mi] run function %s/michael/leave" % P,
        "scoreboard players set #pull %s 0" % O, "scoreboard players set #enraged_fx %s 0" % O,
        "scoreboard players set #bar %s 0" % O, "function %s/sub/clear" % P, "function %s/music/stop" % P,
        "execute as @e[tag=rpg.luf.phantom] run function %s/cut/kill_actor" % P, "kill @e[tag=rpg.luf.tol]",
    ])
    w("init", [
        "# 路西法终战前端：计分与存储初始化（load）",
        "scoreboard objectives add %s dummy" % O, "scoreboard objectives add rpg_luf_lord dummy",
        "scoreboard objectives add rpg_luf_pid dummy",
        "scoreboard objectives add %s dummy" % LIFE, "scoreboard objectives add %s dummy" % KIND,
        "execute unless score #cut %s matches -2147483648.. run scoreboard players set #cut %s 0" % (O, O),
        "scoreboard players set #20 %s 20" % O,
        "bossbar add rpg:lufinal_zh \"\"", "bossbar set rpg:lufinal_zh color pink", "bossbar set rpg:lufinal_zh style progress",
        "bossbar set rpg:lufinal_zh value 0", "bossbar add rpg:lufinal_en \"\"", "bossbar set rpg:lufinal_en color pink",
        "bossbar set rpg:lufinal_en value 0",
    ])
    hook_tag(DP, "load", P + "/init", False)
    hook_tag(DP, "tick", P + "/tick", True)
    # 函数标签（逻辑往里追加；前端在对应时刻调用）
    for t in ("cut_end", "michael_hit"):
        path = os.path.join(DP, "data", "rpg", "tags", "function", "lufinal", t + ".json")
        if not os.path.isfile(path):
            wj("rpg/tags/function/lufinal/%s.json" % t, {"values": []})


def main():
    lines = TXT.load()
    pillars()
    fruits()
    moves()
    says(lines["ui"])
    bars()
    michael()
    music()
    runtime()
    n_vo = TXT.build(w, RP, lines, P, O)
    import lufinal_cut
    n_cut = lufinal_cut.build(w, wj, P, O, FX, lines)
    print("lufinal fx: %d functions (%d voiced lines, %d cutscene beats)" % (COUNT[0], n_vo, n_cut))


if __name__ == "__main__":
    main()
