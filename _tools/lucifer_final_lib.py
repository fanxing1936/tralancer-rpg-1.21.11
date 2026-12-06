# -*- coding: utf-8 -*-
"""路西法终战（四阶段）共享常量、计分项与底层工具函数。

供 add_lucifer_boss.py 与 lucifer_final_*.py 共用。
所有视觉特效、标题、字幕、配音、过场、七柱环与米迦勒虚影均委托给 Claude 的
rpg:lufinal/* 前端挂钩（见 _tools/lufinal_ref/HOOKS.md），逻辑层不直接画特效。
"""

import io
import json
import os

import rpg_ui_style as ui
from display_mob import wf

B = "rpg:lucifer_boss"
FIGHT = "rpg:lucifer_fight"
LUF = "rpg:lufinal"
O = "rpg_lub"

# 无底坑战场常量（坑底平地半径 60 格，y = -40）
ARENA = 62                  # 坑底平地 60 格 + 2 格边界容差
BAR_RANGE = 96              # 血条与播报覆盖整个坑底与坡道
EMPTY_LIMIT = 1200          # 全员离开坑底满 60 秒判负
STRIDE = 4                  # 每 4 刻读一次载体血量
CAST_RANGE = 24             # 一、二阶段施法触发距离（适配 60 格大坑）
CAST_CD = 70
MAX = 1000                  # 每段 1000 血（四段合计 4000）

# 召唤上限（策划书硬性上限）
CAP_SERVANT = 4             # 罪仆（tag=rpg.lub.unit）
CAP_WHISPERER = 3           # 低语者（tag=rpg.lub.whisp）
CAP_LEAPER = 1              # 跃叶（tag=rpg.lub.leap）
CAP_MITE = 10               # 末影螨（tag=rpg.lub.mite）
CAP_BOLT = 48               # 激光风车能量弹上限（<= 48）
CAP_PUDDLE = 10             # 虚空斑上限（控实体预算）

# 死亡保护物品（防跨段）
GUARD = 'minecraft:paper[minecraft:death_protection={},minecraft:item_model="rpg:empty"]'

UNIT = "type=minecraft:vindicator,tag=rpg.lub"
SURV = "gamemode=!spectator,gamemode=!creative"
# 严格只选真玩家（不会被 add_ally_units.py 改写成 @e[tag=rpg.unit.f]）
REAL_P = "type=minecraft:player,gamemode=!spectator,gamemode=!creative"
REAL_ANY = "type=minecraft:player"

# 六位被借权领主（2..7；1 = 路西法自己，8 = 无名者不参与）
BORROW_LORDS = {
    2: dict(slug="leviathan", who="利维坦", sin="嫉妒",
            p1_fn="rpg:taint/sk2_4", p1_zh="逆潮",
            p2_fn="rpg:taint/sk2_1", p2_zh="沉锚",
            ult_fn="rpg:taint/ult2", ult_zh="妒海沉城",
            servants=["amon", "barbatos", "buer", "paimon", "valefor"]),
    3: dict(slug="abaddon", who="亚巴顿", sin="怠惰",
            p1_fn="rpg:taint/sk3_2", p1_zh="沉眠",
            p2_fn="rpg:taint/sk3_3", p2_zh="深渊之口",
            ult_fn="rpg:taint/ult3", ult_zh="终末收割",
            servants=["beleth", "eligos", "gusion", "leraje", "sitri"]),
    4: dict(slug="beelzebub", who="别西卜", sin="暴食",
            p1_fn="rpg:taint/sk4_3", p1_zh="蝇群",
            p2_fn="rpg:taint/sk4_5", p2_zh="饥啮",
            ult_fn="rpg:taint/ult4", ult_zh="万蝇饕宴",
            servants=["bathin", "botis", "purson", "sallos", "zepar"]),
    5: dict(slug="samael", who="萨麦尔", sin="暴怒",
            p1_fn="rpg:taint/sk5_5", p1_zh="怒潮",
            p2_fn="rpg:taint/sk5_4", p2_zh="血猎",
            ult_fn="rpg:taint/ult5", ult_zh="血怒天罚",
            servants=["aim", "glasya_labolas", "ipos", "marax", "naberius"]),
    6: dict(slug="belial", who="贝利尔", sin="色欲",
            p1_fn="rpg:taint/sk6_2", p1_zh="迷乱",
            p2_fn="rpg:taint/sk6_4", p2_zh="顾盼",
            ult_fn="rpg:taint/ult6", ult_zh="紫宴朝圣",
            servants=["astaroth", "berith", "bune", "forneus", "ronove"]),
    7: dict(slug="mammon", who="玛门", sin="贪婪",
            p1_fn="rpg:taint/sk7_5", p1_zh="金牢",
            p2_fn="rpg:taint/sk7_3", p2_zh="重金一击",
            ult_fn="rpg:taint/ult7", ult_zh="黄金终审",
            servants=["asmoday", "foras", "furfur", "gaap", "marchosias"]),
}

