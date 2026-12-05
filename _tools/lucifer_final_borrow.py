# -*- coding: utf-8 -*-
"""路西法终战 · 七罪借权适配层（不复制任何领主招式代码）。

设计要点：
1. 不记罪证、不碰驱魔进度：给 taint/sk2_1..sk7_5 开头的 inquest/clue 行补上
   `if entity @s[tag=rpg.advent]` 守卫（与 add_lucifer_fight.py 保持一致），
   普通七罪领主（带 rpg.advent）行为 100% 不变，最终 BOSS（rpg.lub，不带 rpg.advent）绝不触发罪证与驱魔。
2. 伤害倍率（0.8 / 1.0 / 0.5）与虚空触印（+25%）统一按 `#borrow_pct rpg_lub` 动态缩放：
   把被借用的领主普通技与罪约命中函数里的 `damage @s <amt> <type> by @e[tag=rpg.dm.cast,limit=1]`
   拆成两路：常规领主（#borrow_pct=0）走原命令（add_seal_relic.py 照常识别）；
   最终 BOSS 借权（#borrow_pct>0）走 `rpg:lucifer_boss/borrow/dmg` 做 0.1 血精度缩放。
3. 契约联动照常生效：借用某柱的罪约（三阶段合奏、四阶段七罪归一）时，
   对签了该柱契约（scores={rpg_pact=<柱号>}）的玩家触发旧债共鸣（额外魔化、按倍率缩放的额外伤害与主题减益）。
4. 位置保护与召唤收编：萨麦尔血猎/血怒天罚会 tp @s ^ ^ ^5，在二阶段罪果落点与四阶段站桩释放时
   自动保存并还原 BOSS 本体位置；别西卜蝇群/万蝇饕宴召出的 vex 自动收编进 rpg.lub.fly 便于清场（不挤占七柱罪仆名额）。
"""

import io
import os
import re

import rpg_ui_style as ui
from lucifer_final_lib import B, BORROW_LORDS, LUF, O, REAL_P, SURV, UNIT

MARK = "# 路西法终战借权适配（lucifer_final_borrow.py）"
DMG_RE = re.compile(
    r"^(\s*(?:execute\b.*?\brun\s+)?)damage @s (\d+(?:\.\d+)?) (minecraft:\w+) by @e\[tag=rpg\.dm\.cast,limit=1\]\s*$"
)

# 全部会被借权或米迦勒 1 减伤走到的 taint 函数清单（含 _holy 变体）
BORROW_DAMAGE_FILES = [
    # 一阶段/二阶段被借用的普通技主体与子函数
    "taint/sk2_1",
    "taint/sk2d_out", "taint/sk2d_out_holy",
    "taint/sk2d_in", "taint/sk2d_in_holy",
    "taint/sk3b_sleep", "taint/sk3b_sleep_holy",
    "taint/sk3c_maw", "taint/sk3c_maw_holy",
    "taint/sk4e_bite", "taint/sk4e_bite_holy",
    "taint/sk5d_hunt", "taint/sk5d_hunt_holy",
    "taint/sk5e_surge", "taint/sk5e_surge_holy",
    "taint/sk6b_daze", "taint/sk6b_daze_holy",
    "taint/sk6d_gaze", "taint/sk6d_gaze_holy",
    "taint/sk7c_settle", "taint/sk7c_settle_holy",
    "taint/sk7e_prison", "taint/sk7e_prison_holy",
    # 七柱罪约命中函数（含 1 柱路西法，供米迦勒 1 减半与四阶段七罪归一收尾使用）
    "taint/ult1_hit", "taint/ult1_hit_holy",
    "taint/ult2_hit", "taint/ult2_hit_holy",
    "taint/ult3_hit", "taint/ult3_hit_holy",
    "taint/ult4_hit", "taint/ult4_hit_holy",
    "taint/ult5_hit", "taint/ult5_hit_holy",
    "taint/ult6_hit", "taint/ult6_hit_holy",
    "taint/ult7_hit", "taint/ult7_hit_holy",
]

# 契约联动（旧债翻出）各柱主题附加效果
PACT_DEBT_EXTRA = {
    2: ["effect give @s minecraft:slowness 4 2 true",
        "effect give @s minecraft:mining_fatigue 4 1 true"],
    3: ["effect give @s minecraft:weakness 5 1 true",
        "effect give @s minecraft:wither 4 0 true"],
    4: ["effect give @s minecraft:hunger 8 2 true",
        "effect give @s minecraft:poison 4 0 true"],
    5: ["effect give @s minecraft:poison 5 1 true",
        "effect give @s minecraft:wither 4 0 true"],
    6: ["effect give @s minecraft:nausea 5 0 true",
        "effect give @s minecraft:weakness 5 1 true"],
    7: ["xp add @s -30 points",
        "effect give @s minecraft:slowness 4 1 true"],
}


def _patch_clue_guards(func_dir):
    """给 taint/sk2_1..sk7_5 的罪证记录加上 if entity @s[tag=rpg.advent] 守卫。"""
    patched = 0
    for lord in range(2, 8):
        for i in range(1, 6):
            p = os.path.join(func_dir, "taint", "sk%d_%d.mcfunction" % (lord, i))
            if not os.path.isfile(p):
                continue
            with io.open(p, encoding="utf-8") as fh:
                src = fh.read()
            if "if entity @s[tag=rpg.advent]" in src:
                continue
            # 兼容 add_ally_units 之前（@a[...]）与之后（@e[tag=rpg.unit.ns,...]）两种写法
            new_src, count = re.subn(
                r"^execute at @s as ([^\n]+run function rpg:inquest/clue/%d_%d)$" % (lord, i),
                r"execute if entity @s[tag=rpg.advent] at @s as \1",
                src,
                flags=re.MULTILINE,
            )
            if count:
                with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(new_src)
                patched += 1
    return patched