# 七柱全罪仆列表（含第 1 柱路西法，供三阶段裂隙伏击随机召唤）
ALL_SERVANTS = [
    ("lucifer", ["bael", "agares", "vassago", "samigina", "marbas"]),
] + [(BORROW_LORDS[n]["slug"], BORROW_LORDS[n]["servants"]) for n in range(2, 8)]

# 三阶段七罪合奏三组固定组合
DUET_PAIRS = [
    (1, 2, 5, "血海"),
    (2, 3, 4, "静默之宴"),
    (3, 6, 7, "金色朝圣"),
]

# 所有新增计分项（在 lucifer_boss/load 里统一创建）
EXTRA_OBJECTIVES = [
    ("rpg_lub_v", "dummy"),       # 虚拟血池（单位 0.1 血）：载体真血每刻补满，掉的血从这里扣（同达阿特试炼）
    ("rpg_lub_b", "dummy"),       # 一阶段借权计数（每第 4 次出招）
    ("rpg_lub_t", "dummy"),       # 通用计时器（实体/招式）
    ("rpg_lub_st", "dummy"),      # 三四阶段状态机
    ("rpg_lub_sk", "dummy"),      # 三四阶段当前招式号
    ("rpg_lub_cd", "dummy"),      # 三四阶段冷却 / 子实体冷却
    ("rpg_lub_mc", "dummy"),      # 三阶段普攻冷却
    ("rpg_lub_id", "dummy"),      # 子实体 / 裂隙 / 虚空斑 / 载具配对 ID
    ("rpg_lub_hp", "dummy"),      # 罪果受击计数（0..3）
    ("rpg_lub_stag", "dummy"),    # 二阶段打掉罪果后的树硬直倒计时（40 刻）
    ("rpg_lub_m2", "dummy"),      # 二阶段米迦勒 2 花心破绽倒计时（120 刻）
    ("rpg_lub_ap", "dummy"),      # 玩家金苹果 +40% 伤害倒计时（300 刻）
    ("rpg_lub_vm", "dummy"),      # 玩家虚空触印 +25% 易伤倒计时（60 刻）
    ("rpg_lub_nf", "dummy"),      # 玩家无底坑献祭后 30 秒免摔伤倒计时（600 刻）
    ("rpg_lub_ent", "dummy"),     # 玩家低语者藤缠 1.5 秒（30 刻）倒计时
    ("rpg_lub_v", "dummy"),       # 玩家待结算伤害倍率（百分比，100 = 1.0x）
    ("rpg_lub_dd", "minecraft.custom:minecraft.damage_dealt"),
    ("rpg_lub_dd0", "dummy"),
    ("rpg_lub_dead", "deathCount"),
    # 防御性建表（若前端 lufinal/init 尚未跑也不报错）
    ("rpg_lufinal", "dummy"),
    ("rpg_luf_lord", "dummy"),
    ("rpg_abyss", "dummy"),
]


class Writer(object):
    """封装数据包路径写入，支持任意目标 DP 目录。"""

    def __init__(self, dp):
        self.dp = dp
        self.func = os.path.join(dp, "data", "rpg", "function")
        self.out = os.path.join(self.func, "lucifer_boss")

    def w(self, rel, lines):
        wf(os.path.join(self.out, *rel.split("/")) + ".mcfunction", lines)

    def w_abs(self, rel, lines):
        wf(os.path.join(self.func, *rel.split("/")) + ".mcfunction", lines)

    def wj(self, rel_from_dp, doc):
        path = os.path.join(self.dp, *rel_from_dp.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")

    def hook_rpg_tag(self, tag_rel, fn_id):
        """往 #rpg:<tag_rel> 的 values 里幂等追加函数，不覆盖已有条目。"""
        p = os.path.join(self.dp, "data", "rpg", "tags", "function", *tag_rel.split("/")) + ".json"
        if os.path.isfile(p):
            with io.open(p, encoding="utf-8") as fh:
                doc = json.load(fh)
        else:
            doc = {"replace": False, "values": []}
        vals = doc.setdefault("values", [])
        if fn_id not in vals:
            vals.append(fn_id)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")

    def hook_mc_tag(self, kind, tag_name, entry):
        """往 #minecraft:<kind>/<tag_name> 追加条目（如 damage_type/bypasses_cooldown）。"""
        p = os.path.join(self.dp, "data", "minecraft", "tags", kind, tag_name + ".json")
        if os.path.isfile(p):
            with io.open(p, encoding="utf-8") as fh:
                doc = json.load(fh)
        else:
            doc = {"replace": False, "values": []}
        vals = doc.setdefault("values", [])
        if entry not in vals:
            vals.append(entry)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")


def every_n(n, score):
    who, obj = score.split()
    return [
        "scoreboard players operation #m %s = %s %s" % (O, who, obj),
        "scoreboard players set #k %s %d" % (O, n),
        "scoreboard players operation #m %s %%= #k %s" % (O, O),
    ]


def store_pos_xz(storage="rpg:lub_m", path="m"):
    """将当前执行实体 @s 的方块整数 (x, z) 写入 macro storage。"""
    return [
        "execute store result storage %s %s.x int 1 run data get entity @s Pos[0] 1" % (storage, path),
        "execute store result storage %s %s.z int 1 run data get entity @s Pos[2] 1" % (storage, path),
    ]


def store_pos_xyz(storage="rpg:lub_m", path="m"):
    """将当前执行实体 @s 的方块整数 (x, y, z) 写入 macro storage。"""
    return [
        "execute store result storage %s %s.x int 1 run data get entity @s Pos[0] 1" % (storage, path),
        "execute store result storage %s %s.y int 1 run data get entity @s Pos[1] 1" % (storage, path),
        "execute store result storage %s %s.z int 1 run data get entity @s Pos[2] 1" % (storage, path),
    ]


def spawn_rig_lines(summon_fn, rig_tag, invuln=True, id_from_self=False):
    """调用前端模型生成挂钩（如 rpg:satan_heart/summon）并安全捕获新生成的模型载体。

    同时兼容当前的原版占位空壳（endermite/zombie）与将来 Claude 替换成的 display_mob 载体，
    通过「调用前预打临时标 → 调用后捕获非 display 新实体」保证零误捕。
    """
    sel_new = "@e[distance=..4,tag=!rpg.lub.pre_s,type=!minecraft:player,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display,limit=1,sort=nearest]"
    lines = [
        "tag @e[distance=..5] add rpg.lub.pre_s",
        "function %s" % summon_fn,
        "tag %s add rpg.lub.rig_new" % sel_new,
        "tag @e[distance=..6,tag=rpg.lub.pre_s] remove rpg.lub.pre_s",
        "tag @e[tag=rpg.lub.rig_new] add %s" % rig_tag,
    ]
    if invuln:
        lines.append("execute as @e[tag=rpg.lub.rig_new] run data merge entity @s {Invulnerable:1b,NoAI:1b,Silent:1b,PersistenceRequired:1b}")
    if id_from_self:
        lines.append("scoreboard players operation @e[tag=rpg.lub.rig_new] rpg_lub_id = @s rpg_lub_id")
    lines.append("tag @e[tag=rpg.lub.rig_new] remove rpg.lub.rig_new")
    return lines


def boss_dmg_player(amount, kind="minecraft:magic"):
    """以当前路西法终战 BOSS 为来源对 @s 造成伤害（自动结算四阶段虚空触印 +25% 易伤，逆圣化免疫虚空触印）。"""
    return "function %s/hit/deal {a:%d,t:\"%s\"}" % (B, amount, kind)


def say_sys(target, prefix, text, col=None):
    parts = [ui.comp("%s%s%s" % (ui.BRACKETS[0], prefix, ui.BRACKETS[1]), col or ui.pillar_mid(1), True),
             ui.comp(ui.GAP, ui.BROADCAST_BODY),
             ui.comp(text, ui.BROADCAST_BODY)]
    return "tellraw %s %s" % (target, ui.row(*parts))