def _patch_damage_scaling(func_dir):
    """在不复制任何领主代码的前提下，为借权伤害接入 #borrow_pct 缩放入口。"""
    patched = 0
    for rel in BORROW_DAMAGE_FILES:
        p = os.path.join(func_dir, *rel.split("/")) + ".mcfunction"
        if not os.path.isfile(p):
            continue
        with io.open(p, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        if any(MARK in l for l in lines):
            continue
        out = []
        changed = False
        for line in lines:
            m = DMG_RE.match(line)
            if not m:
                out.append(line)
                continue
            prefix, amt_s, dtype = m.groups()
            amt10 = int(round(float(amt_s) * 10))
            if prefix.strip():
                # 原本就是 execute ... run damage @s ...
                lead = prefix[:-4] if prefix.endswith("run ") else prefix
                out.append(MARK)
                out.append("%sunless score #borrow_pct %s matches 1.. run damage @s %s %s by @e[tag=rpg.dm.cast,limit=1]"
                           % (lead, O, amt_s, dtype))
                out.append("%sif score #borrow_pct %s matches 1.. run function %s/borrow/dmg {a10:%d,t:\"%s\"}"
                           % (lead, O, B, amt10, dtype))
            else:
                out.append(MARK)
                out.append("execute unless score #borrow_pct %s matches 1.. run damage @s %s %s by @e[tag=rpg.dm.cast,limit=1]"
                           % (O, amt_s, dtype))
                out.append("execute if score #borrow_pct %s matches 1.. run function %s/borrow/dmg {a10:%d,t:\"%s\"}"
                           % (O, B, amt10, dtype))
            changed = True
        if changed:
            with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n".join(out) + "\n")
            patched += 1
    return patched


def build(wr):
    clue_n = _patch_clue_guards(wr.func)
    dmg_n = _patch_damage_scaling(wr.func)

    # ---- 借权伤害动态缩放（0.1 血精度 + 四阶段虚空触印 +25%，逆圣化免疫触印）
    wr.w("borrow/dmg", [
        "# 宏参数：a10（原伤害×10 整数）, t（伤害类型）；按 #borrow_pct rpg_lub（百分比）缩放。",
        "$scoreboard players set #bd %s $(a10)" % O,
        "scoreboard players operation #bd %s *= #borrow_pct %s" % (O, O),
        "scoreboard players set #k %s 100" % O,
        "scoreboard players operation #bd %s /= #k %s" % (O, O),
        "# 虚空触印（rpg_lub_vm >= 1 且未逆圣化）：受到的伤害 +25%",
        "execute if score @s rpg_lub_vm matches 1.. unless entity @s[tag=rpg.lub.sanct] run function %s/borrow/vm_mul" % B,
        "execute if score #bd %s matches ..4 run scoreboard players set #bd %s 5" % (O, O),
        "scoreboard players operation #bi %s = #bd %s" % (O, O),
        "scoreboard players set #k %s 10" % O,
        "scoreboard players operation #bi %s /= #k %s" % (O, O),
        "scoreboard players operation #bf %s = #bd %s" % (O, O),
        "scoreboard players operation #bf %s %%= #k %s" % (O, O),
        "execute store result storage rpg:lub_m bd.i int 1 run scoreboard players get #bi %s" % O,
        "execute store result storage rpg:lub_m bd.f int 1 run scoreboard players get #bf %s" % O,
        "$data modify storage rpg:lub_m bd.t set value \"$(t)\"",
        "function %s/borrow/dmg_apply with storage rpg:lub_m bd" % B,
    ])
    wr.w("borrow/vm_mul", [
        "scoreboard players set #k %s 125" % O,
        "scoreboard players operation #bd %s *= #k %s" % (O, O),
        "scoreboard players set #k %s 100" % O,
        "scoreboard players operation #bd %s /= #k %s" % (O, O),
    ])
    wr.w("borrow/dmg_apply", [
        "$damage @s $(i).$(f) $(t) by @e[tag=rpg.dm.cast,limit=1]",
    ])

    # ---- 契约联动（旧债翻出）：在借用第 lord 柱罪约时，对签了该柱契约的场内玩家额外结算
    for lord, info in BORROW_LORDS.items():
        msg = ui.row(
            ui.comp("%s旧债%s" % ui.BRACKETS, ui.pillar_mid(lord), True),
            ui.comp(ui.GAP, ui.BROADCAST_BODY),
            ui.comp("%s的罪约呼应了你签下的%s契约！" % (info["who"], info["sin"]), ui.BROADCAST_BODY),
        )
        wr.w("borrow/debt_%d" % lord, [
            "# 契约联动（as 签了第 %d 柱契约的场内玩家）：额外伤害（随 #borrow_pct 缩放）+ 魔化 +8 + 柱主题减益。" % lord,
            "scoreboard players add @s rpg_taint 8",
            "execute if score @s rpg_taint matches 101.. run scoreboard players set @s rpg_taint 100",
            "function %s/borrow/dmg {a10:50,t:\"minecraft:magic\"}" % B,
            "tellraw @s %s" % msg,
        ] + PACT_DEBT_EXTRA[lord])

    # ---- 通用借权入口（as 最终 BOSS 载体 at 施法位置）
    # 1) 一阶段借权（0.8x 普通技）
    for lord, info in BORROW_LORDS.items():
        wr.w("borrow/p1_%d" % lord, [
            "# 一阶段借权：第 %d 柱 %s · %s（0.8 倍伤害，不记罪证，不碰驱魔进度）" % (lord, info["who"], info["p1_zh"]),
            "scoreboard players set #borrow_pct %s 80" % O,
            "scoreboard players set @s rpg_dm_lord %d" % lord,
            "tag @s add rpg.dm.cast",
            "function %s" % info["p1_fn"],
            "tag @s remove rpg.dm.cast",
            "scoreboard players set @s rpg_dm_lord 1",
            "scoreboard players set #borrow_pct %s 0" % O,
            "tag @e[type=minecraft:vex,tag=rpg.demon.fly,distance=..8] add rpg.lub.fly",
        ])

    # 2) 二阶段罪果借权（由调用方预设 #borrow_pct = 100 或 50；at 罪果落点，as BOSS）
    #    保存 BOSS 位置以免萨麦尔血猎（tp @s ^ ^ ^5）挪动知善恶树本体。
    for lord, info in BORROW_LORDS.items():
        wr.w("borrow/p2_%d" % lord, [
            "# 二阶段罪果：第 %d 柱 %s · %s（at 落点，as BOSS，按 #borrow_pct 结算）" % (lord, info["who"], info["p2_zh"]),
            "kill @e[type=minecraft:marker,tag=rpg.lub.savepos]",
            "execute at @s run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.savepos\"]}",
            "scoreboard players set @s rpg_dm_lord %d" % lord,
            "tag @s add rpg.dm.cast",
            "function %s" % info["p2_fn"],
            "tag @s remove rpg.dm.cast",
            "scoreboard players set @s rpg_dm_lord 1",
            "execute if entity @e[type=minecraft:marker,tag=rpg.lub.savepos] run tp @s @e[type=minecraft:marker,tag=rpg.lub.savepos,limit=1]",
            "kill @e[type=minecraft:marker,tag=rpg.lub.savepos]",
            "tag @e[type=minecraft:vex,tag=rpg.demon.fly,distance=..8] add rpg.lub.fly",
        ])

    # 3) 三四阶段借权罪约（由调用方预设 #borrow_pct = 100 或 50，可选 #keep_pos = 1 保位）
    for lord, info in BORROW_LORDS.items():
        wr.w("borrow/ult_%d" % lord, [
            "# 借权罪约：第 %d 柱 %s · %s（按 #borrow_pct 结算 + 契约联动）" % (lord, info["who"], info["ult_zh"]),
            "kill @e[type=minecraft:marker,tag=rpg.lub.savepos]",
            "execute if score #keep_pos %s matches 1 at @s run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.savepos\"]}" % O,
            "scoreboard players set @s rpg_dm_lord %d" % lord,
            "tag @s add rpg.dm.cast",
            "function %s" % info["ult_fn"],
            "# 契约联动：对签了该柱契约的场内玩家翻出旧债",
            "execute as @e[%s,distance=..14,scores={rpg_pact=%d}] run function %s/borrow/debt_%d" % (REAL_P, lord, B, lord),
            "tag @s remove rpg.dm.cast",
            "scoreboard players set @s rpg_dm_lord 1",
            "execute if score #keep_pos %s matches 1 if entity @e[type=minecraft:marker,tag=rpg.lub.savepos] run tp @s @e[type=minecraft:marker,tag=rpg.lub.savepos,limit=1]" % O,
            "kill @e[type=minecraft:marker,tag=rpg.lub.savepos]",
            "tag @e[type=minecraft:vex,tag=rpg.demon.fly,distance=..10] add rpg.lub.fly",
        ])

    # 分派入口（按 #pick_lord rpg_lub 分流到 2..7）
    wr.w("borrow/dispatch_p1", [
        "execute if score #pick_lord %s matches %d run return run function %s/borrow/p1_%d" % (O, n, B, n)
        for n in range(2, 8)
    ])
    wr.w("borrow/dispatch_p2", [
        "execute if score #pick_lord %s matches %d run return run function %s/borrow/p2_%d" % (O, n, B, n)
        for n in range(2, 8)
    ])
    wr.w("borrow/dispatch_ult", [
        "execute if score #pick_lord %s matches %d run return run function %s/borrow/ult_%d" % (O, n, B, n)
        for n in range(2, 8)
    ])

    # ---- 六柱不重复轮转抽签（bitmask #bag rpg_lub，位 2..7 = 4..128，和 = 252；跨轮不连用 #last_lord）
    wr.w("borrow/draw", [
        "# 从未用过的六柱（2..7）里随机抽一柱，结果写进 #pick_lord rpg_lub；绝不连用同一柱。",
        "execute unless score #bag %s matches 1.. run scoreboard players set #bag %s 252" % (O, O),
        "scoreboard players set #pick_lord %s 0" % O,
        "scoreboard players set #tries %s 0" % O,
        "function %s/borrow/draw_try" % B,
        "# 保底线性扫描：若随机 12 次未命中（如只剩 1 柱且撞上 #last_lord），顺序取可用柱",
        "execute if score #pick_lord %s matches 0 run function %s/borrow/draw_scan" % (O, B),
        "function %s/borrow/draw_commit" % B,
    ])
    draw_try = [
        "execute if score #pick_lord %s matches 2..7 run return 0" % O,
        "scoreboard players add #tries %s 1" % O,
        "execute if score #tries %s matches 13.. run return 0" % O,
        "execute store result score #cand %s run random value 2..7" % O,
        "execute if score #cand %s = #last_lord %s run return run function %s/borrow/draw_try" % (O, O, B),
        "function %s/borrow/check_bit" % B,
        "execute if score #has_bit %s matches 1 run return run scoreboard players operation #pick_lord %s = #cand %s" % (O, O, O),
        "function %s/borrow/draw_try" % B,
    ]
    wr.w("borrow/draw_try", draw_try)
    scan = []
    # 先找 != #last_lord 的剩余柱
    for n in range(2, 8):
        scan += [
            "execute if score #pick_lord %s matches 0 unless score #last_lord %s matches %d run scoreboard players set #cand %s %d" % (O, O, n, O, n),
            "execute if score #pick_lord %s matches 0 unless score #last_lord %s matches %d run function %s/borrow/check_bit" % (O, O, n, B),
            "execute if score #pick_lord %s matches 0 unless score #last_lord %s matches %d if score #has_bit %s matches 1 run scoreboard players set #pick_lord %s %d" % (O, O, n, O, O, n),
        ]
    # 若袋中只剩 #last_lord 本身，先重填整袋（252）再挑 != #last_lord 的第一柱
    scan += [
        "execute if score #pick_lord %s matches 0 run scoreboard players set #bag %s 252" % (O, O),
        "execute if score #pick_lord %s matches 0 unless score #last_lord %s matches 2 run scoreboard players set #pick_lord %s 2" % (O, O, O),
        "execute if score #pick_lord %s matches 0 run scoreboard players set #pick_lord %s 3" % (O, O),
    ]
    wr.w("borrow/draw_scan", scan)

    # 位检查：#has_bit = (#bag / 2^#cand) % 2
    chk = ["scoreboard players set #has_bit %s 0" % O]
    for n in range(2, 8):
        bit = 1 << n
        chk += [
            "execute if score #cand %s matches %d run scoreboard players operation #t %s = #bag %s" % (O, n, O, O),
            "execute if score #cand %s matches %d run scoreboard players set #k %s %d" % (O, n, O, bit),
            "execute if score #cand %s matches %d run scoreboard players operation #t %s /= #k %s" % (O, n, O, O),
            "execute if score #cand %s matches %d run scoreboard players set #k %s 2" % (O, n, O),
            "execute if score #cand %s matches %d run scoreboard players operation #t %s %%= #k %s" % (O, n, O, O),
            "execute if score #cand %s matches %d if score #t %s matches 1 run scoreboard players set #has_bit %s 1" % (O, n, O, O),
        ]
    wr.w("borrow/check_bit", chk)

    commit = ["scoreboard players operation #last_lord %s = #pick_lord %s" % (O, O)]
    for n in range(2, 8):
        commit.append("execute if score #pick_lord %s matches %d run scoreboard players remove #bag %s %d" % (O, n, O, 1 << n))
    commit.append("execute if score #bag %s matches ..0 run scoreboard players set #bag %s 252" % (O, O))
    wr.w("borrow/draw_commit", commit)

    # 广播某柱借权预警（点亮柱 + U07）
    for lord, info in BORROW_LORDS.items():
        wr.w("borrow/warn_p1_%d" % lord, [
            "function %s/pillars/warn {lord:%d}" % (LUF, lord),
            "execute as @e[%s,distance=..%d] run function %s/say/u07 {lord:%d,move:\"%s\"}" % (REAL_P, 80, LUF, lord, info["p1_zh"]),
        ])
    wr.w("borrow/warn_p1", [
        "execute if score #pick_lord %s matches %d run return run function %s/borrow/warn_p1_%d" % (O, n, B, n)
        for n in range(2, 8)
    ])

    return clue_n, dmg_n
